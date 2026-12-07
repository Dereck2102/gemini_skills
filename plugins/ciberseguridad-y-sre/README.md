# Suite `ciberseguridad-y-sre` — Seguridad Defensiva, SRE, Cumplimiento y Strix

Separa con fronteras estrictas la auditoría defensiva y de fiabilidad SRE, el cumplimiento normativo formal y las pruebas activas autorizadas mediante Strix.

## Componentes incluidos
- **Subagente (`agents/`)**:
  - `auditor-seguridad`: auditor estático defensivo (`source → authz/sanitizer → sink`) y evaluador SRE en modo solo lectura con filtro anti-falsos positivos.
- **Skills (`skills/`)**:
  - `auditoria-ciberseguridad-sre`: seguridad de código/configuración/infraestructura + ingeniería de fiabilidad (SLI/SLO, alertas, respaldos y reversión).
  - `cumplimiento-iso-itil-cobit-nist`: trazabilidad de controles, evidencias y brechas sobre ediciones oficiales vigentes.
  - `penetration-testing-with-strix`: coordinación de pentests activos bajo alcance explícito.
  - `api-security-testing`: pruebas activas OWASP API Top 10 en REST, GraphQL y gRPC con Strix.
  - `find-security-vulnerabilities-in-code`: análisis de repositorios/PRs con Strix.
  - `fix-security-vulnerabilities-with-strix`: remediación en causa raíz, rutas hermanas y *retest* verificado.

