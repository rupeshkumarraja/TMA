from datetime import date
from sqlalchemy.orm import validates
from . import db


class Trek(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(120), nullable=False)
    location = db.Column(db.String(120), nullable=False)
    difficulty = db.Column(db.String(10), nullable=False)          # Easy | Moderate | Hard
    duration_days = db.Column(db.Integer, nullable=False)
    available_slots = db.Column(db.Integer, nullable=False, default=0)
    assigned_staff_id = db.Column(db.Integer, db.ForeignKey("staff_profile.id"), nullable=True)
    status = db.Column(db.String(10), nullable=False, default="Pending")  # Pending|Approved|Open|Closed|Completed
    start_date = db.Column(db.Date)
    end_date = db.Column(db.Date)
    description = db.Column(db.Text)
    instructions = db.Column(db.Text)   # used in reminder messages
    price = db.Column(db.Float, default=0)

    @validates("start_date", "end_date")
    def _to_date(self, key, v):
        if isinstance(v, str):
            return date.fromisoformat(v) if v else None
        return v

    def to_dict(self):
        return dict(id=self.id, name=self.name, location=self.location, difficulty=self.difficulty,
                    duration_days=self.duration_days, available_slots=self.available_slots,
                    assigned_staff_id=self.assigned_staff_id, status=self.status,
                    start_date=self.start_date.isoformat() if self.start_date else None,
                    end_date=self.end_date.isoformat() if self.end_date else None,
                    description=self.description, instructions=self.instructions, price=self.price)
