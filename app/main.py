from contextlib import asynccontextmanager
import uvicorn
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from redis.asyncio import Redis
from sqladmin import Admin
from prometheus_fastapi_instrumentator import Instrumentator

from app.db.session import session, engine
from app.core.cors import origins
from app.api import api_router
from app.middleware.logging import log_requests
from app.core.config import setting
from app.adminpanel.admin import UserPanel
from app.adminpanel.admin_auth import AdminAuth


@asynccontextmanager
async def lifespan(app: FastAPI):
    app.state.redis = Redis.from_url(setting.REDIS_URL, decode_responses=True)
    yield
    await app.state.redis.aclose()
    await engine.dispose()


app = FastAPI(lifespan=lifespan)

app.include_router(api_router)

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
app.middleware("http")(log_requests)

authentication_backend = AdminAuth(secret_key=setting.SECRET_KEY)
admin = Admin(app=app, session_maker=session, authentication_backend=authentication_backend)
admin.add_model_view(UserPanel)

Instrumentator().instrument(app).expose(app)

if __name__ == "__main__":
    uvicorn.run("main:app", reload=True)
