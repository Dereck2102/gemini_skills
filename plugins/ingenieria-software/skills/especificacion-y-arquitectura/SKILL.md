---
name: especificacion-y-arquitectura
description: "Diseña arquitectura de sistemas, contratos entre servicios, propiedad de datos, SLOs, migraciones sin caída y ADRs. Úsala cuando cambien fronteras o integraciones (use for system architecture and ADRs); cambios locales de código van en ingenieria-fullstack-y-refactor."
---

# Especificación de Sistemas y Arquitectura de Software

Estructura decisiones que modifican fronteras entre componentes, contratos de comunicación, propiedad de datos, modelos de consistencia o planes de migración, evitando complejidad accidental y dejando criterios observables para validar o revertir cada decisión.

## Principios operativos y compuertas
- **Monolito modular o solución simple como línea base**: nunca introduzcas microservicios, buses de eventos distribuidos, CQRS o cachés multinivel sin demostrar por qué una arquitectura más simple incumple un requisito o restricción real.
- **Cero datos inventados**: no fabriques cifras de tráfico (RPS), presupuestos, normativas corporativas ni acuerdos SLO. Si un umbral crítico falta, parametriza la decisión (`Si carga sostenida > X → opción B; debajo de X → opción A`) y propón cómo medirlo.
- **Compuerta de decisión puntual**: si el usuario solo evalúa una elección acotada (p. ej. cola vs tabla de jobs en PostgreSQL), entrega directamente un ADR conciso siguiendo [ADR.template.md](assets/ADR.template.md) sin redactar un documento de arquitectura empresarial completo.
- **Autoevaluación honesta**: llama *revisión crítica propia* a tu análisis de riesgos; usa *revisión independiente* únicamente cuando invoques al subagente `arquitecto-sistemas` o `revisor-independiente`.

## Flujo de diseño arquitectónico

Consulta patrones de transición y análisis de costes en [matriz-tradeoffs-y-migracion.md](references/matriz-tradeoffs-y-migracion.md).

1. **Acotar contexto, actores y atributos de calidad**:
   - Separa **requisitos funcionales** de **atributos de calidad medibles** (latencia p95/p99, disponibilidad, RPO/RTO, frescura de datos, aislamiento multi-tenant, mantenibilidad) y **exclusiones explícitas** (qué *no* resolverá este diseño).
   - Si existe un repositorio, delega en `arquitecto-sistemas` la cartografía de módulos, esquemas y puntos de acoplamiento reales antes de proponer fronteras nuevas.
2. **Definir fronteras, propiedad de datos y contratos**:
   - Asigna un **único propietario de escritura (*source of truth*)** por entidad crítica.
   - Especifica los contratos de interfaz (entradas, salidas, garantías de idempotencia, códigos de fallo, timeouts, versión) y los límites de confianza entre actores externos e internos.
3. **Comparar alternativas viables con costes explícitos**:
   - Evalúa al menos 2 alternativas realistas registrando para cada una: qué gana, **qué coste o nuevo modo de fallo introduce** (puntos únicos de fallo, consistencia eventual, latencia extra, carga operativa) y bajo qué condición medible debería reconsiderarse.
4. **Diseñar la transición y reversión (*Expand → Migrate → Contract*)**:
   - Cuando cambie un esquema persistente, evento o API con consumidores activos, detalla: coexistencia de versiones, quién escribe/lee en cada etapa, validación de paridad y paso exacto de rollback sin pérdida de datos.

## Formato de entrega
- **Modo A — Decisión arquitectónica focalizada (ADR)**: usa [ADR.template.md](assets/ADR.template.md).
- **Modo B — Especificación de sistema / migración**:
  1. **Objetivo, actores, supuestos y exclusiones**.
  2. **Componentes, propiedad de datos y contratos** (con diagrama `mermaid` `flowchart` o `sequenceDiagram` solo cuando aclare flujos no triviales).
  3. **Decisiones clave con costes y condición de reconsideración**.
  4. **Plan de migración por etapas, validación de paridad y punto de reversión**.

## Fronteras
- Implementación del código y pruebas de un módulo ya acotado → `ingenieria-fullstack-y-refactor`.
- Diseño detallado de pipelines ETL/ELT, particionado lakehouse o streaming Spark/Kafka → `ingenieria-big-data`.
- Cronograma de proyecto, asignación de hitos y seguimiento operativo → `planificacion-y-ejecucion`.

## Ejemplo calibrado

**Entrada:** «Dos sistemas consumen nuestro archivo diario `ventas.csv`. Finanzas necesita añadir la columna `impuesto_retenido`, pero el conector del ERP logístico falla si recibe cualquier columna extra no esperada. Diseña la transición.»

**Salida (síntesis ADR + migración):**
- **Decisión:** aplicar patrón *Expand-Contract* en el contrato de exportación sin bifurcar la lógica de cálculo:
  1. **Expandir:** si corregir el parser del ERP para ignorar columnas desconocidas por nombre toma <= 1 sprint, actualizar primero el lector estricto (evita doble artefacto). Si el ERP es cerrado/lento de cambiar, publicar en paralelo `ventas_v1.csv` (esquema congelado para ERP) y `ventas_v2.csv` (incluye `impuesto_retenido` para Finanzas) desde la misma consulta base.
  2. **Migrar y validar paridad:** verificar durante 5 cierres diarios consecutivos que `COUNT(*)` y `SUM(total_neto)` coinciden al 100 % entre `v1` y `v2`.
  3. **Contraer (retiro de `v1`):** condicionado a que el ERP procese `v2` en entorno de ensayo y 3 cierres en producción sin rechazos.
- **Coste aceptado:** mantener y monitorear dos salidas durante la ventana de transición. **Rollback:** el ERP nunca abandona `v1` hasta superar la validación paralela, por lo que revertir es instantáneo reasignando su ruta de lectura a `v1`.

