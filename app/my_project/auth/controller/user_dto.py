from dataclasses import dataclass
from typing import Optional


@dataclass
class UserCreateDTO:
    full_name: str
    email: str
    city_id: int


@dataclass
class UserUpdateDTO:
    full_name: Optional[str] = None
    email: Optional[str] = None
    city_id: Optional[int] = None
