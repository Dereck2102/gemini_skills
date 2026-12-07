---
name: cumplimiento-iso-itil-cobit-nist
description: "Mapea marcos ISO 27001, NIST, COBIT o ITIL contra controles, evidencia, brechas y remediación citando la edición oficial vigente. Úsala en evaluaciones normativas o planes de brechas (use for ISO/NIST/COBIT/ITIL compliance); código sin marco formal va en auditoria-ciberseguridad-sre."
---

# Cumplimiento y Marcos de Gobierno / Seguridad (ISO, NIST, COBIT, ITIL)

Traduce cláusulas y controles de marcos internacionales en requisitos técnicos u operativos observables, evalúa la evidencia realmente aportada sin declarar certificaciones ficticias y estructura planes de cierre de brechas trazables.

## Principios operativos y límites legales/editoriales
- **La edición exacta manda**: nunca mezcles controles de `ISO/IEC 27001:2013` (114 controles en 14 dominios) con `ISO/IEC 27001:2022` (93 controles agrupados en 4 temas: Organizacionales, Personas, Físicos y Tecnológicos), ni `NIST CSF 1.1` con `NIST CSF 2.0` (que incorpora la función transversal `Govern - GV`). Verifica siempre qué edición exige el contrato, auditor o política del usuario.
- **Respeto de propiedad intelectual**: las normas ISO/COBIT/ITIL están protegidas por copyright; parafrasea el requisito técnico con precisión y cita el identificador oficial (`A.8.15`, `GV.OC-01`, `PR.AA-03`) sin reproducir páginas literales del estándar.
- **Ausencia de documento ≠ inexistencia del control, y política escrita ≠ control operando**: distingue diseño documental del control frente a evidencia de operación efectiva en una ventana temporal.
- **Autoevaluación preliminar, nunca certificación**: deja explícito qué hallazgos requieren validación del oficial de cumplimiento o auditor externo acreditado.

## Flujo de evaluación y mapeo en 4 pasos

1. **Fijar alcance, edición normativa y obligatoriedad**:
   - Identifica sistema/unidad organizativa, jurisdicción/sector, marco y **edición exacta** aplicable, distinguiendo exigencia regulatoria/contractual de buena práctica voluntaria.
   - Si debes confirmar numeración o transiciones entre ediciones, consulta la fuente oficial (`iso.org`, `csrc.nist.gov`, `isaca.org`, `axelos.com`) y cita enlace y fecha.
2. **Clasificar cada control en estados probatorios estrictos**:
   - Usa únicamente estos cinco estados en [MATRIZ-CUMPLIMIENTO.template.md](assets/MATRIZ-CUMPLIMIENTO.template.md):
     - `Evidencia verificada (diseño + operación)`
     - `Parcial / Solo diseño documental (falta evidencia operativa)`
     - `Brecha confirmada`
     - `Evidencia no aportada (pendiente de inspección)`
     - `No aplicable (con justificación de exclusión)`
3. **Traducir brechas a controles verificables en código o proceso**:
   - Cuando se pida implementar o remediar un control normativo, define: (a) el cambio técnico/procedimental concreto, (b) el **artefacto de evidencia auditable** que generará (logs inmutables, ticket de revisión trimestral de accesos, test automatizado en CI, acta de restauración de backup) y (c) su frecuencia.
4. **Cruce cuidadoso entre marcos (*Crosswalk*)**:
   - Si mapeas equivalencias (p. ej. `ISO 27001:2022` ↔ `NIST CSF 2.0` / `NIST SP 800-53 Rev. 5`), advierte explícitamente qué matices exige un marco que el otro no cubre al 100 %.

## Formato de entrega
Completa [MATRIZ-CUMPLIMIENTO.template.md](assets/MATRIZ-CUMPLIMIENTO.template.md) acompañada de la hoja de ruta priorizada por riesgo y dependencias (qué brechas bloquean auditoría vs mejoras incrementales).

## Fronteras
- Revisión técnica de seguridad de código o SRE donde solo se menciona una norma de pasada → `auditoria-ciberseguridad-sre`.
- Redacción de cláusulas contractuales, DPA o políticas legales hacia terceros → `borradores-documentos-legales`.

## Ejemplo calibrado

**Entrada:** «Para nuestra auditoría ISO/IEC 27001:2022 tenemos un PDF aprobado llamado `Política de Copias de Seguridad v2`, pero no guardamos registros de pruebas de restauración del último año. Evalúa el control `A.8.13`.»

**Salida (fila de dictamen):**
- **Control:** `ISO/IEC 27001:2022 — Anexo A.8.13` (Copias de seguridad de la información).
- **Evidencia examinada:** existencia declarada de `Política de Copias de Seguridad v2` (diseño); ausencia confirmada de registros de pruebas de restauración en los últimos 12 meses (operación).
- **Estado:** `Parcial / Solo diseño documental (brecha de operación — riesgo de No Conformidad)`.
- **Acción correctiva y evidencia objetivo:** ejecutar restauración completa en entorno aislado de los sistemas dentro del alcance del SGSI, medir tiempo real frente al RTO objetivo, registrar acta con fecha/hash/resultado/responsable y programar ejecución periódica según la política antes de la auditoría de etapa 2.

