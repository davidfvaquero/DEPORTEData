# Arquitectura base

## Capas

1. Fuentes: datasets oficiales descargables y trazables.
2. Ingesta: carga y normalizacion inicial.
3. Curacion: limpieza, validaciones y homogeneizacion.
4. Modelo analitico: tablas de hechos y dimensiones.
5. Analitica: EDA, modelado o forecasting segun el reto.
6. Publicacion: dashboard, narrativa y entregables.
7. RAG: corpus documental y consulta en lenguaje natural.

## Modelo analitico propuesto

- `fact_indicators`
- `dim_time`
- `dim_geography`
- `dim_sport`
- `dim_measure`
- `dim_source`

## Convenciones

- Los datos crudos no se modifican manualmente.
- Los datos procesados se regeneran desde codigo.
- Cada fuente debe quedar documentada en `docs/sources.md`.
- Cada notebook que aporte valor debe consolidarse en codigo reutilizable dentro de `src/`.

