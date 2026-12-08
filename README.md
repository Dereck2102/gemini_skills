# `gemini_skills`

Catálogo modular de **6 suites de plugins**, **8 subagentes especializados con contexto aislado**, **26 skills estructuradas**, **plantillas operativas**, **referencias técnicas** y **validadores deterministas** para potenciar asistentes de IA en ingeniería de software, datos/IA, ciberseguridad/SRE, investigación, estrategia y comunicación profesional.

- **Entornos compatibles:** Google Antigravity (App / IDE / CLI), Gemini CLI, agentes compatibles con el estándar abierto [`agentskills.io`](https://agentskills.io) (como Claude Code) y **Gemini Web** mediante Gems especializados e Información guardada.
- **Requisitos:** `Python 3.9+` usando únicamente biblioteca estándar (sin dependencias externas obligatorias).
- **Licencia:** [MIT](./LICENSE) · **Historial de cambios:** [CHANGELOG.md](./CHANGELOG.md)

---

## Arquitectura del sistema

El catálogo se organiza en cuatro capas complementarias para mantener bajo consumo de contexto y alta precisión ejecutiva:

1. **Suites de plugins por dominio (`plugins/<suite>/`)**: agrupan capacidades afines bajo un manifiesto `plugin.json` para habilitar o deshabilitar bloques completos sin colisiones de nombres.
2. **Subagentes aislados en modo lectura (`agents/*.md`)**: ejecutan segundas revisiones de código, arquitectura, seguridad, fugas estadísticas, citas académicas, análisis estratégico y prosa sin arrastrar el sesgo de la conversación principal.
3. **Divulgación progresiva en 3 niveles (`skills/<skill>/`)**:
   - **Nivel 1 (Metadatos en frontmatter):** `name` y `description` breves con disparadores bilingües (ES/EN) y fronteras explícitas.
   - **Nivel 2 (`SKILL.md`):** principios operativos, compuertas de decisión, flujo paso a paso, contrato de entrega y ejemplo calibrado.
   - **Nivel 3 (`references/` y `assets/`):** matrices técnicas, guías de estilo, catálogos de control y plantillas reutilizables cargadas solo bajo demanda.
4. **Herramientas deterministas (`scripts/`)**: validadores en Python estándar para tareas exactas como cálculo de contraste WCAG 2.2, verificación de citas y sintaxis DOI, detección de muletillas retóricas, auditoría del catálogo, compilación para Gemini Web y empaquetado de releases.

---

## Instalación rápida

### Opción 1: Google Antigravity y Gemini CLI

**Uso automático en este workspace:** abre el repositorio directamente en Antigravity; el archivo [`.agents/plugins.json`](./.agents/plugins.json) registra las 6 suites locales de forma automática.

**Instalación global (`~/.gemini/config`) desde el código fuente o desde `gemini-skills-plugins-v1.0.0.zip`:**

```bash
# Previsualizar qué suites se instalarán sin modificar archivos
python scripts/install_local.py --dry-run

# Instalar las 6 suites y reglas globales (crea respaldo automático en ~/.gemini/config_backups/)
python scripts/install_local.py --apply

# Opcional: instalar omitiendo la creación de respaldo en disco
python scripts/install_local.py --no-backup --apply
```

### Opción 2: Gemini Web (Gems + Información guardada)

Usa los paquetes precompilados en [`dist/gemini-web/`](./dist/gemini-web/) (o descarga `gemini-skills-web-gems-v1.0.0.zip` desde GitHub Releases) y sigue [`GUIA_INSTALACION_GEMINI_WEB.md`](./dist/gemini-web/GUIA_INSTALACION_GEMINI_WEB.md):

1. Copia los 4 bloques de [`INFORMACION_GUARDADA_GLOBAL.md`](./dist/gemini-web/INFORMACION_GUARDADA_GLOBAL.md) en la sección **Información guardada** de Gemini Web.
2. Crea cada Gem temático pegando `INSTRUCCIONES_SISTEMA.md` en **Instrucciones** y adjuntando `CONOCIMIENTO_PLAYBOOKS.md` en **Conocimiento**.

### Opción 3: Estándar abierto `agentskills.io` y Claude Code

Descarga `gemini-skills-agentskills-v1.0.0.zip` desde GitHub Releases. El paquete entrega las **26 skills** en estructura plana estándar (`skills/<nombre>/SKILL.md`), los **8 agentes** (`agents/<nombre>.md`) y las reglas globales (`AGENTS.md`), listos para copiar en `.agents/` o `.claude/` dentro de cualquier proyecto o configuración personal.

---

## Catálogo completo (6 Suites · 8 Subagentes · 26 Skills)

### 1. `nucleo-sistema` — Orquestación y Gobernanza
- **Subagente:** `auditor-catalogo` (validación estructural y detección de solapamientos entre descripciones).
- **Skills:**
  - `invariables`: arbitraje epistémico, composición multi-dominio y rectificación formal ante errores.
  - `enrutamiento-de-modelos`: selección de perfil de razonamiento y tier de subagentes (`flash_lite`, `flash`, `pro`, `inherit`).
  - `eficiencia-de-contexto`: lectura quirúrgica por rangos, llamadas paralelas y ahorro de tokens sin omitir pruebas.
  - `memoria-y-continuidad`: persistencia estructurada entre sesiones con plantilla [`HANDOFF.template.md`](./plugins/nucleo-sistema/skills/memoria-y-continuidad/assets/HANDOFF.template.md).
  - `gobernanza-de-skills`: creación, depuración y evaluación empírica de skills con [`audit_catalog.py`](./plugins/nucleo-sistema/skills/gobernanza-de-skills/scripts/audit_catalog.py).

### 2. `ingenieria-software` — Desarrollo Fullstack, Arquitectura y Sistemas UI
- **Subagentes:** `revisor-independiente` (auditoría de diffs, fallos silenciosos y pruebas en sandbox), `arquitecto-sistemas` (mapeo de acoplamiento, contratos y migraciones).
- **Skills:**
  - `ingenieria-fullstack-y-refactor`: ciclo de reconocimiento, diseño mínimo, seguridad/WCAG 2.2 AA y verificación empírica.
  - `especificacion-y-arquitectura`: atributos de calidad medibles, patrón *Expand-Migrate-Contract* y plantilla [`ADR.template.md`](./plugins/ingenieria-software/skills/especificacion-y-arquitectura/assets/ADR.template.md).
  - `website-to-design-md`: extracción en vivo de tokens visuales con plantilla [`DESIGN.template.md`](./plugins/ingenieria-software/skills/website-to-design-md/assets/DESIGN.template.md) y calculadora de contraste [`validate_design_tokens.py`](./plugins/ingenieria-software/skills/website-to-design-md/scripts/validate_design_tokens.py).

### 3. `datos-e-ia` — Ciencia de Datos, Big Data e Ingeniería IA/ML
- **Subagente:** `auditor-datos-ml` (auditoría independiente de *data leakage*, validez A/B, idempotencia ETL y aislamiento RAG).
- **Skills:**
  - `ciencia-de-datos`: EDA, validación *split-before-fit*, corte temporal y verificación de experimentos A/B.
  - `ingenieria-big-data`: contratos de pipelines batch/streaming, colas *dead-letter*, *backfills* idempotentes y [`CONTRATO-PIPELINE.template.md`](./plugins/datos-e-ia/skills/ingenieria-big-data/assets/CONTRATO-PIPELINE.template.md).
  - `ingenieria-ia-ml`: ingeniería *eval-first* para sistemas RAG y agentes LLM con aislamiento estricto por tenant.

### 4. `ciberseguridad-y-sre` — Seguridad Defensiva, SRE, Cumplimiento y Strix
- **Subagente:** `auditor-seguridad` (análisis estático `source → authz → sink` con desafío de falsos positivos).
- **Skills:**
  - `auditoria-ciberseguridad-sre`: seguridad defensiva, SLIs/SLOs, alertas basadas en síntomas, respaldos y plantilla [`INFORME-AUDITORIA-SRE.template.md`](./plugins/ciberseguridad-y-sre/skills/auditoria-ciberseguridad-sre/assets/INFORME-AUDITORIA-SRE.template.md).
  - `cumplimiento-iso-itil-cobit-nist`: mapeo normativo contra ediciones oficiales vigentes con [`MATRIZ-CUMPLIMIENTO.template.md`](./plugins/ciberseguridad-y-sre/skills/cumplimiento-iso-itil-cobit-nist/assets/MATRIZ-CUMPLIMIENTO.template.md).
  - `penetration-testing-with-strix`, `api-security-testing`, `find-security-vulnerabilities-in-code` y `fix-security-vulnerabilities-with-strix`: coordinación, pruebas activas OWASP API, análisis de PRs y remediación en causa raíz con Strix.

### 5. `investigacion-y-estrategia` — Investigación, Rigor Académico, Estrategia y Legal
- **Subagentes:** `verificador-evidencia` (triangulación de fuentes primarias y auditoría bibliográfica), `panel-estrategico` (deliberación adversarial multi-lente).
- **Skills:**
  - `investigacion-profunda-verificada`: triangulación documental primaria y reconciliación de cifras discrepantes.
  - `auditor-academico`: verificación en 4 ejes (existencia, metadatos/DOI, retractaciones, respaldo metodológico) + [`check_citations.py`](./plugins/investigacion-y-estrategia/skills/auditor-academico/scripts/check_citations.py).
  - `planificacion-y-ejecucion`: hitos verificables, dependencias, riesgos y compuertas de reversión con [`PLAN-EJECUCION.template.md`](./plugins/investigacion-y-estrategia/skills/planificacion-y-ejecucion/assets/PLAN-EJECUCION.template.md).
  - `get-more-perspectives`: panel asesor de 5 lentes con votación dividida, refutación cruzada y condición clave.
  - `borradores-documentos-legales`: redacción y revisión contractual preliminar anclada a jurisdicción explícita y marcadores `[PENDIENTE]`.

### 6. `editorial-y-voz` — Comunicación Ejecutiva, Voz Personal, Narrativa y Control Antislop
- **Subagente:** `editor-antislop` (control de conservación proposicional, voz y limpieza determinista).
- **Skills:**
  - `redaccion-ejecutiva-antislop`: síntesis BLUF y documentos directivos conservando cifras, atribuciones y salvedades.
  - `match-my-writing-style`: perfilado lingüístico por idioma/canal con plantilla [`FICHA-DE-VOZ.template.md`](./plugins/editorial-y-voz/skills/match-my-writing-style/assets/FICHA-DE-VOZ.template.md).
  - `antipatron-storyscope`: escritura y edición en 2 capas para ficción, crónica y guion (ES/EN) con matriz de 10 dimensiones.
  - `mitigacion-vicios-gemini`: diccionario bilingüe de relleno generativo + linter [`lint_prose.py`](./plugins/editorial-y-voz/skills/mitigacion-vicios-gemini/scripts/lint_prose.py).

---

## Validación, pruebas y compilación de Releases

```bash
# 1. Validar manifiestos, subagentes, frontmatter, descripciones y enlaces relativos
python scripts/audit_catalog.py --root plugins --strict-warnings

# 2. Ejecutar suite completa de pruebas unitarias
python -m unittest discover -s tests -v

# 3. Regenerar paquetes de Gemini Web en dist/gemini-web/
python scripts/build_web_gems.py

# 4. Compilar paquetes ZIP, SHA256SUMS.txt y notas de release en dist/release/
python scripts/build_release.py --version 1.0.0
```
