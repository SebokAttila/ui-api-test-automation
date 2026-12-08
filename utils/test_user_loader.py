from dataclasses import dataclass
from pathlib import Path

import yaml

_USERS_PATH = Path(__file__).parent.parent / 'config' / 'users' / 'register_users.yml'


@dataclass(frozen=True)
class User:
    username: str
    password: str
    password_again: str


def load_users(path: Path = _USERS_PATH) -> list[User]:
    with open(path, encoding="utf-8") as f:
        data = yaml.safe_load(f)["users"]
    return [
        User(
            username=item.get("username") or "",
            password=str(item.get("password") or ""),
            password_again=str(item.get("password_again") or ""),
        )
        for item in data
    ]


def get_user(index: int) -> User:
    return load_users()[index]