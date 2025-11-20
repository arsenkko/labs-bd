from typing import List, Optional
from ...extensions import db
from ..domain.user import User
from ..domain.city import City
from ..domain.user_city import UserCity


class UserDAO:
    def get_all(self) -> List[User]:
        return User.query.all()

    def get_by_id(self, user_id: int) -> Optional[User]:
        return User.query.get(user_id)

    def create(self, full_name: str, email: str, city_id: int) -> User:
        user = User(full_name=full_name, email=email, city_id=city_id)
        db.session.add(user)
        db.session.commit()
        return user

    def update(self, user: User, **kwargs) -> User:
        for key, value in kwargs.items():
            setattr(user, key, value)
        db.session.commit()
        return user

    def delete(self, user: User) -> None:
        db.session.delete(user)
        db.session.commit()

    def get_by_city(self, city_id: int):
        return User.query.filter_by(city_id=city_id).all()

    def add_favourite_city(self, user_id: int, city_id: int) -> UserCity:
        uc = UserCity(user_id=user_id, city_id=city_id)
        db.session.add(uc)
        db.session.commit()
        return uc

    def get_all_with_favourites(self):
        return User.query.options(
            db.joinedload(User.favourites).joinedload(UserCity.city)
        ).all()
