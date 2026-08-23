# Airsoft HQ

Airsoft HQ es la base de una futura aplicacion web para la gestion y la presencia
publica de un grupo de airsoft. El proyecto esta en una fase inicial: solo existen
la infraestructura tecnica, una pagina de comprobacion y un endpoint de salud.

## Arquitectura

El repositorio es un monorepo que contiene un monolito modular. Caddy proporciona
un unico origen, Nuxt sirve la aplicacion web, FastAPI expone la API tecnica y
PostgreSQL sera la base de datos principal.

El backend evolucionara por verticales con `package-by-feature` y una arquitectura
hexagonal pragmatica. Todavia no existen modulos de dominio ni bounded contexts.

Consulta [la vista general](docs/architecture/overview.md) y los
[ADR](docs/adr/) para conocer las decisiones vigentes.

## Stack

| Area | Tecnologias |
| --- | --- |
| Frontend | Nuxt 4, Vue 3, TypeScript, Pinia, Tailwind CSS, Nuxt UI |
| Backend | Python 3.13, FastAPI, Pydantic, SQLAlchemy 2, Alembic |
| Datos | PostgreSQL 17 |
| Calidad | ESLint, Vitest, Playwright, Ruff, mypy, pytest |
| Infraestructura | Docker Compose, Caddy |

## Requisitos

La ruta recomendada requiere Docker Engine con Docker Compose v2. Para ejecutar
las herramientas directamente en el host se necesita tambien:

- Node.js 22.21.1 o posterior, pnpm 10.22
- Python 3.13 y uv 0.9
- GNU Make, solo si se desea usar los atajos del `Makefile`

## Inicio rapido

1. Crea la configuracion local:

   ```bash
   cp .env.example .env
   ```

   En PowerShell usa `Copy-Item .env.example .env`.

2. Cambia `POSTGRES_PASSWORD` en `.env` si el entorno no es desechable.

3. Construye y levanta la plataforma:

   ```bash
   docker compose up --build
   ```

4. Comprueba los servicios:

   ```text
   Web:    http://localhost:8080/
   Health: http://localhost:8080/api/v1/health
   Docs:   http://localhost:8080/api/docs
   ```

5. Deten los contenedores con `docker compose down`. El volumen de PostgreSQL se
   conserva entre ejecuciones.

Los equivalentes abreviados son `make dev`, `make down` y `make build`.

## Desarrollo sin Docker

Instala las dependencias desde la raiz y arranca Nuxt:

```bash
pnpm install --frozen-lockfile
pnpm dev
```

Instala las dependencias del backend y arranca FastAPI:

```bash
cd apps/api
uv sync --frozen
uv run uvicorn app.main:app --reload
```

Las variables se cargan desde `.env`. El host de PostgreSQL predeterminado es el
nombre de servicio `postgres`; si la API se ejecuta fuera de Docker debe ajustarse
a una instancia accesible desde el host.

## Calidad y tests

Frontend, desde la raiz:

```bash
pnpm lint
pnpm typecheck
pnpm test
pnpm build
pnpm test:e2e
```

Backend, desde `apps/api`:

```bash
uv run ruff check .
uv run ruff format --check .
uv run mypy app
uv run pytest
```

Valida la configuracion de contenedores con `docker compose config --quiet`.
`make test`, `make lint` y `make typecheck` agrupan las comprobaciones habituales.

## Migraciones

Alembic esta inicializado, pero no hay migraciones vacias. Cuando exista el primer
modelo persistido, la migracion se generara desde `apps/api` o dentro del contenedor
de la API:

```bash
uv run alembic revision --autogenerate -m "describe change"
uv run alembic upgrade head
```

## Estructura

```text
airsoft-hq/
|-- apps/
|   |-- api/                 # API tecnica FastAPI
|   `-- web/                 # Aplicacion Nuxt minima
|-- packages/
|   `-- contracts/           # Reservado para contratos explicitos
|-- infra/
|   |-- caddy/               # Reverse proxy de mismo origen
|   `-- docker/              # Imagenes de las aplicaciones
|-- docs/
|   |-- adr/                 # Decisiones arquitectonicas
|   `-- architecture/        # Vista general del sistema
|-- .github/workflows/       # Integracion continua
|-- compose.yml
`-- Makefile
```

## Convenciones

- Las funcionalidades se incorporan como verticales completas y cohesionadas.
- Cada modulo de backend posee su dominio y sus adaptadores; `shared` se mantiene pequeno.
- La API publica se versiona bajo `/api/v1`.
- La configuracion sensible procede del entorno y `.env` nunca se versiona.
- Cada cambio debe superar lint, tipos, tests y build antes de integrarse.
- Las decisiones estructurales relevantes se registran mediante ADR.

## Estado actual

El bootstrap incluye la pagina inicial, `GET /api/v1/health`, configuracion de base
de datos, Alembic, contenedores, proxy, pruebas de humo y CI. No incluye usuarios,
autenticacion, eventos, arsenal, loadouts, administracion ni otros modulos de negocio.
