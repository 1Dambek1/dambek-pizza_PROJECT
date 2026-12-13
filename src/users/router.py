from fastapi import APIRouter, Depends
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from src.db import get_session
from src.models.users import User

from .get_user import get_current_user
from .schema import CreateUser
from .utils import create_acces_token, hash_password

app = APIRouter(prefix="/users", tags=["users"])


@app.post("/register", description="Регистрация пользователей")
async def register(user_data: CreateUser, session: AsyncSession = Depends(get_session)):
    user = User(**user_data.model_dump())
    user.password = await hash_password(user.password)
    session.add(user)
    await session.flush()
    jwt = await create_acces_token(user.id, session)
    await session.commit()
    return {"jwt":jwt}


@app.get("/tests/users")
async def users(session: AsyncSession = Depends(get_session)):
    users = await session.scalars(select(User))
    return users.all()


@app.get("/get")
async def get_user(
    user: User = Depends(get_current_user), session: AsyncSession = Depends(get_session)
):
    return user
