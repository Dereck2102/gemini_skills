# Contexto del repositorio `gemini_skills`

Este repositorio contiene la arquitectura modular de **Plugins, Subagentes, Skills, Referencias, Plantillas y Scripts** para Gemini (Antigravity, Gemini CLI, entornos compatibles con `agentskills.io` / Claude Code y paquetes compilados de Gems para Gemini Web).

- Reglas globales activas: ver `AGENTS.md`.
- Catálogo modular de suites: ver `plugins/<suite>/`.
- Validación integral del catálogo: `python scripts/audit_catalog.py --root plugins`.
- Compilación de Gems especializados para Gemini Web: `python scripts/build_web_gems.py`.
- Sincronización local con respaldo previo en `~/.gemini/config`: `python scripts/install_local.py --dry-run` / `python scripts/install_local.py --apply`.

