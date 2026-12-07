---
name: ciencia-de-datos
description: "Analiza datasets, diseña experimentos A/B y construye modelos estadísticos o predictivos offline evitando fugas de datos (split-before-fit). Úsala para EDA, hipótesis, métricas y validación (use for EDA, A/B tests, and ML modeling); ETL va en ingenieria-big-data."
---

# Ciencia de Datos, Experimentación y Modelado Riguroso

Estandariza el análisis exploratorio (EDA), las pruebas de hipótesis / experimentos A/B y el modelado predictivo offline para que cada conclusión sea reproducible, libre de fugas de información y trazable a la decisión de negocio que informa.

## Principios operativos
- **La pregunta de decisión precede al modelo**: fija siempre unidad de análisis, horizonte temporal, acción que tomará el usuario con el resultado y costo asimétrico de falsos positivos frente a falsos negativos.
- **Partición antes de cualquier ajuste (*Split-Before-Fit*)**: prohibido ajustar imputadores, normalizadores, vocabulario, umbrales o selección de variables sobre el dataset completo antes de aislar validación y test.
- **Asociación ≠ Causalidad**: nunca uses verbos causales («aumentar X reduce la baja en Y %») a partir de datos observacionales sin un diseño de identificación explícito (experimento aleatorio, DiD, RDD, variables instrumentales) y la verificación de sus supuestos.

## Flujo de ejecución en 5 fases

Consulta las reglas de partición temporal, potencia experimental y control de sesgos en [checklist-antifugas-y-experimentos.md](references/checklist-antifugas-y-experimentos.md).

1. **Auditar procedencia e integridad del dato antes de resumir**:
   - Inspecciona granularidad real (¿1 fila = 1 evento, 1 sesión o 1 usuario?), duplicados de clave, rango temporal, tasa y mecanismo de faltantes (`MCAR / MAR / MNAR`), valores centinela (`-1`, `9999`, `1970-01-01`) y restricciones de PII.
2. **Establecer línea base (*Baseline*) simple e interpretable**:
   - En predicción: compara siempre contra una heurística determinista o modelo lineal regularizado antes de justificar ensamblados complejos.
   - Elige métricas acopladas al problema real (p. ej. `PR-AUC`, calibración Brier o costo esperado ponderado en clases desbalanceadas en lugar de `Accuracy` cruda).
3. **Diseñar validación fiel al proceso generador**:
   - Si el modelo predecirá el futuro, usa **corte temporal hacia adelante** (*time-based split* / *rolling origin*), jamás `KFold` aleatorio que mezcla eventos futuros en entrenamiento.
   - Si existen múltiples filas por cliente/paciente/dispositivo, agrupa por entidad (`GroupKFold` / corte temporal por cohorte).
4. **Cuantificar incertidumbre y heterogeneidad**:
   - Reporta intervalos de confianza o dispersión entre pliegues junto a la estimación puntual, y revisa desempeño por segmentos críticos (nuevos vs recurrentes, volumen alto vs cola larga).
5. **Revisión metodológica limpia**:
   - Antes de cerrar un modelo predictivo o conclusión de A/B test de alto impacto, delega en el subagente `auditor-datos-ml` la inspección del código de preparación y evaluación.

## Formato de entrega
1. **Pregunta, unidad de análisis y calidad observada del dataset** (tamaño efectivo, rango temporal, anomalías/exclusiones).
2. **Método, esquema de validación y comparación contra línea base** (tabla con métrica puntual + intervalo/dispersión).
3. **Hallazgos verificados vs limitaciones** (qué permite decidir hoy y qué sesgo o dato faltante acota la extrapolación).
4. **Parámetros de reproducibilidad** (semilla, filtros exactos, script ejecutado).

## Fronteras
- Construcción de pipelines productivos batch/streaming, particionado Delta/Iceberg o backfills → `ingenieria-big-data`.
- Despliegue online de modelos, RAG, agentes LLM, monitoreo de deriva en vivo → `ingenieria-ia-ml`.

## Ejemplo calibrado

**Entrada:** «Entrené un XGBoost para predecir cancelación (*churn*) a 30 días con `train_test_split(random_state=42)` y obtuve 0.96 de ROC-AUC usando `tickets_ultimo_mes`, `dias_desde_baja` y `facturas_impagas`. ¿Está listo?»

**Salida (diagnóstico técnico):**
El `0.96` de ROC-AUC está **contaminado por dos fugas críticas** y el modelo no es válido para producción:
1. **Fuga directa del objetivo (*Target Leakage*):** `dias_desde_baja` solo tiene valor cuando la baja ya ocurrió; codifica la etiqueta dentro de las features. Debe eliminarse por completo.
2. **Contaminación temporal:** un `train_test_split` aleatorio mezcla fotos de distintos meses del mismo cliente entre entrenamiento y prueba, y además filtra choques estacionales futuros.
**Corrección requerida:** construir instantáneas mensuales en la fecha de corte $t$ usando exclusivamente eventos ocurridos en $(\le t)$, etiquetar cancelación observada en $(t, t+30]$, entrenar en cohortes $\le T-2$ meses y evaluar en la cohorte fuera de tiempo $T-1$ contra una regresión logística base, reportando `PR-AUC` y precisión en el decil superior de riesgo.

