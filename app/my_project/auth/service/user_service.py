from typing import List, Optional
from ..dao.user_dao import UserDAO
from ..domain.user import User
from ..controller.user_dto import UserCreateDTO, UserUpdateDTO


class UserService:
    def __init__(self, dao: UserDAO):
        self.dao = dao

    def list_users(self) -> List[User]:
        return self.dao.get_all()

    def get_user(self, user_id: int) -> Optional[User]:
        return self.dao.get_by_id(user_id)

    def create_user(self, dto: UserCreateDTO) -> User:
        return self.dao.create(dto.full_name, dto.email, dto.city_id)

    def update_user(self, user_id: int, dto: UserUpdateDTO) -> Optional[User]:
        user = self.dao.get_by_id(user_id)
        if not user:
            return None
        data = {}
        if dto.full_name is not None:
            data["full_name"] = dto.full_name
        if dto.email is not None:
            data["email"] = dto.email
        if dto.city_id is not None:
            data["city_id"] = dto.city_id
        return self.dao.update(user, **data)

    def delete_user(self, user_id: int) -> bool:
        user = self.dao.get_by_id(user_id)
        if not user:
            return False
        self.dao.delete(user)
        return True

    def users_by_city(self, city_id: int):
        return self.dao.get_by_city(city_id)

    def add_favourite_city(self, user_id: int, city_id: int):
        return self.dao.add_favourite_city(user_id, city_id)

    def users_with_favourites(self):
        return self.dao.get_all_with_favourites()
