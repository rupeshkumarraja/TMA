from flask import Blueprint, request, jsonify
from models import db, Booking
from models.trek import Trek
from utils.security import role_required
from utils.cache import invalidate

staff_bp = Blueprint("staff", __name__, url_prefix="/api/staff")


def _own_trek(me, tid):
    """Only the assigned staff member may manage a trek."""
    t = db.get_or_404(Trek, tid)
    if not me.staff_profile or t.assigned_staff_id != me.staff_profile.id:
        return None
    return t


@staff_bp.get("/treks")
@role_required("staff")
def my_treks(me):
    if not me.staff_profile:
        return jsonify([])
    out = []
    for t in Trek.query.filter_by(assigned_staff_id=me.staff_profile.id).all():
        d = t.to_dict()
        d["registered"] = Booking.query.filter_by(trek_id=t.id, status="Booked").count()
        out.append(d)
    return jsonify(out)


@staff_bp.put("/treks/<int:tid>")
@role_required("staff")
def update_trek(me, tid):
    t = _own_trek(me, tid)
    if not t:
        return jsonify(error="Not your trek"), 403
    d = request.get_json() or {}
    if "available_slots" in d:
        if not str(d["available_slots"]).isdigit():
            return jsonify(error="available_slots must be a non-negative integer"), 400
        t.available_slots = int(d["available_slots"])
    if "status" in d:
        if d["status"] not in ("Open", "Closed"):
            return jsonify(error="Staff may only set Open or Closed"), 400
        if t.status in ("Pending", "Completed"):
            return jsonify(error=f"Cannot change a {t.status} trek"), 400
        t.status = d["status"]
    db.session.commit()
    invalidate()
    return jsonify(t.to_dict())


@staff_bp.get("/treks/<int:tid>/participants")
@role_required("staff")
def participants(me, tid):
    if not _own_trek(me, tid):
        return jsonify(error="Not your trek"), 403
    rows = Booking.query.filter_by(trek_id=tid).filter(Booking.status != "Cancelled").all()
    return jsonify([dict(booking_id=b.id, user_id=b.user_id, name=b.user.full_name or b.user.username,
                         email=b.user.email, phone=b.user.phone, status=b.status) for b in rows])


@staff_bp.post("/treks/<int:tid>/complete")
@role_required("staff")
def complete(me, tid):
    t = _own_trek(me, tid)
    if not t:
        return jsonify(error="Not your trek"), 403
    t.status = "Completed"
    Booking.query.filter_by(trek_id=tid, status="Booked").update({"status": "Completed"})
    db.session.commit()
    invalidate()
    return jsonify(t.to_dict())
