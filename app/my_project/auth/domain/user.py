from ...extensions import db


class User(db.Model):
    __tablename__ = "users"

    id = db.Column(db.Integer, primary_key=True)
    full_name = db.Column(db.String(120), nullable=False)
    email = db.Column(db.String(150), unique=True, nullable=False)

    city_id = db.Column(db.Integer, db.ForeignKey("cities.id"), nullable=False)
    city = db.relationship("City", back_populates="users")

    favourites = db.relationship(
        "UserCity",
        back_populates="user",
        cascade="all, delete-orphan"
    )

    def to_dict(self, include_city=False, include_favourites=False):
        data = {
            "id": self.id,
            "full_name": self.full_name,
            "email": self.email,
            "city_id": self.city_id,
        }
        if include_city:
            data["city"] = self.city.to_dict() if self.city else None
        if include_favourites:
            data["favourites"] = [uc.city.to_dict() for uc in self.favourites]
        return data
