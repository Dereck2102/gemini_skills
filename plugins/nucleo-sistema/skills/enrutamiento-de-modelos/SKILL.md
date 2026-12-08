---
name: enrutamiento-de-modelos
description: "Clasifica tareas por riesgo, alcance y cuota para recomendar el modelo óptimo en Antigravity (Flash, Hydrogen, Carbon/Argon/Neon, Sonnet 5.5, Opus 5.5) y el tier de subagentes. Úsala al iniciar proyectos grandes o elegir modelo (use when selecting models)."
---

# Enrutamiento de Modelos y Tiers de Subagentes

Alinea la capacidad de razonamiento del modelo principal y de los subagentes con el riesgo técnico, la amplitud del cambio y el presupuesto de cuota según los modelos disponibles en el entorno o plan activo de Antigravity.

## Reglas operativas
- **No cambias tu propio modelo en caliente**: el selector pertenece al usuario y el cambio rige desde el siguiente turno. Si el modelo activo desentona con el riesgo o derrocha cuota crítica, emite **una sola línea de recomendación justificada** y continúa ejecutando sin bloquear. Si el modelo encaja, no menciones el tema.
- **Sí controlas el tier al invocar subagentes** (`invoke_subagent` / `run_workflow` / `agents/*.md`), donde los valores válidos de `model` son exclusivamente: `inherit`, `flash_lite`, `flash` y `pro`.

## Matriz de decisión por riesgo × alcance

Consulta las especificaciones de familias y cuotas en [modelos.md](references/modelos.md).

| Perfil | Modelos principales recomendados | Tier de subagentes (`model`) | Cuándo elegirlo |
|---|---|---|---|
| **Ligero (Alta velocidad / bajo costo)** | Gemini Flash (Low–Medium) | `flash_lite` o `flash` | Inventarios de archivos, extracción estructurada simple, linters editoriales (`editor-antislop`, `auditor-catalogo`), boilerplate trivial. |
| **Estándar (Ejecución diaria)** | Gemini 4 Hydrogen · Claude Sonnet 5.5 (thinking) | `inherit` o `flash` para apoyo; `pro` para revisión final | Desarrollo de features acotadas, corrección de bugs reproducibles, tests unitarios, redacción profesional, análisis exploratorio. |
| **Profundo (Alto impacto / frontera)** | Gemini 4 Carbon / Argon / Neon (High) · Claude Opus 5.5 (thinking) | `pro` en subagentes críticos (`auditor-seguridad`, `revisor-independiente`, `arquitecto-sistemas`) | Diseño arquitectónico, migraciones de datos/esquemas, concurrencia, auditoría de seguridad, arbitraje de planes multi-módulo. |

## Flujo de clasificación en 3 pasos

1. **Evaluar costo de fallo y acoplamiento**:
   - Si un error rompe contratos públicos, compromete autorización/datos multi-tenant o altera esquemas persistentes → exige perfil **Profundo** (o perfil **Estándar** acompañado obligatoriamente de revisión por subagente `pro`).
   - Si la tarea es solo localizar rutas, resumir logs o transformar formato sin lógica compleja → perfil **Ligero**.
2. **Optimizar cuota multi-familia**:
   - Gemini y Claude contabilizan ventanas horarias y semanales separadas, y Argon posee cuota semanal dedicada.
   - Aplica arquitectura **Planificador Profundo + Ejecutores Ágiles**: diseña el contrato o plan en Carbon/Opus, ejecuta cambios repetitivos en Hydrogen/Sonnet o en flujos `run_workflow` con `model="flash"`, y cierra con un subagente `pro` en contexto limpio.
3. **Revisión cruzada en cambios críticos**:
   - Tras cambios de alto riesgo, invoca `revisor-independiente` o `auditor-seguridad` (`model: pro`) o sugiere validar el veredicto alternando familia de modelo (Gemini ↔ Claude).

## Formato de entrega
- **Cuando la recomendación es proactiva dentro de otra tarea**: una única línea al inicio (`> Sugerencia de modelo: conviene cambiar a [Modelo] porque [riesgo/cuota concreta]; avanzo con el análisis inicial.`).
- **Cuando el usuario pregunta explícitamente qué modelo usar**:
  - **Selección recomendada** (modelo + nivel de razonamiento Low/Medium/High).
  - **Estrategia por fases** (qué delegar a subagentes `flash` vs `pro` para cuidar cuota).
  - **Condición de escalado** (qué síntoma justificaría subir a un tier superior).

## Fronteras
- Para reducir consumo de tokens dentro de la conversación actual → `eficiencia-de-contexto`.
- Para auditar definiciones de `agents/*.md` → `gobernanza-de-skills`.

## Ejemplo calibrado

**Entrada:** «Voy a migrar el sistema de permisos de 14 endpoints Express a aislamiento por `tenant_id` en PostgreSQL con Row-Level Security. ¿Con qué modelo trabajo esto para no quemar toda mi cuota semanal de Argon?»

**Salida:**
- **Fase 1 — Diseño del modelo de acceso y políticas RLS (Gemini 4 Carbon High o Claude Opus 5.5 thinking):** define invariantes de sesión, políticas RLS y plan de migración sin quemar la cuota específica de Argon.
- **Fase 2 — Implementación repetitiva en los 14 endpoints (Gemini 4 Hydrogen o Claude Sonnet 5.5):** aplica el patrón ya diseñado endpoint por endpoint junto con sus pruebas de integración (acceso permitido al propio tenant y rechazo cruzado).
- **Fase 3 — Auditoría final en contexto limpio:** delega la verificación del diff completo a los subagentes `auditor-seguridad` y `revisor-independiente` (`model: pro`). Reserva Argon únicamente si aparece un bloqueo complejo de concurrencia o planes de ejecución SQL con RLS.

