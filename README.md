# DEPORTEData

Base inicial para desarrollar el proyecto `DEPORTEData`: una plataforma de analitica y consulta inteligente sobre datos abiertos del deporte.

## Objetivo

Este repositorio deja preparada una estructura reproducible para cubrir las capas que pide el enunciado:

- ingesta de datos oficiales descargables
- curacion y modelado analitico
- analitica exploratoria y/o predictiva
- dashboards y publicacion
- capa RAG para consulta en lenguaje natural

## Estructura

```text
DEPORTEData/
├─ .github/workflows/      # CI basica
├─ configs/                # configuracion del proyecto y del reto elegido
├─ data/
│  ├─ external/            # ficheros auxiliares externos
│  ├─ processed/           # datos curados y parquet
│  └─ raw/                 # datos brutos descargados
├─ docs/                   # arquitectura, fuentes y decisiones
├─ notebooks/              # exploracion y pruebas rapidas
├─ reports/                # informes o entregables exportados
├─ src/deportedata/
│  ├─ pipelines/           # ingesta, curacion y features
│  └─ rag/                 # preparacion del corpus RAG
├─ tests/                  # tests basicos
└─ dashboard/              # espacio para el dashboard o micrositio
```

## Arranque rapido

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -e .[dev]
deportedata validate-config
```

## Flujo recomendado

1. Elegir el reto en `configs/project.yaml`.
2. Documentar fuentes en `docs/sources.md`.
3. Colocar datasets descargados en `data/raw/`.
4. Implementar las transformaciones en `src/deportedata/pipelines/`.
5. Generar datasets curados en `data/processed/`.
6. Construir dashboard y narrativa en `dashboard/`.
7. Preparar corpus y endpoints RAG desde `src/deportedata/rag/`.

## Retos del enunciado

- Reto A: gasto en deporte por hogar y su relacion con la practica federada por CCAA.
- Reto B: brecha territorial entre instalaciones deportivas y nivel de practica por tramo de edad.
- Reto C: prevision anual de empleo vinculado al deporte por sector.

## Siguientes pasos utiles

- fijar el reto que vais a desarrollar
- listar fuentes oficiales concretas
- decidir si el dashboard sera en Metabase, Grafana o micrositio web
- decidir si la capa RAG sera un prototipo local o una API desplegable

