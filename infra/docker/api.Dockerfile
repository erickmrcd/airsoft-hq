FROM ghcr.io/astral-sh/uv:0.9.13-python3.13-bookworm-slim

ENV PATH="/opt/venv/bin:$PATH"
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1
ENV UV_COMPILE_BYTECODE=1
ENV UV_LINK_MODE=copy
ENV UV_PROJECT_ENVIRONMENT=/opt/venv

RUN groupadd --system app && useradd --system --gid app --home-dir /app app

WORKDIR /app

COPY apps/api/pyproject.toml apps/api/uv.lock apps/api/README.md ./

RUN uv sync --frozen --no-dev --no-install-project

COPY apps/api/app app
COPY apps/api/migrations migrations
COPY apps/api/alembic.ini ./

RUN uv sync --frozen --no-dev && chown -R app:app /app /opt/venv

USER app

EXPOSE 8000

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
