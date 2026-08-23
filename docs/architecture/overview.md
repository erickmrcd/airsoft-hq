# Vista general de arquitectura

Airsoft HQ se despliega como varias aplicaciones de un monorepo, pero mantiene un
unico sistema logico. Caddy ofrece el punto de entrada y evita separar los origenes
del navegador y la API.

```mermaid
flowchart LR
    Browser[Navegador] --> Caddy[Reverse proxy Caddy]
    Caddy --> Nuxt[Nuxt]
    Caddy --> FastAPI[FastAPI]
    FastAPI --> PostgreSQL[(PostgreSQL)]
```

## Limites actuales

- `apps/web` contiene la aplicacion publica y, en el futuro, las interfaces privadas.
- `apps/api` contiene el monolito modular y la infraestructura compartida minima.
- `packages/contracts` queda reservado para contratos explicitamente compartidos.
- PostgreSQL no se publica al host en la topologia de Compose.

## Direccion del backend

La direccion acordada combina `package-by-feature`, monolito modular y arquitectura
hexagonal pragmatica. Cada vertical futura agrupara su modelo, casos de uso, puertos
y adaptadores cuando esa separacion aporte valor; no se impondran capas vacias.

Todavia no se ha creado ningun bounded context del dominio. Los nombres y limites
de esos contextos se decidiran al implementar cada vertical, no durante el bootstrap.
