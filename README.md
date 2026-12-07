# `gemini_skills` — Arquitectura Modular de Plugins, Subagentes y Skills para Gemini

Sistema profesional de **6 Suites de Plugins**, **8 Subagentes especializados con contexto aislado**, **26 Skills de divulgación progresiva (3 niveles)**, **plantillas operativas (`assets/`)**, **referencias profundas (`references/`)**, **scripts deterministas (`scripts/`)** y **compilador automático de Gems especializados para Gemini Web**.

Diseñado siguiendo el estándar abierto [`agentskills.io`](https://agentskills.io), las arquitecturas modulares de referencia de Claude (`anthropics/skills`, `claude-plugins-official`, `knowledge-work-plugins`, `obra/superpowers`) y el sistema nativo de personalizaciones de **Google Antigravity / Gemini CLI**.

---

## Por qué esta arquitectura reemplaza a los `.md` sueltos y al `SKILL.md` monolítico

| Problema del enfoque anterior (`.md` sueltos / 56 KB pegados) | Solución implementada en este repositorio |
|---|---|
| Un único prompt gigante mezcla código, ficción, citas APA y seguridad, diluyendo la atención del modelo. | **Divulgación progresiva de 3 niveles**: el sistema solo inyecta `name` + `description` (`<= 290` caracteres) en cada turno y carga el flujo, las referencias y las plantillas únicamente cuando la tarea lo exige. |
| Ensayos defensivos («qué no hacer») sin pasos, compuertas ni estructuras de entrega. | Cada skill define **principios operativos con *escape hatches***, **fases numeradas con compuertas de decisión**, **contratos estrictos de salida (Modos A/B o plantillas `assets/`)**, **fronteras de enrutamiento** y **ejemplos reales calibrados**. |
| El agente principal revisa su propio trabajo con el mismo contexto contaminado. | **8 Subagentes de solo lectura en sandbox (`agents/*.md`)** con permisos acotados que auditan código, arquitectura, seguridad, fugas de datos, citas, estrategia y prosa en ventanas de contexto limpias. |
| Tareas exactas (contraste WCAG, DOIs/citas huérfanas, detección de muletillas, auditoría de enlaces) dejadas a cálculo probabilístico del LLM. | **Scripts deterministas en Python estándar** (`audit_catalog.py`, `validate_design_tokens.py`, `check_citations.py`, `lint_prose.py`, `build_web_gems.py`, `install_local.py`). |
| Incompatibilidad entre el entorno local (Antigravity/CLI) y Gemini Web. | **Fuente única de verdad** en `plugins/` + compilador `scripts/build_web_gems.py` que genera **Información guardada global** + **6 Gems especializados** en `dist/gemini-web/`. |

---

## Mapa del Catálogo (6 Suites · 8 Subagentes · 26 Skills)

### 1. `nucleo-sistema` — Núcleo Operativo y Gobernanza
- **Subagente:** `auditor-catalogo` (`model: flash`)
- **Skills:**
  - `invariables` (+ `references/protocolo-epistemico-y-composicion.md`)
  - `enrutamiento-de-modelos` (+ `references/modelos.md`)
  - `eficiencia-de-contexto` (+ `references/patrones-ahorro-tokens.md`)
  - `memoria-y-continuidad` (+ `assets/HANDOFF.template.md`)
  - `gobernanza-de-skills` (+ `references/evaluacion-y-diseno-claude.md`, `scripts/audit_catalog.py`)

### 2. `ingenieria-software` — Ingeniería Fullstack, Arquitectura y Sistemas UI
- **Subagentes:** `revisor-independiente` (`model: pro`), `arquitecto-sistemas` (`model: pro`)
- **Skills:**
  - `ingenieria-fullstack-y-refactor` (+ `references/patrones-calidad-y-pruebas.md`, `assets/VERIFICACION-CAMBIO.template.md`)
  - `especificacion-y-arquitectura` (+ `references/matriz-tradeoffs-y-migracion.md`, `assets/ADR.template.md`)
  - `website-to-design-md` (+ `assets/DESIGN.template.md`, `scripts/validate_design_tokens.py`)

### 3. `datos-e-ia` — Ciencia de Datos, Big Data e Ingeniería IA/ML
- **Subagente:** `auditor-datos-ml` (`model: pro`)
- **Skills:**
  - `ciencia-de-datos` (+ `references/checklist-antifugas-y-experimentos.md`)
  - `ingenieria-big-data` (+ `assets/CONTRATO-PIPELINE.template.md`)
  - `ingenieria-ia-ml` (+ `references/evaluacion-y-seguridad-rag-agentes.md`)

### 4. `ciberseguridad-y-sre` — Seguridad Defensiva, SRE, Cumplimiento y Strix
- **Subagente:** `auditor-seguridad` (`model: pro`)
- **Skills:**
  - `auditoria-ciberseguridad-sre` (+ `references/matriz-controles-owasp-sre.md`, `assets/INFORME-AUDITORIA-SRE.template.md`)
  - `cumplimiento-iso-itil-cobit-nist` (+ `assets/MATRIZ-CUMPLIMIENTO.template.md`)
  - `penetration-testing-with-strix` (+ `references/ejecucion-y-evidencia.md`)
  - `api-security-testing`
  - `find-security-vulnerabilities-in-code`
  - `fix-security-vulnerabilities-with-strix`

### 5. `investigacion-y-estrategia` — Investigación Verificada, Rigor Académico, Estrategia y Legal
- **Subagentes:** `verificador-evidencia` (`model: pro`), `panel-estrategico` (`model: pro`)
- **Skills:**
  - `investigacion-profunda-verificada` (+ `references/protocolo-triangulacion-y-cifras.md`)
  - `auditor-academico` (+ `references/normas-citacion-y-diseno.md`, `assets/MATRIZ-AUDITORIA-CITAS.template.md`, `scripts/check_citations.py`)
  - `planificacion-y-ejecucion` (+ `assets/PLAN-EJECUCION.template.md`)
  - `get-more-perspectives` (+ `references/catalogo-lentes-especialistas.md`)
  - `borradores-documentos-legales` (+ `assets/REVISION-CLAUSULAS.template.md`)

### 6. `editorial-y-voz` — Redacción Ejecutiva, Voz Personal, Narrativa y Control Antislop
- **Subagente:** `editor-antislop` (`model: flash`)
- **Skills:**
  - `redaccion-ejecutiva-antislop` (+ `assets/BRIEF-EJECUTIVO.template.md`)
  - `match-my-writing-style` (+ `assets/FICHA-DE-VOZ.template.md`)
  - `antipatron-storyscope` (+ `references/huellas-por-modelo.md`, `references/matriz-core-y-estilo.md`)
  - `mitigacion-vicios-gemini` (+ `references/lexico-y-estructuras-antislop.md`, `scripts/lint_prose.py`)

---

## Uso, Auditoría e Instalación

### 1. Auditar integridad del catálogo (0 dependencias externas)
```bash
python scripts/audit_catalog.py --root plugins --strict-warnings
```

### 2. Compilar paquetes de Gems especializados para Gemini Web
```bash
python scripts/build_web_gems.py
```
Consulta las instrucciones generadas en [`dist/gemini-web/GUIA_INSTALACION_GEMINI_WEB.md`](./dist/gemini-web/GUIA_INSTALACION_GEMINI_WEB.md).

### 3. Sincronizar con tu entorno local (`~/.gemini/config`) con respaldo automático
```bash
# Previsualizar plan sin tocar el disco
python scripts/install_local.py --dry-run

# Crear respaldo en ~/.gemini/config_backups/backup_<timestamp> e instalar las 6 suites
python scripts/install_local.py --apply
```
*(Al abrir este repositorio directamente como workspace en Antigravity, `.agents/plugins.json` registra `./plugins` automáticamente sin necesidad de copiar archivos).*

