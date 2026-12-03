from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

from .user import User, StaffProfile  # noqa: E402
from .trek import Trek                # noqa: E402
from .booking import Booking          # noqa: E402
