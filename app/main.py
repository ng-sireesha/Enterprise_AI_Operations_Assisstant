from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.core.config import settings
from app.api.routes.v1 import router
from app.vector_store.manager import VectorStoreManager
from app.database.database import Base
from app.database.database import engine
from app.api.routes import debug
Base.metadata.create_all(bind=engine)


@asynccontextmanager
async def lifespan(app: FastAPI):
    VectorStoreManager().initialize()
    yield


app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    lifespan=lifespan
)

app.include_router(router)
app.include_router(debug.router, prefix="/api/v1/debug")