from flask import Blueprint, request, jsonify
from models import db, Booking
from models.trek import Trek
from utils.security import role_required
from utils.cache import cached, invalidate

user_bp = Blueprint("user", __name__, url_prefix="/api")

BROWSABLE = ("Approved", "Open")


@user_bp.get("/treks")
@role_required("user", "staff", "admin")
def browse(me):
    """Approved/open treks with search + filters, cached in Redis (60s expiry)."""
    q, diff = request.args.get("q", ""), request.args.get("difficulty", "")
    loc, dur = request.args.get("location", ""), request.args.get("duration", "")
    key = f"treks:{q}:{diff}:{loc}:{dur}"

    def produce():
        qs = Trek.query.filter(Trek.status.in_(BROWSABLE))
        if q:
            qs = qs.filter(Trek.name.ilike(f"%{q}%"))
        if diff:
            qs = qs.filter(Trek.difficulty == diff)
        if loc:
            qs = qs.filter(Trek.location.ilike(f"%{loc}%"))
        if dur.isdigit():
            qs = qs.filter(Trek.duration_days <= int(dur))
        return [t.to_dict() for t in qs.all()]

    return jsonify(cached(key, 60, produce))


@user_bp.post("/bookings")
@role_required("user")
def book(me):
    tid = (request.get_json() or {}).get("trek_id")
    t = db.session.get(Trek, tid) if tid else None
    if not t:
        return jsonify(error="Trek not found"), 404
    if t.status != "Open":
        return jsonify(error="Trek is not open for booking"), 400
    if Booking.query.filter_by(user_id=me.id, trek_id=tid, status="Booked").first():
        return jsonify(error="You already booked this trek"), 409
    # atomic slot decrement -> prevents overbooking under concurrent requests
    updated = (Trek.query.filter(Trek.id == tid, Trek.available_slots > 0)
               .update({"available_slots": Trek.available_slots - 1}))
    if not updated:
        db.session.rollback()
        return jsonify(error="No slots available"), 409
    b = Booking(user_id=me.id, trek_id=tid)
    db.session.add(b)
    db.session.commit()
    invalidate()
    return jsonify(b.to_dict()), 201


@user_bp.post("/bookings/<int:bid>/cancel")
@role_required("user")
def cancel(me, bid):
    b = db.get_or_404(Booking, bid)
    if b.user_id != me.id:
        return jsonify(error="Forbidden"), 403
    if b.status != "Booked":
        return jsonify(error="Only active bookings can be cancelled"), 400
    b.status = "Cancelled"
    Trek.query.filter_by(id=b.trek_id).update({"available_slots": Trek.available_slots + 1})
    db.session.commit()
    invalidate()
    return jsonify(b.to_dict())


@user_bp.get("/bookings")
@role_required("user")
def my_bookings(me):
    """Booking status + full trekking history (all statuses, newest first)."""
    rows = Booking.query.filter_by(user_id=me.id).order_by(Booking.booking_date.desc()).all()
    return jsonify([b.to_dict(with_trek=db.session.get(Trek, b.trek_id)) for b in rows])


@user_bp.get("/profile")
@role_required("user", "staff", "admin")
def get_profile(me):
    return jsonify(me.to_dict())


@user_bp.put("/profile")
@role_required("user")
def update_profile(me):
    d = request.get_json() or {}
    if "full_name" in d:
        me.full_name = d["full_name"].strip()[:120]
    if "phone" in d:
        ph = d["phone"].strip()
        if ph and not ph.replace("+", "").replace(" ", "").isdigit():
            return jsonify(error="Invalid phone number"), 400
        me.phone = ph
    db.session.commit()
    return jsonify(me.to_dict())


@user_bp.post("/export")
@role_required("user")
def export_history(me):
    """Trigger the async CSV export (Celery); frontend polls /export/<task_id>."""
    from tasks.jobs import export_booking_history
    try:
        task = export_booking_history.delay(me.id)
    except Exception:
        return jsonify(error="Job queue unavailable. Is Redis running?"), 503
    return jsonify(task_id=task.id), 202


@user_bp.get("/export/<task_id>")
@role_required("user")
def export_status(me, task_id):
    from tasks.jobs import celery
    r = celery.AsyncResult(task_id)
    if r.state == "SUCCESS":
        return jsonify(state="done", file=r.result)
    if r.state == "FAILURE":
        return jsonify(state="failed")
    return jsonify(state="pending")


@user_bp.get("/export/file/<fname>")
@role_required("user")
def export_download(me, fname):
    import os
    from flask import current_app, send_from_directory
    # users may only download their own exports
    if not fname.startswith(f"bookings_{me.id}_") or "/" in fname or "\\" in fname:
        return jsonify(error="Forbidden"), 403
    return send_from_directory(current_app.config["EXPORT_DIR"], fname, as_attachment=True)
