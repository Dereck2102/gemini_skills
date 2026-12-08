# Historial de cambios

Todos los cambios relevantes de este proyecto se documentan siguiendo [Keep a Changelog 1.1.0](https://keepachangelog.com/es-ES/1.1.0/) y [Versionado Semántico 2.0.0](https://semver.org/lang/es/).

## [1.0.0] - 2026-12-08

### Added
- **6 suites de plugins (`plugins/`)** con manifiestos `plugin.json` compatibles con Google Antigravity y Gemini CLI: `nucleo-sistema`, `ingenieria-software`, `datos-e-ia`, `ciberseguridad-y-sre`, `investigacion-y-estrategia` y `editorial-y-voz`.
- **8 subagentes en modo lectura y contexto aislado (`agents/*.md`)**: `auditor-catalogo`, `revisor-independiente`, `arquitecto-sistemas`, `auditor-datos-ml`, `auditor-seguridad`, `verificador-evidencia`, `panel-estrategico` y `editor-antislop`.
- **26 skills estructuradas con divulgación progresiva en 3 niveles** (`SKILL.md` + `references/` + `assets/` + `scripts/`), incluyendo compuertas de decisión, contratos de entrega, fronteras explícitas y ejemplos calibrados.
- **Validadores y linters deterministas en Python estándar**: `audit_catalog.py`, `validate_design_tokens.py` (contraste WCAG 2.2), `check_citations.py` (cruce de citas APA/IEEE/LaTeX y sintaxis DOI ISO 26324) y `lint_prose.py` (control antislop bilingüe ES/EN con protección de citas y bloques de código).
- **Compilador para Gemini Web (`scripts/build_web_gems.py`)** y paquetes listos en `dist/gemini-web/` (Información guardada global + 6 Gems temáticos).
- **Instalador local seguro (`scripts/install_local.py`)** con soporte de vista previa (`--dry-run`), respaldo previo automático y modo sin respaldo (`--no-backup`), junto al registro de workspace [`.agents/plugins.json`](./.agents/plugins.json).
- **Empaquetador de releases (`scripts/build_release.py`)** que genera paquetes `.zip` deterministas para plugins, Gemini Web y formato plano `agentskills.io` junto con sumas `SHA256SUMS.txt` y `RELEASE_NOTES.md`.
- **Suite de pruebas unitarias (`tests/test_scripts.py`)** cubriendo auditoría de catálogo, cálculos WCAG, análisis de citas, linter editorial, instalación local y generación de releases.
