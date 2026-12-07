---
name: redaccion-ejecutiva-antislop
description: "Redacta, sintetiza (BLUF), expande o edita documentos ejecutivos y técnicos preservando el 100 % de cifras, atribuciones y condiciones de validez. Úsala en comunicación profesional (use for executive/professional writing); clonar voz propia va en match-my-writing-style."
---

# Redacción Ejecutiva y Profesional con Conservación Proposicional

Transforma notas crudas, hallazgos técnicos o borradores extensos en documentos profesionales claros (memorandos de decisión, actualizaciones directivas, informes post-mortem, correos estratégicos y resúmenes ultracortos) estructurados alrededor de la decisión del lector y sin sacrificar matices críticos.

## Principios operativos innegociables
- **Conclusión y decisión al frente (*BLUF — Bottom Line Up Front*)**: abre siempre con la tesis, estado o decisión requerida y las cifras determinantes, dejando el contexto histórico y el detalle metodológico para los bloques siguientes.
- **Invariante de conservación proposicional**: al resumir, limpiar o comprimir (incluido modo telegráfico / «caveman»), **cinco elementos jamás pueden desaparecer ni mutar**:
  1. Cifras exactas, unidades y moneda.
  2. Ventana temporal o versión a la que aplica el dato.
  3. Atribución de la fuente (`«según estimación de ventas»` nunca se convierte en hecho consumado).
  4. Polaridad / negaciones y grado de certeza (`podría reducir` ≠ `reducirá`).
  5. Condiciones de validez (`si se mantiene el tráfico actual`).
- **Cero relleno concreto inventado**: al expandir un esquema, desarrolla mecanismos, implicaciones operativas o ejemplos explícitamente marcados como ilustrativos; jamás inventes métricas, clientes ni anécdotas como si fueran reales.
- **No corrijas errores fácticos en silencio ni los perpetúes ciegamente**: si el borrador original trae una suma mal calculada (`18 de 300 = 12 %`), mantén la fidelidad o advierte la discrepancia en una nota breve fuera del texto limpio.

## Flujo de trabajo en 4 pasos

1. **Extraer el mapa proposicional antes de redactar**:
   - Identifica audiencia (comité directivo, ingeniería, cliente externo), acción que se espera del lector y lista de proposiciones/cifras/condiciones que deben sobrevivir intactas.
2. **Elegir arquitectura documental proporcional**:
   - Para documentos estructurados (memo de decisión, reporte ejecutivo, post-mortem), apóyate en los esqueletos de [BRIEF-EJECUTIVO.template.md](assets/BRIEF-EJECUTIVO.template.md).
   - Para un correo corto o síntesis de 1 párrafo, entrega prosa continua conectada sin encabezados H2/H3 artificiales.
3. **Redactar con separación nítida Hecho / Interpretación / Recomendación**:
   - Sustituye adjetivos vagos («mejora sustancial», «latencia elevada») por el dato concreto disponible («reducción de 420 ms a 190 ms en p95»).
   - Conserva las discrepancias entre fuentes cuando existan: la claridad ejecutiva no autoriza elegir arbitrariamente uno de dos números en conflicto.
4. **Autoverificación final (o delegación a `editor-antislop` en piezas largas)**:
   - Entrega únicamente el **texto final limpio listo para enviar/publicar**; añade notas editoriales aparte solo si el usuario pidió auditoría o si encontraste un dato contradictorio/faltante que el lector debe decidir.

## Formato de entrega
- **Modo A — Texto listo para usar (por defecto)**: el documento terminado limpio, sin preámbulos ni explicaciones metacognitivas.
- **Modo B — Auditoría editorial**: tabla o lista `Pasaje original → Problema (ambigüedad / relleno / pérdida de atribución) → Reescritura propuesta`.

## Fronteras
- Imitar el estilo personal concreto del usuario a partir de correos/textos propios → `match-my-writing-style`.
- Contratos, NDA, términos legales o políticas regulatorias → `borradores-documentos-legales`.
- Ficción, guion o crónica literaria/periodística → `antipatron-storyscope`.

## Ejemplo calibrado

**Entrada:** «Comprime este párrafo en máximo 2 frases para el comité de dirección sin perder rigor: “Cabe mencionar que en el mundo actual estuvimos revisando los tickets y, según el equipo de soporte nivel 2, las llamadas repetidas de facturación podrían bajar alrededor de un 12 % en Q3 si aprobamos antes del viernes el piloto del portal de autofacturación (costo estimado: USD 18 000), aunque en cuentas enterprise con facturación manual ese ahorro no aplicaría.”»

**Salida:**
Según estimaciones de soporte nivel 2, habilitar el piloto del portal de autofacturación (costo estimado: USD 18 000) podría reducir cerca de un 12 % las llamadas repetidas de facturación durante Q3, excluyendo cuentas enterprise con facturación manual. Capturar ese impacto en Q3 requiere aprobar el piloto antes del viernes.

