# ADR-0003: Frontend con Nuxt

## Estado

Accepted

## Contexto

La presencia publica requiere renderizado web moderno y una base que pueda alojar
posteriormente interfaces interactivas.

## Decision

La aplicacion web usara Nuxt 4, Vue 3 y TypeScript. Pinia gestionara el estado que
realmente deba compartirse y Nuxt UI proporcionara la base visual.

## Consecuencias

Se obtiene renderizado universal y convenciones integradas. El proyecto adopta el
ciclo de versiones de Node y Nuxt y evitara estado global innecesario.
