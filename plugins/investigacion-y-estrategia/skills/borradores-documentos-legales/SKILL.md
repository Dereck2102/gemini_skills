---
name: borradores-documentos-legales
description: "Redacta o revisa borradores de contratos, NDA, términos y políticas de privacidad según jurisdicción explícita, marcadores pendientes y fuentes oficiales. Úsala para cláusulas o revisión legal (use for legal drafts and reviews); documentos no jurídicos van en redaccion-ejecutiva-antislop."
---

# Borradores y Revisión Estructurada de Documentos Legales

Produce borradores contractuales, políticas de privacidad, términos de servicio, acuerdos de confidencialidad (NDA) y matrices de revisión de cláusulas anclados en hechos explícitos y jurisdicción declarada, como **insumo técnico-informativo para revisión por abogado habilitado**.

## Principios operativos y salvaguardas
- **Carácter informativo explícito**: todo entregable es un borrador de trabajo o análisis preliminar de riesgos contractuales; nunca declares que el texto «garantiza plena validez jurídica» o «cumple al 100 % la ley» sin revisión profesional habilitada en la jurisdicción.
- **La jurisdicción no es decorativa**: el derecho aplicable cambia sustancialmente cláusulas de limitación de responsabilidad, no competencia, propiedad intelectual laboral, protección de datos y consumo. Si el usuario no indicó país/estado y el documento depende de ello, pregúntalo o redacta parametrizando explícitamente `[PENDIENTE: Jurisdicción y fuero aplicable]` sin inventar artículos ni códigos.
- **Prohibido inventar hechos, plazos, montos o referencias legales**: todo dato comercial no aportado queda aislado con marcador visible `[PENDIENTE: <dato exacto a completar>]`. Si citas una ley o reglamento vigente, verifícalo en fuente oficial (boletín/diario oficial) citando norma exacta, jurisdicción, enlace y fecha.
- **Minimización de datos sensibles**: no arrastres DNI/identificaciones, domicilios reales ni secretos de otros documentos hacia ejemplos o plantillas.

## Flujo de ejecución según modalidad

### Ruta A: Redacción de borrador o cláusula nueva
1. **Fijar parámetros contractuales esenciales**: partes y roles (quién presta/revela, quién recibe/paga), objeto, jurisdicción/idioma, duración, contraprestación, propiedad de entregables y postura deseada (equilibrada, protectora del proveedor o protectora del cliente).
2. **Separar requisito normativo de elección comercial**:
   - Redacta con definiciones en mayúscula inicial utilizadas de forma 100 % consistente en todo el articulado (nunca llames `el Proveedor`, `el Contratista` y `la Empresa` a la misma parte indistintamente).
   - Señala fuera del clausulado las decisiones de negocio que el usuario debe elegir (p. ej. tope de responsabilidad de 12 meses de honorarios vs daño directo abierto, renovación automática vs expresa).

### Ruta B: Revisión de un contrato o documento aportado
1. **Auditar consistencia interna antes de opinar**:
   - Verifica términos definidos huérfanos o ambiguos, referencias cruzadas rotas (`«según la Cláusula 9.4»` cuando no existe), plazos contradictorios entre cuerpo y anexos, mecanismos de terminación asimétricos y supervivencia de obligaciones.
2. **Clasificar observaciones por impacto real (no confundir estilo con riesgo jurídico/comercial)**:
   - Usa la matriz [REVISION-CLAUSULAS.template.md](assets/REVISION-CLAUSULAS.template.md) vinculando cada riesgo material a la cláusula exacta y entregando **texto alternativo concreto listo para negociar**.

## Formato de entrega
- **En redacción**: borrador estructurado con marcadores `[PENDIENTE: ...]` + bloque final de **Decisiones comerciales abiertas, supuestos asumidos y puntos para revisión con abogado local**.
- **En revisión**: resumen ejecutivo de los 3–5 riesgos principales + tabla completa basada en [REVISION-CLAUSULAS.template.md](assets/REVISION-CLAUSULAS.template.md).

## Fronteras
- Informes corporativos, memorandos, propuestas comerciales o correos no jurídicos → `redaccion-ejecutiva-antislop`.
- Evaluación técnica de controles ISO 27001, NIST, COBIT o ITIL → `cumplimiento-iso-itil-cobit-nist`.

## Ejemplo calibrado

**Entrada:** «Revisa esta cláusula de un contrato B2B de desarrollo de software (somos el proveedor; ley aplicable aún no definida): “El Proveedor indemnizará al Cliente por cualquier daño directo, indirecto o lucro cesante derivado del uso del Software, sin límite de cuantía ni plazo, y cede en exclusiva toda herramienta o librería empleada en el proyecto.”»

**Salida (extracto de matriz de revisión):**
- **Riesgo 1 (`Crítico · Responsabilidad ilimitada y lucro cesante`):** asumir daños indirectos/lucro cesante sin tope económico ni temporal expone al proveedor a contingencias desproporcionadas frente al precio del contrato.
  - *Redacción alternativa de negociación:* limitar la responsabilidad agregada total al importe efectivamente abonado en los `[PENDIENTE: 6 / 12]` meses previos al evento generador, excluyendo daños indirectos y lucro cesante salvo dolo, culpa grave o infracción comprobada de confidencialidad/propiedad intelectual de terceros (ajustar exclusiones imperativas según `[PENDIENTE: Jurisdicción aplicable]`).
- **Riesgo 2 (`Crítico · Contaminación de IP previa y librerías reutilizables`):** «cede en exclusiva toda herramienta o librería empleada» transferiría tus *frameworks* propios previos e incumpliría licencias open-source (*MIT/Apache*).
  - *Redacción alternativa de negociación:* separar **Propiedad Intelectual Preexistente y Herramientas Base** (que permanecen en titularidad del Proveedor otorgando al Cliente licencia no exclusiva y perpetua en cuanto estén integradas en el Entregable) de los **Entregables Desarrollados a Medida** pagados por el Cliente, más anexo de componentes Open Source bajo sus respectivas licencias.
*Nota: Análisis preliminar informativo para negociación; validar topes de exoneración imperativos con abogado habilitado en la jurisdicción final del contrato.*

