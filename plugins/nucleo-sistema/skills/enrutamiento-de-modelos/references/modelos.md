# Catálogo Operativo de Modelos y Cuotas en Antigravity

Fuentes oficiales de referencia: `https://antigravity.google/docs/models/` y `https://antigravity.google/docs/plans/` (verifica cambios recientes si han transcurrido varias semanas desde la última consulta).

## 1. Familias y perfiles de trabajo
| Modelo | Nivel de razonamiento típico | Fortaleza principal | Uso de cuota |
|---|---|---|---|
| **Gemini Flash** | Low – Medium | Velocidad máxima, triaje documental, búsquedas dirigidas y tareas mecánicas | Muy bajo; disponible en todos los planes |
| **Gemini 4 Hydrogen** | Medium | Programación ágil cotidiana, ejecución rápida de planes definidos y flujos iterativos | Moderado; ideal como caballo de batalla diario |
| **Gemini 4 Carbon / Neon** | High | Arquitectura de sistemas, refactorización multi-módulo, razonamiento profundo y síntesis compleja | Cuota Pro/Ultra; reservar para decisiones estructurales |
| **Gemini 4 Argon** | High | Razonamiento de frontera de máxima complejidad | Cuota semanal independiente y escasa; usar solo en cuellos de botella críticos |
| **Claude Sonnet 5.5 (thinking)** | Medium – High | Implementación limpia, depuración precisa y revisión equilibrada de código | Contador Claude separado en Google AI Pro / Ultra |
| **Claude Opus 5.5 (thinking)** | High | Auditoría de seguridad profunda, diseño de contratos complejos y crítica editorial/arquitectónica | Contador Claude alto; reservar para diseño y auditoría |

## 2. Valores permitidos en configuración de subagentes
Tanto en `invoke_subagent` / `run_workflow` como en el frontmatter YAML de `agents/*.md`, el campo `model` **no** acepta nombres comerciales completos; acepta únicamente estos cuatro identificadores:
- `inherit`: hereda el modelo activo de la conversación padre.
- `flash_lite`: tier ultraligero para abanicos masivos (`parallel`) de clasificación o extracción simple.
- `flash`: tier rápido para subagentes de exploración, linting editorial (`editor-antislop`) o validación de catálogos (`auditor-catalogo`).
- `pro`: tier de razonamiento profundo para auditoría y revisión (`auditor-seguridad`, `revisor-independiente`, `arquitecto-sistemas`, `verificador-evidencia`).

