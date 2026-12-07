---
name: ingenieria-big-data
description: "Diseña e implementa pipelines de datos batch o streaming (ETL/ELT, lakehouse, particionado, idempotencia, backfill, calidad y linaje). Úsala para ingeniería de datos (use for data pipelines and streaming); estadística va en ciencia-de-datos."
---

# Ingeniería de Datos, Pipelines ETL/ELT y Streaming

Diseña y construye flujos de ingestión, transformación y entrega de datos resilientes ante fallos, reejecuciones, eventos tardíos y cambios de esquema, evitando tanto la pérdida silenciosa de registros como el sobreaprovisionamiento distribuido innecesario.

## Principios operativos
- **Escala proporcional al volumen real**: no impongas clústeres Spark distribuidos ni Kafka si el volumen y crecimiento previsto caben holgadamente en un proceso incremental en motor columnar local/serverless o SQL transaccional.
- **La idempotencia es obligatoria, no opcional**: toda tarea batch o consumidor streaming debe producir **exactamente el mismo estado final** si se reejecuta sobre la misma ventana o lote tras un reintento o caída a mitad de camino.
- **No prometas *exactly-once* mágico**: declara siempre qué combinación concreta de transporte (at-least-once) + clave determinista de negocio + escritura transaccional (`MERGE` / reemplazo atómico de partición) garantiza ausencia de duplicados en el destino.

## Flujo de diseño e implementación en 4 fases

1. **Fijar el Contrato del Pipeline antes de transformar**:
   - Documenta o extrae: sistema origen, consumidores aguas abajo, volumen actual/proyectado, SLA de frescura/latencia, clave primaria/de negocio, marca de agua temporal (*event time* vs *processing time*) y política de retención/PII.
   - Usa la plantilla [CONTRATO-PIPELINE.template.md](assets/CONTRATO-PIPELINE.template.md) para cambios estructurales o pipelines nuevos.
2. **Diseñar almacenamiento, particionado y evolución de esquema**:
   - Elige claves de partición de **baja/media cardinalidad** alineadas con los predicados de filtro reales (p. ej. `fecha_evento`), evitando *small-files problem* por particionar en IDs de alta cardinalidad (usa *clustering / Z-order / liquid clustering* para columnas de alta cardinalidad).
   - Define política explícita ante cambios de esquema: adición segura de columnas anulables frente a cuarentena y alerta ante rotura de tipos o borrado de campos obligatorios.
3. **Implementar calidad en tránsito, *Dead-Letter Queue* (DLQ) y Backfill**:
   - Separa errores transitorios de infraestructura (reintentos con *exponential backoff*) de registros malformados permanentes (envío a tabla/ruta DLQ con motivo, payload crudo sin secretos y lote de origen).
   - Parametriza toda ejecución por intervalo explícito `[start_ts, end_ts)` —nunca con `CURRENT_DATE` cableado dentro de la lógica— para permitir *backfills* históricos por rangos sin tocar el código.
4. **Verificar corrección, frescura y observabilidad**:
   - Comprueba invariantes cuantitativas tras cada corrida: conteo entrada vs (salida + descartados en DLQ), unicidad de clave de negocio, no nulidad de campos críticos y alerta de retraso de frescura (*freshness SLA*).
   - En pipelines complejos o críticos, solicita auditoría limpia al subagente `auditor-datos-ml`.

## Formato de entrega
1. **Arquitectura y contrato de datos** (esquema, particionado, clave de deduplicación y semántica ante reintentos).
2. **Código / SQL parametrizado por ventana** + manejo de registros inválidos.
3. **Procedimiento de Backfill y verificación de paridad**.

## Fronteras
- Si el entorno objetivo es específicamente Databricks (Lakeflow / SDP / Unity Catalog / Structured Streaming en Databricks), carga además la skill especializada del plugin `databricks-*`.
- Diseño de bases de datos OLTP transaccionales de aplicación → `especificacion-y-arquitectura`.
- Análisis estadístico, inferencia o entrenamiento de modelos → `ciencia-de-datos`.

## Ejemplo calibrado

**Entrada:** «Nuestro job nocturno hace `INSERT INTO ventas_diarias SELECT ... WHERE created_at >= CURRENT_DATE - 1`. Ayer falló a la mitad, lo relanzamos y duplicó la mitad de las ventas; además pierde eventos que llegan con 2 horas de retraso.»

**Salida (corrección estructural):**
1. **Parametrizar ventana desacoplada del reloj del sistema:** recibir `:window_start` y `:window_end` explícitos desde el orquestador.
2. **Absorber eventos tardíos con ventana deslizante (*Lookback*):** leer `event_time >= :window_start - INTERVAL '6 hours' AND event_time < :window_end` usando índice sobre `ingested_at`.
3. **Escritura atómica e idempotente:** reemplazar `INSERT` ciego por `MERGE INTO ventas_diarias t USING (SELECT ... QUALIFY ROW_NUMBER() OVER (PARTITION BY order_id ORDER BY updated_at DESC) = 1) s ON t.order_id = s.order_id` (o sobrescritura atómica de las particiones `event_date` afectadas). Relanzar el job $N$ veces sobre la misma ventana deja exactamente 1 fila vigente por `order_id`.

