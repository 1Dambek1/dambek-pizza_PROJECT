import uuid

import httpx
from fastapi import HTTPException
from pydantic import ValidationError

from src2.users.schema import UserRead


async def get_current_user(token: uuid.UUID) -> UserRead:

        async with httpx.AsyncClient() as client:
            response = await client.get(
                "http://localhost:8001/users/get", params={"token": str(token)}
            )
        return response.content

