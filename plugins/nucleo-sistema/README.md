# Suite `nucleo-sistema` — Núcleo Operativo y Gobernanza

Coordina las reglas transversales de calidad, orquestación multi-agente, economía de contexto, persistencia de estado y mantenimiento del catálogo de skills.

## Componentes incluidos
- **Subagente (`agents/`)**:
  - `auditor-catalogo`: auditor estructural y evaluador de activación de skills, subagentes y plugins en modo solo lectura.
- **Skills (`skills/`)**:
  - `invariables`: arbitraje epistémico, composición multi-dominio y protocolo de rectificación.
  - `enrutamiento-de-modelos`: selección de perfil de modelo y tier de subagentes según riesgo × alcance × cuota.
  - `eficiencia-de-contexto`: lectura quirúrgica, delegación por tajadas y control de presupuesto de tokens.
  - `memoria-y-continuidad`: persistencia limpia en archivos de estado (`HANDOFF.md` / `AGENTS.md`).
  - `gobernanza-de-skills`: creación, depuración y auditoría de skills/plugins estilo `skill-creator`.

