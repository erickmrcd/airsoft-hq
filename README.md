# Iberian Ops Project

Demo funcional de la plataforma oficial de Iberian Ops Project para organizar partidas de airsoft en **Terradillos 2.0**. Incluye la experiencia completa del jugador y un modo operativo táctil para recibir asistentes, cobrar en efectivo y gestionar alquileres desde móvil o tablet.

No es un mockup estático: Nuxt consume una API FastAPI real, los datos se guardan en PostgreSQL y las acciones administrativas quedan auditadas.

## Inicio rápido con Docker

Requisito: Docker Engine con Docker Compose v2.

```powershell
Copy-Item .env.example .env
docker compose up --build
```

En macOS o Linux, usa `cp .env.example .env` para el primer comando.

Cuando los cuatro servicios estén sanos:

| Servicio | URL |
| --- | --- |
| Aplicación web | http://localhost:5173 |
| API | http://localhost:8000 |
| Swagger | http://localhost:8000/docs |
| Web y API bajo un mismo origen (Caddy) | http://localhost:8080 |
| Health check | http://localhost:8000/api/v1/health |

La primera ejecución crea el esquema y carga automáticamente los datos demo. PostgreSQL se conserva en el volumen `postgres_data`. Para detener la plataforma:

```powershell
docker compose down
```

## Usuarios demo

Todos usan la contraseña **`IopDemo2026!`**.

| Perfil | Email | Uso |
| --- | --- | --- |
| Jugador | `player@iberianops.demo` | Inscripción, perfil, cancelaciones y réplicas |
| Organizador | `organizer@iberianops.demo` | Partidas, jugadores y control de campo |
| Administrador | `admin@iberianops.demo` | Acceso administrativo completo |

Las contraseñas se guardan con PBKDF2 y las rutas privadas comprueban los roles `PLAYER`, `ORGANIZER` y `ADMIN` en el backend.

## Cómo hacer la demo

### Flujo principal: de la web al control de campo

1. Abre http://localhost:5173 con una ventana móvil.
2. En la portada, revisa la próxima partida, sus tres modos, el precio y las plazas.
3. Pulsa **Apuntarme** y crea una cuenta de jugador o inicia sesión. Al terminar el alta volverás al mismo punto.
4. Completa el asistente: uniformidad, recomendación de Equipo Rojo o Árido, rol, réplica y alquiler.
5. Confirma y muestra el resumen **10 € — pago en efectivo en el campo**.
6. En **Mi cuenta**, abre la inscripción para consultar detalles o pulsar **No podré asistir**.
7. Cierra sesión o vuelve a `/login`; elige **Organizador**.
8. Abre **Partida de hoy** y pulsa **Abrir control de partida**.
9. Busca por alias, nombre o teléfono. Usa **Ha llegado** y **Marcar pagado**; los contadores se actualizan al instante.
10. Abre **Más** para marcar no presentado, cancelación tardía o avanzar un alquiler. El historial muestra quién hizo cada cambio.

La partida del día se genera con la fecha local al cargar el seed, por lo que este flujo siempre está disponible.

### Réplicas e inscripción

1. Entra como jugador y abre **Mis réplicas**.
2. Añade una réplica, indicando modelo, plataforma, tipo y categoría.
3. Edita o elimina la ficha desde la misma pantalla.
4. Abre una partida futura y comprueba que aparece como opción en el paso de réplica.

### Alquiler

1. Durante la inscripción elige **Sí, necesito alquilar**.
2. Selecciona una de las cuatro plataformas y confirma el suplemento de **20 €**.
3. El resumen mostrará 30 € para una estándar o 35 € para una guionizada, siempre en efectivo.
4. Como organizador, filtra por **Alquileres**, valida la solicitud y avanza por pendiente, entregado y devuelto.

La demo no solicita ni almacena fotografías de DNI ni documentación identificativa. La verificación se realiza fuera de la aplicación con la organización.

### Preparar una partida

1. Como organizador abre **Partidas**.
2. Crea una estándar o guionizada; configura fecha, horas, capacidad, precio, modos, plazos y cupos especiales por equipo.
3. Usa **Editar**, **Duplicar**, **Publicar**, **Abrir/Cerrar inscripción** o **Cancelar partida**.
4. Al duplicar se conservan modos, capacidad, descripción y cupos, y la copia queda como borrador con una fecha posterior.

## Funcionalidad incluida

- Portada y catálogo de partidas obtenidos de la API.
- Registro público en `/register`, sesión automática, recuperación de contraseña preparada y edición básica de perfil.
- Partidas estándar de 10 € y guionizadas de 15 €, con modos configurables.
- Terradillos 2.0 modelado como `GameField` extensible con localidad, provincia, código postal, coordenadas y enlace oficial de Google Maps.
- Equipos Rojo y Árido recomendados a partir de un catálogo de camuflajes.
- Cupos por equipo para Apoyo, DMR y Sniper.
- Inscripción guiada en seis pasos con resumen de pago en efectivo.
- Perfil privado, próximas partidas, incidencias y CRUD completo de réplicas.
- Solicitudes de alquiler sobre cuatro plataformas configurables, sin datos documentales sensibles.
- Cancelación dentro y fuera de plazo, no presentado e incidencias de asistencia.
- Dashboard del día y control de campo con búsqueda, filtros, acciones rápidas, deshacer y auditoría.
- Administración de partidas y vista agregada de jugadores sin exponer datos personales innecesarios.

## Datos seed

El seed es idempotente e incluye:

- Terradillos 2.0 en **37882 Terradillos, Salamanca** (`40.8378518, -5.541386`), Equipo Rojo y Equipo Árido;
- 10 camuflajes y 9 modos de juego;
- 4 plataformas de alquiler;
- 55 cuentas ficticias en total, incluidas las tres cuentas demo;
- una partida operativa para el día actual;
- **Partida Terradillos — 30 agosto 2026**, con 47 de 60 plazas y Mata Mata, Baja Confirmada y Demolición;
- **Partida Terradillos — 13 septiembre 2026**;
- la guionizada **Operation Broken Signal**.

## Arquitectura

```text
Navegador
   ├── http://localhost:5173 ── Nuxt 4 / Vue 3 / Pinia
   └── http://localhost:8080 ── Caddy
                                  ├── /api/* → FastAPI
                                  └── /*     → Nuxt

FastAPI ── SQLAlchemy async / Alembic ── PostgreSQL 17
```

El repositorio mantiene un monorepo sencillo:

```text
apps/web/                       aplicación Nuxt, páginas, stores y tests
apps/api/app/modules/platform/ modelos, seguridad, seed y API de negocio
apps/api/migrations/            migraciones Alembic
apps/api/tests/                 pruebas de integración FastAPI
infra/caddy/                    proxy de mismo origen
infra/docker/                   imágenes de desarrollo
compose.yml                     web, API, PostgreSQL y Caddy
```

La API de negocio está versionada bajo `/api/v1`. Swagger documenta autenticación, partidas, camuflajes, réplicas, inscripciones, alquileres y endpoints administrativos.

Las cuentas creadas públicamente reciben siempre el rol `PLAYER`. El alias y el email son únicos; no se puede solicitar un rol administrativo desde el formulario ni desde el contrato de la API.

## Desarrollo local

Frontend (Node.js 22.21.1 y pnpm 10.22):

```powershell
corepack enable
pnpm install --frozen-lockfile
pnpm dev
```

Backend (Python 3.13 y uv):

```powershell
Set-Location apps/api
uv sync --frozen
$env:DATABASE_URL_OVERRIDE = "sqlite+aiosqlite:///./iop-demo.db"
uv run uvicorn app.main:app --reload
```

Sin `DATABASE_URL_OVERRIDE`, la API usa las variables PostgreSQL de `.env`. Cambiar entre SQLite y PostgreSQL no afecta al dominio ni a los endpoints.

Migraciones:

```powershell
Set-Location apps/api
uv run alembic upgrade head
```

En la demo, el arranque también aplica `create_all` para que `docker compose up --build` sea autosuficiente. La migración inicial permite gestionar el esquema explícitamente fuera de ese flujo.

## Calidad

Frontend:

```powershell
pnpm lint
pnpm typecheck
pnpm test
pnpm build
pnpm test:e2e
```

Backend, desde `apps/api`:

```powershell
uv run ruff check .
uv run ruff format --check .
uv run mypy app
uv run pytest
```

Playwright cubre navegación pública, inscripción y cancelación móvil, login y el modo campo en 390, 768 y 1024 px. También comprueba la ausencia de scroll horizontal en 375, 390, 430, 768, 1024 y 1440 px. Vitest valida el contenido principal y pytest recorre autenticación, inscripción, alquiler, check-in, pago, réplicas y administración de partidas.

## Decisiones de seguridad de la demo

- No existe pasarela de pago: no hay Stripe, PayPal, tarjetas ni transferencias.
- El pago solo puede pasar de pendiente a `PAID_CASH` por un organizador.
- No se almacena DNI ni documentación identificativa.
- CORS se limita a los orígenes locales configurados.
- Las acciones administrativas importantes se registran con actor y hora.
- Cambia `APP_SECRET` y `POSTGRES_PASSWORD` antes de usar el proyecto fuera de una demo local.
