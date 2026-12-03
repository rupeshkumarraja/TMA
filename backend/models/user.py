from . import db


class User(db.Model):
    """Unified user model for admin / staff / user (trekker)."""
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(256), nullable=False)
    role = db.Column(db.String(10), nullable=False, default="user")  # admin | staff | user
    full_name = db.Column(db.String(120))
    phone = db.Column(db.String(20))
    is_active_flag = db.Column(db.Boolean, default=True)   # deactivate
    is_blacklisted = db.Column(db.Boolean, default=False)  # blacklist
    created_at = db.Column(db.DateTime, server_default=db.func.now())

    def to_dict(self):
        return dict(id=self.id, username=self.username, email=self.email, role=self.role,
                    full_name=self.full_name, phone=self.phone,
                    is_active=self.is_active_flag, is_blacklisted=self.is_blacklisted)


class StaffProfile(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("user.id"), unique=True, nullable=False)
    name = db.Column(db.String(120), nullable=False)
    contact = db.Column(db.String(60))
    status = db.Column(db.String(20), default="Active")
    user = db.relationship("User", backref=db.backref("staff_profile", uselist=False))

    def to_dict(self):
        return dict(id=self.id, user_id=self.user_id, name=self.name,
                    contact=self.contact, status=self.status,
                    blacklisted=self.user.is_blacklisted if self.user else False)
