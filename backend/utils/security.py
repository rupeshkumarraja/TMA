from functools import wraps
from flask import jsonify, session


def get_current_user():
    """Session-based auth: returns the logged-in User or None."""
    from models import db, User
    uid = session.get("uid")
    return db.session.get(User, uid) if uid else None


def role_required(*roles):
    """Role-based access control decorator used by every route file."""
    def deco(fn):
        @wraps(fn)
        def wrapper(*a, **kw):
            user = get_current_user()
            if user is None:
                return jsonify(error="Not authenticated"), 401
            if user.is_blacklisted or not user.is_active_flag:
                session.clear()
                return jsonify(error="Account deactivated or blacklisted"), 403
            if user.role not in roles:
                return jsonify(error="Forbidden"), 403
            return fn(user, *a, **kw)
        return wrapper
    return deco
