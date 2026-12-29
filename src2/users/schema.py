from pydantic import BaseModel


class UserProfile(BaseModel):
    username: str

    name: str
    surname: str
    address: str


class CreateUser(UserProfile):
    password: str


class UserRead(UserProfile):
    id: int
