# Suite `ingenieria-software` — Ingeniería Fullstack, Arquitectura y Sistemas UI

Integra flujos de desarrollo por fases inspirados en `feature-dev`, `pr-review-toolkit` y `superpowers`, junto con subagentes de arquitectura y revisión independiente con contexto limpio.

## Componentes incluidos
- **Subagentes (`agents/`)**:
  - `revisor-independiente`: segunda opinión crítica sobre diffs, manejo de errores, concurrencia, contratos y ejecución real de tests en sandbox.
  - `arquitecto-sistemas`: exploración de acoplamiento, diseño de contratos entre módulos, migraciones *expand-contract* y evaluación de trade-offs.
- **Skills (`skills/`)**:
  - `ingenieria-fullstack-y-refactor`: ciclo de reconocimiento → diseño mínimo → implementación segura/accesible → verificación empírica.
  - `especificacion-y-arquitectura`: diseño de sistemas, atributos de calidad medibles (SLOs), migraciones y plantillas ADR.
  - `website-to-design-md`: ingeniería inversa de sistemas de diseño vivos con el navegador + validador determinista de contraste WCAG (`validate_design_tokens.py`).

