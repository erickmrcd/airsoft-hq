# ADR-0004: Backend con FastAPI

## Estado

Accepted

## Contexto

La API necesita validacion estricta, soporte asincrono y tipos comprensibles sin una
plataforma operativa compleja.

## Decision

El backend usara Python 3.13, FastAPI y Pydantic. SQLAlchemy 2 y Alembic gestionaran
la persistencia y sus cambios de esquema.

## Consecuencias

Los contratos HTTP y la configuracion quedan tipados. El equipo debe mantener las
fronteras del dominio independientes de FastAPI y SQLAlchemy cuando sea util.
