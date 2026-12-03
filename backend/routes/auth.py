import re
from flask import Blueprint, request, jsonify, session
from werkzeug.security import generate_password_hash, check_password_hash
from models import db, User
from utils.security import get_current_user

auth_bp = Blueprint("auth", __name__, url_prefix="/api/auth")
EMAIL_RE = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")


def hash_password(plain):
    return generate_password_hash(plain)


@auth_bp.post("/register")
def register():
    """Self-registration: always creates role 'user' (never admin/staff)."""
    d = request.get_json() or {}
    username, email = (d.get("username") or "").strip(), (d.get("email") or "").strip().lower()
    pw = d.get("password") or ""
    if len(username) < 3:
        return jsonify(error="Username must be at least 3 characters"), 400
    if not EMAIL_RE.match(email):
        return jsonify(error="Invalid email"), 400
    if len(pw) < 6:
        return jsonify(error="Password must be at least 6 characters"), 400
    if User.query.filter((User.username == username) | (User.email == email)).first():
        return jsonify(error="Username or email already taken"), 409
    u = User(username=username, email=email, password_hash=hash_password(pw), role="user",
             full_name=(d.get("full_name") or "").strip() or username, phone=(d.get("phone") or "").strip())
    db.session.add(u)
    db.session.commit()
    return jsonify(u.to_dict()), 201


@auth_bp.post("/login")
def login():
    d = request.get_json() or {}
    ident, pw = (d.get("username") or "").strip(), d.get("password") or ""
    u = User.query.filter((User.username == ident) | (User.email == ident.lower())).first()
    if not u or not check_password_hash(u.password_hash, pw):
        return jsonify(error="Invalid credentials"), 401
    if u.is_blacklisted:
        return jsonify(error="Your account has been blacklisted"), 403
    if not u.is_active_flag:
        return jsonify(error="Your account is deactivated"), 403
    session.clear()
    session["uid"] = u.id
    return jsonify(u.to_dict())


@auth_bp.post("/logout")
def logout():
    session.clear()
    return jsonify(ok=True)


@auth_bp.get("/me")
def me():
    u = get_current_user()
    return (jsonify(u.to_dict()), 200) if u else (jsonify(error="Not authenticated"), 401)
