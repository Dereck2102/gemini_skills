# Suite `datos-e-ia` — Ciencia de Datos, Big Data e Ingeniería IA/ML

Cubre el ciclo completo de datos e inteligencia artificial separando con precisión la validación estadística exploratoria, la ingeniería de plataformas/pipelines y la operación segura de modelos y agentes en producción.

## Componentes incluidos
- **Subagente (`agents/`)**:
  - `auditor-datos-ml`: verificador independiente de *data leakage*, diseños experimentales, idempotencia de backfills y suites de evaluación RAG/LLM.
- **Skills (`skills/`)**:
  - `ciencia-de-datos`: EDA, inferencia vs predicción, diseño A/B y modelado *split-before-fit*.
  - `ingenieria-big-data`: contratos de pipelines batch/streaming, particionado, deduplicación, *dead-letter queues* y backfills reproducibles.
  - `ingenieria-ia-ml`: integración de LLMs, RAG multi-tenant, agentes con herramientas acotadas, monitoreo de deriva y *fallback*.

