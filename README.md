# Trekking Management Application (V2)

## Run
Backend:  cd backend && pip install -r requirements.txt && python app.py   (needs Redis running for caching; app degrades gracefully without it)
Frontend: cd frontend && npm install && npm run serve   (proxies /api to :5000)

## Login
Admin is created in code on first start: username `admin`, password `admin123`
(override with env vars ADMIN_USERNAME / ADMIN_EMAIL / ADMIN_PASSWORD). Trekkers self-register.

## Celery (needs Redis running)
cd backend
celery -A tasks.jobs.celery worker --loglevel=info --pool=solo     # worker (--pool=solo on Windows)
celery -A tasks.jobs.celery beat --loglevel=info                   # scheduler (daily 08:00 reminders, monthly report on the 1st)
Mail goes to backend/outbox.log unless SMTP_* env vars are set; set GCHAT_WEBHOOK_URL for Google Chat reminders.
Quick test of a job:  python -c "from tasks.jobs import send_daily_reminders as t; print(t())"

## Report reminder
Declare the extent of AI use in your AI/LLM declaration and be ready to explain the code at the viva.
