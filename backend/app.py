import os
from flask import Flask
from flask_cors import CORS
from models import db, User
from routes.auth import auth_bp, hash_password
from routes.admin import admin_bp
from routes.staff import staff_bp
from routes.user import user_bp

ADMIN_USERNAME = os.getenv("ADMIN_USERNAME", "admin")
ADMIN_EMAIL = os.getenv("ADMIN_EMAIL", "admin@trek.local")
ADMIN_PASSWORD = os.getenv("ADMIN_PASSWORD", "admin123")


def create_app():
    app = Flask(__name__)
    base = os.path.abspath(os.path.dirname(__file__))
    app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///" + os.path.join(base, "trekking.db")
    app.config["SECRET_KEY"] = os.getenv("SECRET_KEY", "dev-change-me")
    app.config["EXPORT_DIR"] = os.path.join(base, "exports")
    os.makedirs(app.config["EXPORT_DIR"], exist_ok=True)
    CORS(app, supports_credentials=True)
    db.init_app(app)

    for bp in (auth_bp, admin_bp, staff_bp, user_bp):
        app.register_blueprint(bp)

    with app.app_context():
        db.create_all()  # database created programmatically
        # exactly one pre-existing admin, created in code (no admin registration endpoint)
        if not User.query.filter_by(role="admin").first():
            db.session.add(User(username=ADMIN_USERNAME, email=ADMIN_EMAIL, role="admin",
                                full_name="Administrator", password_hash=hash_password(ADMIN_PASSWORD)))
            db.session.commit()
    return app


if __name__ == "__main__":
    create_app().run(debug=True, port=5000)
