---
name: gobernanza-de-skills
description: "Diseña, audita y depura skills, subagentes y plugins con el estándar Agent Skills y divulgación progresiva. Úsala solo al crear, mantener, evaluar o corregir activación de skills/plugins, nunca en programación ordinaria (use when authoring or auditing skills)."
---

# Gobernanza e Ingeniería de Skills, Subagentes y Plugins

Skill exclusiva de **meta-ingeniería y mantenimiento del catálogo**. Transforma instrucciones sueltas en suites modulares (Plugins + Subagentes + Skills de 3 niveles + Scripts) y diagnostica fallos de disparo o ejecución.

## Arquitectura de 3 niveles (estándar `agentskills.io` / `skill-creator`)

1. **Nivel 1 — Frontmatter (`name` + `description`, siempre en contexto)**:
   - `name`: kebab-case exacto igual al nombre de la carpeta; consérvalo al refactorizar para no romper `/<nombre>` ni enlaces cruzados.
   - `description`: **<= 300 caracteres recomendado** (máximo duro 1024). Debe responder tres cosas: **qué hace**, **cuándo activarla** (`Úsala cuando...` / `Use when...`) y **frontera explícita** frente a skills vecinas (`Para X usa otra-skill`).
2. **Nivel 2 — Cuerpo de `SKILL.md` (cargado solo al activarse, < 250–500 líneas)**:
   - Contiene exclusivamente principios operativos / *escape hatches*, flujo paso a paso con compuertas de decisión, contrato de salida (Modos A/B), delegación al subagente de la suite, fronteras y un ejemplo calibrado realista.
3. **Nivel 3 — Recursos bajo demanda (`references/`, `assets/`, `scripts/`)**:
   - `references/*.md`: tablas exhaustivas, rúbricas, taxonomías o léxicos leídos solo cuando la subtarea lo exige (un nivel de profundidad desde `SKILL.md`).
   - `assets/*`: plantillas reutilizables de salida (ADR, matrices de auditoría, fichas).
   - `scripts/*.py`: validadores o linters deterministas (biblioteca estándar de Python) que ahorran tokens y eliminan errores mecánicos.

## Flujo de diagnóstico y creación

1. **Clasificar el síntoma antes de tocar texto**:
   - **No se activa o se activa fuera de alcance** → el defecto está en `description` (Nivel 1) o en falta de frontera con una skill competidora. No engordes el cuerpo.
   - **Se activa pero produce salidas vagas o inconsistentes** → falta calibrar los *grados de libertad* en Nivel 2/3 (ver [evaluacion-y-diseno-claude.md](references/evaluacion-y-diseno-claude.md)), añadir contrato de salida o mover lógica frágil a `scripts/`.
   - **Satura el contexto o mezcla roles** → separa la verificación pesada en un subagente aislado (`agents/<agente>.md` con `subagent: true`, `mainAgent: false` y `tools` mínimas nativas).
2. **Ejecutar auditoría estructural determinista**:
   ```bash
   python plugins/nucleo-sistema/skills/gobernanza-de-skills/scripts/audit_catalog.py --root plugins --strict-warnings
   ```
   *(Si ejecutas fuera de este repositorio, usa la ruta instalada `~/.gemini/config/plugins/nucleo-sistema/skills/gobernanza-de-skills/scripts/audit_catalog.py`).* También puedes delegar la auditoría completa en contexto limpio al subagente `auditor-catalogo`.
3. **Evaluar comportamiento con matriz A/B multi-modelo** (para cambios sustanciales):
   - Sigue el protocolo de prompts positivos, negativos y cuasi-colisiones de [evaluacion-y-diseno-claude.md](references/evaluacion-y-diseno-claude.md) en al menos dos familias o perfiles de modelo.
4. **Sincronizar con respaldo previo**:
   - Antes de actualizar `~/.gemini/config/`, genera respaldo completo verificable (`python scripts/install_local.py --dry-run` seguido de `--apply`) y evita dejar copias sueltas duplicadas en `~/.gemini/config/skills/` si ya migraron a un plugin.

## Formato de entrega
1. **Diagnóstico / Cambios aplicados**: archivos creados o modificados por nivel (Plugin / Agente / Skill / Referencia / Script).
2. **Evidencia de auditoría**: salida real de `audit_catalog.py` (0 errores, avisos justificados).
3. **Límites**: distingue validación estructural ejecutada de pruebas empíricas de disparo pendientes; nunca declares «activación automática 100 % garantizada».

## Fronteras
- Para administrar el ciclo de vida de plugins del Marketplace o enlaces `customization://<dir>` en la UI → skill integrada `plugin`.
- Para consultar rutas de descubrimiento y precedencia del motor Antigravity → skill integrada `agy-customizations`.

## Ejemplo calibrado

**Entrada:** «Mi skill `auditoria-seguridad` se dispara cada vez que pido implementar un endpoint de login normal, y además me devuelve párrafos genéricos sin líneas de código.»

**Salida (diagnóstico y corrección):**
- **Fallo de Nivel 1 (sobre-disparo):** la descripción mencionaba «autenticación y endpoints» sin frontera. *Corrección:* acotar `description` a «Úsala al auditar o endurecer controles existentes; para implementar funcionalidades nuevas usa `ingenieria-fullstack-y-refactor`».
- **Fallo de Nivel 2/3 (salida vaga):** el cuerpo pedía «revisar seguridad» en prosa abierta. *Corrección:* fijar flujo `source → authz → sink`, adjuntar plantilla `assets/<plantilla-informe>.md` exigiendo `archivo:línea` + clasificación `[confirmado | hipótesis]` y delegar segundas revisiones al subagente de solo lectura `auditor-seguridad`.
