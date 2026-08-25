# Iberian Ops Project API

FastAPI asíncrona con SQLAlchemy, Alembic, autenticación firmada por roles y seed
idempotente. La API se publica bajo `/api/v1` y Swagger en `/docs`.

Desde este directorio:

```powershell
uv sync --frozen
uv run alembic upgrade head
uv run uvicorn app.main:app --reload
```

Para una ejecución local sin PostgreSQL, define
`DATABASE_URL_OVERRIDE=sqlite+aiosqlite:///./iop-demo.db`. Consulta el README de
la raíz para las cuentas y los flujos de demostración.
