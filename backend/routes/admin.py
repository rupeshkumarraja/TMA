from flask import Blueprint, request, jsonify
from sqlalchemy import func
from models import db, User, StaffProfile, Booking
from models.trek import Trek
from utils.security import role_required
from utils.cache import invalidate

admin_bp = Blueprint("admin", __name__, url_prefix="/api/admin")

DIFFICULTIES = {"Easy", "Moderate", "Hard"}
STATUSES = {"Pending", "Approved", "Open", "Closed", "Completed"}


def _validate_trek(d, partial=False):
    req = ["name", "location", "difficulty", "duration_days", "available_slots"]
    if not partial:
        missing = [k for k in req if d.get(k) in (None, "")]
        if missing:
            return f"Missing: {', '.join(missing)}"
    if "difficulty" in d and d["difficulty"] not in DIFFICULTIES:
        return "difficulty must be Easy/Moderate/Hard"
    if "status" in d and d["status"] not in STATUSES:
        return "invalid status"
    for k in ("duration_days", "available_slots"):
        if k in d and (not str(d[k]).isdigit() or int(d[k]) < 0):
            return f"{k} must be a non-negative integer"
    return None


@admin_bp.get("/dashboard")
@role_required("admin")
def dashboard(me):
    popular = (db.session.query(Trek.name, func.count(Booking.id))
               .join(Booking, Booking.trek_id == Trek.id)
               .filter(Booking.status != "Cancelled")
               .group_by(Trek.id).order_by(func.count(Booking.id).desc()).limit(5).all())
    return jsonify(
        total_treks=Trek.query.count(),
        total_users=User.query.filter_by(role="user").count(),
        total_staff=User.query.filter_by(role="staff").count(),
        total_bookings=Booking.query.count(),
        popular=[{"name": n, "bookings": c} for n, c in popular],
    )


# ---------- treks ----------
@admin_bp.get("/treks")
@role_required("admin")
def list_treks(me):
    q = request.args.get("q", "")
    qs = Trek.query
    if q:
        qs = qs.filter(Trek.name.ilike(f"%{q}%") | Trek.location.ilike(f"%{q}%"))
    return jsonify([t.to_dict() for t in qs.all()])


@admin_bp.post("/treks")
@role_required("admin")
def create_trek(me):
    d = request.get_json() or {}
    err = _validate_trek(d)
    if err:
        return jsonify(error=err), 400
    t = Trek(**{k: v for k, v in d.items() if hasattr(Trek, k) and k != "id"})
    db.session.add(t)
    db.session.commit()
    invalidate()
    return jsonify(t.to_dict()), 201


@admin_bp.put("/treks/<int:tid>")
@role_required("admin")
def update_trek(me, tid):
    t = db.get_or_404(Trek, tid)
    d = request.get_json() or {}
    err = _validate_trek(d, partial=True)
    if err:
        return jsonify(error=err), 400
    for k, v in d.items():
        if hasattr(Trek, k) and k != "id":
            setattr(t, k, v)
    db.session.commit()
    invalidate()
    return jsonify(t.to_dict())


@admin_bp.delete("/treks/<int:tid>")
@role_required("admin")
def delete_trek(me, tid):
    t = db.get_or_404(Trek, tid)
    if Booking.query.filter_by(trek_id=tid, status="Booked").count():
        return jsonify(error="Trek has active bookings; close it instead"), 409
    db.session.delete(t)
    db.session.commit()
    invalidate()
    return jsonify(ok=True)


@admin_bp.post("/treks/<int:tid>/assign")
@role_required("admin")
def assign_staff(me, tid):
    t = db.get_or_404(Trek, tid)
    sid = (request.get_json() or {}).get("staff_id")
    sp = db.session.get(StaffProfile, sid) if sid else None
    if not sp or sp.user.is_blacklisted or sp.status != "Active":
        return jsonify(error="Staff not found or not active"), 400
    t.assigned_staff_id = sp.id
    db.session.commit()
    invalidate()
    return jsonify(t.to_dict())


# ---------- staff ----------
@admin_bp.get("/staff")
@role_required("admin")
def list_staff(me):
    q = request.args.get("q", "")
    qs = StaffProfile.query
    if q:
        qs = qs.filter(StaffProfile.name.ilike(f"%{q}%"))
    return jsonify([s.to_dict() for s in qs.all()])


@admin_bp.post("/staff")
@role_required("admin")
def add_staff(me):
    """Creates the staff login. Password hashing helper comes from YOUR auth module."""
    d = request.get_json() or {}
    for k in ("username", "email", "name", "password"):
        if not d.get(k):
            return jsonify(error=f"{k} is required"), 400
    if User.query.filter((User.username == d["username"]) | (User.email == d["email"])).first():
        return jsonify(error="Username or email already exists"), 409
    from routes.auth import hash_password  # TODO (YOU): define in routes/auth.py
    u = User(username=d["username"], email=d["email"], role="staff",
             full_name=d["name"], phone=d.get("contact"),
             password_hash=hash_password(d["password"]))
    db.session.add(u)
    db.session.flush()
    sp = StaffProfile(user_id=u.id, name=d["name"], contact=d.get("contact"))
    db.session.add(sp)
    db.session.commit()
    return jsonify(sp.to_dict()), 201


# ---------- users ----------
@admin_bp.get("/users")
@role_required("admin")
def list_users(me):
    q = request.args.get("q", "")
    qs = User.query.filter(User.role != "admin")
    if q:
        qs = qs.filter(User.username.ilike(f"%{q}%") | User.email.ilike(f"%{q}%")
                       | User.full_name.ilike(f"%{q}%"))
    return jsonify([u.to_dict() for u in qs.all()])


@admin_bp.post("/users/<int:uid>/status")
@role_required("admin")
def set_user_status(me, uid):
    u = db.get_or_404(User, uid)
    if u.role == "admin":
        return jsonify(error="Cannot modify admin"), 400
    d = request.get_json() or {}
    if "is_active" in d:
        u.is_active_flag = bool(d["is_active"])
    if "is_blacklisted" in d:
        u.is_blacklisted = bool(d["is_blacklisted"])
    if u.role == "staff" and u.staff_profile:
        u.staff_profile.status = "Active" if (u.is_active_flag and not u.is_blacklisted) else "Inactive"
    db.session.commit()
    return jsonify(u.to_dict())


# ---------- bookings / history ----------
@admin_bp.get("/bookings")
@role_required("admin")
def all_bookings(me):
    out = []
    for b in Booking.query.order_by(Booking.booking_date.desc()).all():
        trek = db.session.get(Trek, b.trek_id)
        d = b.to_dict()
        d["user"] = b.user.username
        d["trek_name"] = trek.name if trek else None
        out.append(d)
    return jsonify(out)
