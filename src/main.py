import fastapi

from src.conn import get_current_user
from src.db import create_db
from src.orders.router import app as pizza_app
from src2.users.schema import UserRead


router = fastapi.APIRouter(prefix="/pizza")
app = fastapi.FastAPI(title="WinPizza", docs_url="/pizza/docs" )

router.include_router(pizza_app)
app.include_router(router)

@app.get("/echo")
async def echo():
    return True


@app.get("/create/db")
async def create_db_action():
    await create_db()
    return True


@app.get("/me")
async def me(user: UserRead = fastapi.Depends(get_current_user)) -> UserRead:
    return user
