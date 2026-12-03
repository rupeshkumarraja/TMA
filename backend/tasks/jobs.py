"""
Celery + Redis jobs.
  Worker:  celery -A tasks.jobs.celery worker --loglevel=info --pool=solo     (--pool=solo needed on Windows)
  Beat:    celery -A tasks.jobs.celery beat --loglevel=info

Email: set SMTP_HOST, SMTP_PORT, SMTP_USER, SMTP_PASS, MAIL_FROM to send real mail.
       Without SMTP_HOST, messages are written to backend/outbox.log so demos work locally.
Google Chat: set GCHAT_WEBHOOK_URL to also post reminders to a chat space.
"""
import csv
import json
import os
import smtplib
import urllib.request
from collections import Counter
from datetime import date, datetime, timedelta
from email.mime.text import MIMEText

from celery import Celery
from celery.schedules import crontab

REDIS_URL = os.getenv("REDIS_URL", "redis://localhost:6379/0")
celery = Celery("trekking", broker=REDIS_URL, backend=REDIS_URL)
celery.conf.timezone = "Asia/Kolkata"
celery.conf.beat_schedule = {
    "daily-reminders": {"task": "tasks.jobs.send_daily_reminders", "schedule": crontab(hour=8, minute=0)},
    "monthly-report": {"task": "tasks.jobs.send_monthly_report", "schedule": crontab(day_of_month=1, hour=7, minute=0)},
}

_app = None


def flask_app():
    global _app
    if _app is None:
        from app import create_app
        _app = create_app()
    return _app


# ---------------- helpers ----------------
def send_mail(to, subject, html):
    if not os.getenv("SMTP_HOST"):
        with open(os.path.join(os.path.dirname(os.path.dirname(__file__)), "outbox.log"), "a", encoding="utf-8") as f:
            f.write(f"\n--- {datetime.now().isoformat()} | to: {to} | {subject}\n{html}\n")
        return
    msg = MIMEText(html, "html")
    msg["Subject"], msg["To"] = subject, to
    msg["From"] = os.getenv("MAIL_FROM", os.getenv("SMTP_USER", "noreply@trek.local"))
    with smtplib.SMTP(os.getenv("SMTP_HOST"), int(os.getenv("SMTP_PORT", 587))) as s:
        s.starttls()
        if os.getenv("SMTP_USER"):
            s.login(os.getenv("SMTP_USER"), os.getenv("SMTP_PASS", ""))
        s.send_message(msg)


def post_gchat(text):
    url = os.getenv("GCHAT_WEBHOOK_URL")
    if not url:
        return
    req = urllib.request.Request(url, data=json.dumps({"text": text}).encode(),
                                 headers={"Content-Type": "application/json; charset=UTF-8"})
    urllib.request.urlopen(req, timeout=10)


# ---------------- a) daily reminders ----------------
@celery.task(name="tasks.jobs.send_daily_reminders")
def send_daily_reminders(days_ahead=3):
    from models import Booking, Trek
    sent = 0
    with flask_app().app_context():
        today = date.today()
        treks = Trek.query.filter(Trek.start_date >= today,
                                  Trek.start_date <= today + timedelta(days=days_ahead),
                                  Trek.status.in_(["Open", "Closed", "Approved"])).all()
        for t in treks:
            left = (t.start_date - today).days
            for b in Booking.query.filter_by(trek_id=t.id, status="Booked").all():
                u = b.user
                if u.is_blacklisted or not u.is_active_flag:
                    continue
                body = (f"<p>Hi {u.full_name or u.username},</p>"
                        f"<p>Your trek <b>{t.name}</b> ({t.location}) starts on <b>{t.start_date}</b> "
                        f"({'today' if left == 0 else f'in {left} day(s)'}).</p>"
                        f"<p><b>Instructions:</b> {t.instructions or 'Carry water, ID proof and comfortable shoes.'}</p>")
                send_mail(u.email, f"Reminder: {t.name} starts {t.start_date}", body)
                post_gchat(f"Reminder for {u.username}: {t.name} starts {t.start_date}. "
                           f"{t.instructions or ''}")
                sent += 1
    return sent


# ---------------- b) monthly report ----------------
@celery.task(name="tasks.jobs.send_monthly_report")
def send_monthly_report(year=None, month=None):
    from models import Booking, Trek, User
    with flask_app().app_context():
        if not (year and month):  # default: previous month
            first = date.today().replace(day=1)
            prev = first - timedelta(days=1)
            year, month = prev.year, prev.month
        start = date(year, month, 1)
        end = date(year + (month == 12), (month % 12) + 1, 1)

        conducted = Trek.query.filter(Trek.status == "Completed", Trek.start_date >= start,
                                      Trek.start_date < end).all()
        ids = [t.id for t in conducted]
        bookings = Booking.query.filter(Booking.trek_id.in_(ids), Booking.status == "Completed").all() if ids else []
        participants = {b.user_id for b in bookings}
        names = {t.id: t.name for t in conducted}
        popular = Counter(names[b.trek_id] for b in bookings).most_common(5)

        rows = "".join(f"<tr><td>{n}</td><td>{c}</td></tr>" for n, c in popular) or \
               "<tr><td colspan='2'>No data</td></tr>"
        html = f"""<html><body style="font-family:Arial">
        <h2>Trekking Activity Report - {start.strftime('%B %Y')}</h2>
        <ul><li>Treks conducted: <b>{len(conducted)}</b></li>
            <li>Users participated: <b>{len(participants)}</b></li>
            <li>Total completed bookings: <b>{len(bookings)}</b></li></ul>
        <h3>Popular treks</h3>
        <table border="1" cellpadding="6" cellspacing="0"><tr><th>Trek</th><th>Participants</th></tr>{rows}</table>
        </body></html>"""
        admin = User.query.filter_by(role="admin").first()
        send_mail(admin.email, f"Monthly trekking report - {start.strftime('%B %Y')}", html)
    return {"treks": len(conducted), "users": len(participants)}


# ---------------- c) user-triggered CSV export ----------------
@celery.task(name="tasks.jobs.export_booking_history")
def export_booking_history(user_id):
    from models import Booking, Trek, User
    with flask_app().app_context():
        from models import db
        u = db.session.get(User, user_id)
        fname = f"bookings_{user_id}_{datetime.now():%Y%m%d%H%M%S}.csv"
        path = os.path.join(flask_app().config["EXPORT_DIR"], fname)
        with open(path, "w", newline="", encoding="utf-8") as f:
            w = csv.writer(f)
            w.writerow(["User ID", "Trek Name", "Location", "Booking Status",
                        "Booking Date", "Trek Start Date", "Trek End Date"])
            for b in Booking.query.filter_by(user_id=user_id).order_by(Booking.booking_date).all():
                t = db.session.get(Trek, b.trek_id)
                w.writerow([user_id, t.name, t.location, b.status,
                            b.booking_date.date() if b.booking_date else "", t.start_date or "", t.end_date or ""])
        send_mail(u.email, "Your booking history export is ready",
                  f"<p>Hi {u.full_name or u.username}, your CSV export ({fname}) is ready to download from your dashboard.</p>")
    return fname
