# Contrato Operativo de Pipeline — `<nombre_pipeline>`

## 1. Metadatos y SLA
- **Origen(es):** `<sistema / tabla / tópico>` · **Destino(s):** `<catálogo.esquema.tabla>`
- **Modo y frecuencia:** Batch (`<cron / ventana>`) | Streaming (`<trigger / latencia objetivo>`)
- **SLA de frescura máxima aceptable:** `<X minutos/horas>`

## 2. Esquema, Claves y Particionado
- **Clave natural / de deduplicación:** `<columna(s)>`
- **Columna de orden ante duplicados (*tie-breaker*):** `<updated_at / sequence_num DESC>`
- **Marca temporal de negocio vs ingestión:** `event_time = <col>` · `ingested_at = <col>` (tolerancia de retraso: `<ventana lookback>`)
- **Particionado / Clustering:** Partición: `<col baja cardinalidad>` · Clustering: `<cols filtro frecuente>`

## 3. Garantías de Idempotencia y Manejo de Fallos
- **Estrategia de escritura:** `MERGE` por clave | `INSERT OVERWRITE` por partición dinámica
- **Evolución de esquema permitida:** Columnas nuevas anulables (`ADD COLUMN`) | Bloqueo ante cambio de tipo
- **Destino de registros corruptos (DLQ):** `<tabla_dlq>` (conserva `raw_payload`, `error_reason`, `batch_id`)

## 4. Protocolo de Backfill y Calidad
- **Comando / parámetros de backfill:** `--start-ts <ISO> --end-ts <ISO> --chunk-size <días>`
- **Checks bloqueantes de calidad (DQ):**
  1. Unicidad de clave primaria = 100 %
  2. Balance de filas: `leídas == escritas + filtradas_regla + enviadas_dlq`
  3. Tasa en DLQ `< umbral %`

