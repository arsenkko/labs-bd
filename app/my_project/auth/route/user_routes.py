from flask import Blueprint, jsonify, request
from ..dao.user_dao import UserDAO
from ..service.user_service import UserService
from ..controller.user_dto import UserCreateDTO, UserUpdateDTO

user_bp = Blueprint("users", __name__)
_user_service = UserService(UserDAO())


@user_bp.get("/")
def get_all_users():
    users = _user_service.list_users()
    return jsonify([u.to_dict(include_city=True) for u in users])


@user_bp.get("/<int:user_id>")
def get_user(user_id):
    user = _user_service.get_user(user_id)
    if not user:
        return jsonify({"message": "User not found"}), 404
    return jsonify(user.to_dict(include_city=True))


@user_bp.post("/")
def create_user():
    data = request.get_json()
    dto = UserCreateDTO(
        full_name=data["full_name"],
        email=data["email"],
        city_id=data["city_id"],
    )
    user = _user_service.create_user(dto)
    return jsonify(user.to_dict(include_city=True)), 201


@user_bp.put("/<int:user_id>")
def update_user(user_id):
    data = request.get_json()
    dto = UserUpdateDTO(
        full_name=data.get("full_name"),
        email=data.get("email"),
        city_id=data.get("city_id"),
    )
    user = _user_service.update_user(user_id, dto)
    if not user:
        return jsonify({"message": "User not found"}), 404
    return jsonify(user.to_dict(include_city=True))


@user_bp.delete("/<int:user_id>")
def delete_user(user_id):
    ok = _user_service.delete_user(user_id)
    if not ok:
        return jsonify({"message": "User not found"}), 404
    return jsonify({"message": "Deleted"}), 204


@user_bp.get("/by-city/<int:city_id>")
def get_users_by_city(city_id):
    users = _user_service.users_by_city(city_id)
    return jsonify([u.to_dict(include_city=True) for u in users])


@user_bp.post("/<int:user_id>/favourites/<int:city_id>")
def add_favourite_city(user_id, city_id):
    uc = _user_service.add_favourite_city(user_id, city_id)
    return jsonify(uc.to_dict()), 201


@user_bp.get("/with-favourites")
def get_users_with_favourites():
    users = _user_service.users_with_favourites()
    return jsonify([u.to_dict(include_city=True, include_favourites=True) for u in users])
