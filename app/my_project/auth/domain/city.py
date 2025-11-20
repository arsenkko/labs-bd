from ...extensions import db


class City(db.Model):
    __tablename__ = "cities"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(120), nullable=False, unique=True)

    users = db.relationship("User", back_populates="city")

    def to_dict(self):
        return {"id": self.id, "name": self.name}
