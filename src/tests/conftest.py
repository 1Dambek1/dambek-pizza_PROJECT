
import pytest_asyncio
from httpx import ASGITransport, AsyncClient
from sqlalchemy.ext.asyncio import AsyncSession, create_async_engine
from sqlalchemy.orm import sessionmaker

from src.db import get_session
from src.main import app

DATABASE_URL = "sqlite+aiosqlite:///mydb_test.db"


@pytest_asyncio.fixture
async def db_session():
    engine = create_async_engine(DATABASE_URL)
    Session = sessionmaker(engine, class_=AsyncSession)
    async with Session() as s:
        yield s


@pytest_asyncio.fixture
async def client(db_session):
    app.dependency_overrides[get_session] = get_session

    try:
        async with AsyncClient(
            transport=ASGITransport(app=app), base_url="http://test"
        ) as client:
            await client.get("/create/db")
            yield client
    finally:
        app.dependency_overrides.pop(get_session, None)
