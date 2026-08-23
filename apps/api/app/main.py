from collections.abc import AsyncIterator
from contextlib import asynccontextmanager
from typing import Literal

from fastapi import FastAPI
from pydantic import BaseModel

from app.core.config import get_settings
from app.core.database import engine


class HealthResponse(BaseModel):
    status: Literal["ok"] = "ok"


@asynccontextmanager
async def lifespan(_: FastAPI) -> AsyncIterator[None]:
    yield
    await engine.dispose()


settings = get_settings()
app = FastAPI(
    title="Airsoft HQ API",
    version="0.1.0",
    debug=settings.app_debug,
    docs_url="/api/docs",
    openapi_url="/api/openapi.json",
    redoc_url="/api/redoc",
    lifespan=lifespan,
)


@app.get("/api/v1/health", response_model=HealthResponse, tags=["technical"])
async def health() -> HealthResponse:
    return HealthResponse()
