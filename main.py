from fastapi import FastAPI
from routes import users_routes
from models.users import User
from models.notes import Note
from contextlib import asynccontextmanager
from config.db import engine, Base
from routes import notes_routes
from fastapi.middleware.cors import CORSMiddleware
from config.settings import settings


@asynccontextmanager
async def lifespan(_app: FastAPI):
    async with engine.begin() as connect:
        await connect.run_sync(Base.metadata.create_all)
    yield
    await engine.dispose()


app = FastAPI(lifespan=lifespan)


app.add_middleware(
    CORSMiddleware,
    allow_origins=[settings.frontend_url],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(router=users_routes.router, prefix="/auth", tags=["users_auth"])
app.include_router(router=notes_routes.router, prefix="/notes", tags=["notes"])


@app.get("/health")
def get_health():
    return {"success": "app running successfully"}
