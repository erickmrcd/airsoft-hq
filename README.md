# Iberian Ops Project

Demo funcional de la plataforma oficial de Iberian Ops Project para organizar partidas de airsoft en **Terradillos 2.0**. Cubre el ciclo completo de comunidad: descubrir, prepararse, apuntarse, jugar, recordar y volver; además de un modo operativo táctil para organización desde móvil o tablet.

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
4. Completa el asistente de siete pasos: datos, uniformidad, confirmación de Bando Boscoso o Bando Árido, rol, réplica, alquiler y resumen.
5. Confirma y muestra el resumen **10 € — pago en efectivo en el campo**.
6. En **Mi cuenta**, abre la inscripción para consultar detalles o pulsar **No podré asistir**.
7. Cierra sesión o vuelve a `/login`; elige **Organizador**.
8. Abre **Partida de hoy** y pulsa **Abrir control de partida**.
9. Busca por alias, nombre o teléfono. Usa **Ha llegado** y **Marcar pagado**; los contadores se actualizan al instante.
10. Abre **Más** para marcar no presentado, cancelación tardía o avanzar un alquiler. Registra el crono en julios/FPS y comprueba quién hizo cada cambio.

La partida del día se genera con la fecha local al cargar el seed, por lo que este flujo siempre está disponible.

### Réplicas e inscripción

1. Entra como jugador y abre **Mis réplicas**.
2. Añade una réplica, indicando modelo, plataforma, tipo, categoría, FPS y julios.
3. Edita o elimina la ficha desde la misma pantalla.
4. Comprueba la compatibilidad orientativa con Secundaria, Fusilero, Apoyo, DMR o Sniper. La medición de organización en campo sigue siendo la única oficial.
5. Abre una partida futura y comprueba que aparece como opción en el paso de réplica.

### Alquiler

1. Durante la inscripción elige **Sí, necesito alquilar**.
2. Selecciona uno de los packs completos (#1 M4 o #2 AK) y confirma el suplemento de **20 €**. Los packs #3 y #4 se muestran como configuración pendiente y no son reservables.
3. El resumen mostrará 30 € para una estándar o 35 € para una guionizada, siempre en efectivo.
4. Como organizador, filtra por **Alquileres**, aprueba la solicitud y avanza por aprobado, entregado y devuelto.

La demo no solicita ni almacena fotografías de DNI ni documentación identificativa. La verificación se realiza fuera de la aplicación con la organización.

### Preparar una partida

1. Como organizador abre **Partidas**.
2. Crea una estándar o guionizada; configura fecha, horas, capacidad, precio, modos, plazos y cupos especiales por equipo.
3. Usa **Editar**, **Duplicar**, **Publicar**, **Abrir/Cerrar inscripción** o **Cancelar partida**.
4. Al duplicar se conservan modos, capacidad, descripción y cupos, y la copia queda como borrador con una fecha posterior.

### Partida guionizada y briefing personal

1. Entra como jugador y abre **Operation Broken Signal** desde **Mis partidas**.
2. Consulta historia, fases, documentos, escuadra, jefe y los objetivos visibles para tu bando.
3. Pulsa **He leído el briefing**; el contador operativo pasa de 23/27 a 24/27.
4. Como organizador abre **Partidas → Operación** en Broken Signal para ver sus seis escuadras y cambiar el estado de los objetivos.

### Lista de espera

1. Abre **Partida Terradillos — Lista de espera demo**, que nace con 30/30 plazas.
2. Un jugador sin plaza puede completar el mismo asistente y pulsar **Unirme a la lista de espera**.
3. Al cancelar una inscripción activa, la primera persona en espera recibe automáticamente su plaza y una notificación en **Mi cuenta**.

### Después de jugar

1. Entra como jugador y abre la jornada finalizada desde el historial.
2. Envía el formulario corto de valoración (1–5, claridad, equilibrio, organización, intención de volver y comentario).
3. Consulta la galería pública y el AAR publicado, con asistentes, resumen, resultado y enlace a la próxima partida.
4. Como organizador abre **Feedback** para revisar asistencia, respuestas, valoración media, retorno y comentarios agregados.

## Funcionalidad incluida

- Portada y catálogo de partidas obtenidos de la API.
- Registro público en `/register`, sesión automática, recuperación de contraseña preparada y edición básica de perfil.
- Partidas estándar de 10 € y guionizadas de 15 €, con modos configurables.
- Terradillos 2.0 modelado como `GameField` extensible con localidad, provincia, código postal, coordenadas y enlace oficial de Google Maps.
- Identidad oficial de Iberian Ops Project mediante un componente reutilizable y variantes WebP optimizadas sin reinterpretar el logotipo.
- Camopedia real: 17 patrones del Bando Boscoso y 19 del Bando Árido, con búsqueda y filtros.
- Normativa configurable con límites de 0,84 J / 0 m, 1,14 J / 5 m, 1,49 J / 15 m, 1,88 J / 20 m y 2,81 J / 30 m.
- Cupos por bando para Apoyo, DMR y Sniper; compatibilidad orientativa de réplicas y crono oficial por jornada.
- Inscripción guiada en siete pasos, lista de espera FIFO y resumen de pago en efectivo.
- Perfil privado con pertenencia, notificaciones, historial, feedback, alquileres, galería y CRUD completo de réplicas.
- Dos packs completos de alquiler y dos configuraciones pendientes, sin datos documentales sensibles.
- Cancelación dentro y fuera de plazo, no presentado e incidencias de asistencia.
- Dashboard del día y control de campo con búsqueda, filtros por bando/crono/alquiler, acciones rápidas, deshacer y auditoría.
- Partidas guionizadas con fases, documentos, briefing confirmado, escuadras y objetivos operables.
- Feedback, métricas de comunidad, galerías externas y AAR público sin rankings ni gamificación.
- Administración de partidas y vista agregada de jugadores sin exponer datos personales innecesarios.

## Datos seed

El seed es idempotente e incluye:

- Terradillos 2.0 en **37882 Terradillos, Salamanca** (`40.8378518, -5.541386`), Bando Boscoso y Bando Árido;
- 36 patrones activos de Camopedia (17 boscosos y 19 áridos), 9 modos y 5 reglas de rol;
- 4 plataformas de alquiler: packs #1 M4 y #2 AK completos; #3 y #4 pendientes;
- 55 cuentas ficticias en total, incluidas las tres cuentas demo;
- una partida operativa para el día actual;
- **Partida Terradillos — 30 agosto 2026**, con 47 de 60 plazas y Mata Mata, Baja Confirmada y Demolición;
- **Partida Terradillos — 13 septiembre 2026**;
- la guionizada **Operation Broken Signal**, con 27 inscritos, 6 escuadras, objetivos y 23 briefings leídos;
- una jornada finalizada con 30 inscritos, 27 presentes, 22 respuestas, AAR y galería;
- una partida completa de 30 plazas con lista de espera activa y 39 controles de crono en la jornada del día.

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

La API de negocio está versionada bajo `/api/v1`. Swagger documenta autenticación, partidas, Camopedia, normativa, réplicas, inscripciones, lista de espera, alquileres, crono, briefing, escuadras, objetivos, feedback, galerías, AAR y endpoints administrativos.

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

Playwright cubre navegación pública, alta, inscripción de siete pasos, cancelación, login y modo campo; también comprueba ausencia de scroll horizontal en 375, 390, 430, 768, 1024 y 1440 px. Vitest valida la portada y pytest recorre autenticación, inscripción, alquiler, check-in, pago, réplicas, administración, Camopedia, normativa, briefing, feedback, lista de espera, notificaciones, métricas y AAR.

## Identidad visual

El original aportado se conserva sin cambios en `apps/web/app/assets/branding/iberian-ops-logo-original.jpg`. Las variantes `iberian-ops-logo.webp`, `iberian-ops-logo-small.webp` y `iberian-ops-logo-wordmark.webp` son conversiones/recortes deterministas para rendimiento y composición; no se ha inventado isotipo, favicon ni reinterpretación de la marca.

## Decisiones de seguridad de la demo

- No existe pasarela de pago: no hay Stripe, PayPal, tarjetas ni transferencias.
- El pago solo puede pasar de pendiente a `PAID_CASH` por un organizador.
- No se almacena DNI ni documentación identificativa.
- CORS se limita a los orígenes locales configurados.
- Las acciones administrativas importantes se registran con actor y hora.
- Cambia `APP_SECRET` y `POSTGRES_PASSWORD` antes de usar el proyecto fuera de una demo local.
