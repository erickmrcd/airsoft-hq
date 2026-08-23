# ADR-0002: Monorepo

## Estado

Accepted

## Contexto

Frontend, backend, contratos, infraestructura y documentacion evolucionaran como
partes del mismo producto.

## Decision

Todas las aplicaciones y recursos se mantendran en un unico repositorio, separados
en `apps`, `packages`, `infra` y `docs`.

## Consecuencias

Los cambios coordinados y la CI son mas sencillos. Las herramientas deben respetar
los limites de cada aplicacion y evitar dependencias accidentales.
