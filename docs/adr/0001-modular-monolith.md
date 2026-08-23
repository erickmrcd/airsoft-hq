# ADR-0001: Monolito modular

## Estado

Accepted

## Contexto

El producto empieza sin fronteras de dominio validadas y necesita evolucionar con
un coste operativo bajo.

## Decision

El backend sera un unico despliegue dividido en modulos cohesionados por capacidad.
Las dependencias entre modulos deberan ser explicitas.

## Consecuencias

El despliegue y las transacciones permanecen simples. La disciplina interna sera
necesaria para evitar acoplamiento y permitir extraer componentes solo si aparece
una necesidad demostrada.
