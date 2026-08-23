# ADR-0005: PostgreSQL

## Estado

Accepted

## Contexto

El producto necesitara datos relacionales, restricciones consistentes y migraciones
transaccionales.

## Decision

PostgreSQL sera el sistema de persistencia principal y se accedera mediante
SQLAlchemy. En desarrollo se ejecutara en Docker con un volumen persistente.

## Consecuencias

El modelo puede aprovechar integridad relacional y transacciones. Las migraciones
se trataran como codigo y la base de datos no se expondra publicamente por defecto.
