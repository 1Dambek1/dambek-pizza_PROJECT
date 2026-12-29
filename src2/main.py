import fastapi

from src2.db import create_db
from src2.users.router import app as user_app
app = fastapi.FastAPI(title="WinPizza module users")
app.include_router(user_app)
router = fastapi.APIRouter(prefix="/users")
app = fastapi.FastAPI(title="WinPizza", docs_url="/pizza/docs" )

router.include_router(user_app)
app.include_router(router)
@app.get("/echo")
async def echo():
    return True


@app.get("/create/db")
async def create_db_action():
    await create_db()
    return True
