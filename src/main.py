import fastapi

from src.db import create_db
from src.orders.router import app as pizza_app
from src.users.router import app as user_app
from src.middleware.logmiddleware import my_middleware
app = fastapi.FastAPI(title="WinPizza")
app.include_router(user_app)

app.include_router(pizza_app)

app.middleware("http")(my_middleware)

# /action/what

@app.get("/echo")
async def echo():
    return True


@app.get("/create/db")
async def create_db_action():
    await create_db()
    return True
