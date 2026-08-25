from collections.abc import AsyncIterator
from contextlib import asynccontextmanager
from typing import Literal

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from app.core.config import get_settings
from app.core.database import Base, async_session_factory, engine
from app.modules.platform import models as platform_models  # noqa: F401
from app.modules.platform.extended_router import router as extended_router
from app.modules.platform.router import router as platform_router
from app.modules.platform.seed import seed_demo


class HealthResponse(BaseModel):
    status: Literal["ok"] = "ok"


@asynccontextmanager
async def lifespan(_: FastAPI) -> AsyncIterator[None]:
    async with engine.begin() as connection:
        await connection.run_sync(Base.metadata.create_all)
    async with async_session_factory() as session:
        await seed_demo(session)
    yield
    await engine.dispose()


settings = get_settings()
app = FastAPI(
    title="Iberian Ops Project API",
    version="1.0.0-demo",
    debug=settings.app_debug,
    docs_url="/docs",
    openapi_url="/openapi.json",
    redoc_url="/redoc",
    lifespan=lifespan,
)
app.add_middleware(
    CORSMiddleware,
    allow_origins=[origin.strip() for origin in settings.cors_origins.split(",")],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
app.include_router(platform_router)
app.include_router(extended_router)


@app.get("/api/v1/health", response_model=HealthResponse, tags=["technical"])
async def health() -> HealthResponse:
    return HealthResponse()
