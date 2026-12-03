from . import db


class Booking(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("user.id"), nullable=False)
    trek_id = db.Column(db.Integer, db.ForeignKey("trek.id"), nullable=False)
    booking_date = db.Column(db.DateTime, server_default=db.func.now())
    status = db.Column(db.String(12), default="Booked")  # Booked | Cancelled | Completed
    payment_status = db.Column(db.String(12), default="Pending")
    # Only one *active* booking per user per trek is enforced in the route logic;
    # cancelled rows are kept for history, so no DB-level unique constraint.

    user = db.relationship("User", backref="bookings")

    def to_dict(self, with_trek=None):
        d = dict(id=self.id, user_id=self.user_id, trek_id=self.trek_id,
                 booking_date=self.booking_date.isoformat() if self.booking_date else None,
                 status=self.status, payment_status=self.payment_status)
        if with_trek is not None:
            d["trek"] = with_trek.to_dict()
        return d
