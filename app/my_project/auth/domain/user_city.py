from ...extensions import db


class UserCity(db.Model):
    __tablename__ = "user_cities"

    user_id = db.Column(db.Integer, db.ForeignKey("users.id"), primary_key=True)
    city_id = db.Column(db.Integer, db.ForeignKey("cities.id"), primary_key=True)

    user = db.relationship("User", back_populates="favourites")
    city = db.relationship("City")

    def to_dict(self):
        return {
            "user_id": self.user_id,
            "city": self.city.to_dict() if self.city else None
        }
