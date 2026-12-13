import pytest
from sqlalchemy.ext.asyncio import AsyncSession, create_async_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker

from httpx import AsyncClient, ASGITransport
from src.db import Base
from src.main import app
from src.db import get_session

engine = create_async_engine("sqlite+aiosqlite:///mydb_test2.db")

Session = sessionmaker(engine, class_=AsyncSession)

@pytest.fixture
async def db():
 async with Session() as s:
  yield s




@pytest.fixture
async def client():
 async def override_get_session():
   async with Session() as s:
    yield s
 app.dependency_overrides[get_session] = override_get_session
 async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.drop_all)

        await conn.run_sync(Base.metadata.create_all)
 async with AsyncClient(transport= ASGITransport(app),base_url="http://test") as client:
  yield client
 app.dependency_overrides.pop(get_session, None)
 # app.dependency_overrides.clear()
