---
name: auditor-academico
description: "Audita citas académicas, DOIs/ISBN, retractaciones, metodología y respaldo real a las afirmaciones (APA 7, IEEE, Vancouver, Chicago, MLA). Úsala al verificar bibliografía o rigor científico (use for academic citation audits); búsqueda general va en investigacion-profunda-verificada."
---

# Auditor Académico — Verificación Bibliográfica, Estado Editorial y Rigor Científico

Evalúa manuscritos, estados del arte y listas bibliográficas separando estrictamente **cuatro ejes ortogonales**: (1) existencia de la obra, (2) exactitud de metadatos/DOI, (3) vigencia editorial (correcciones/retractaciones) y (4) respaldo metodológico real a la afirmación atribuida.

## Principios operativos innegociables
- **Cero completado por plausibilidad**: prohibido inventar o «adivinar» DOIs, números de volumen, páginas, coautores o citas textuales entrecomilladas. Lo no comprobado se marca `[no verificado / no localizado]` y jamás se mezcla silenciosamente en una bibliografía certificada.
- **Un artículo real puede estar sosteniendo una afirmación falsa**: comprobar que el DOI existe **no** valida la cita; debes contrastar si el diseño, tamaño muestral y hallazgos del trabajo respaldan la frase exacta del manuscrito (sin convertir correlación transversal en causalidad).
- **Sin detectores falsos de autoría IA**: nunca estimes «probabilidad de texto escrito por IA» ni simules métricas de perplejidad a partir del estilo; señala únicamente defectos editoriales o de atribución observables (citas fantasma, referencias desalineadas, generalizaciones sin fuente).
- **Antigüedad ≠ obsolescencia automática**: no descartes obras fundacionales por superar 4 o 5 años salvo que la rúbrica institucional exija una ventana temporal explícita de elegibilidad.

## Flujo de auditoría en 4 fases

1. **Auditoría estructural determinista del documento (citas en texto ↔ bibliografía ↔ DOIs)**:
   - Cuando el manuscrito esté en un archivo local (`.md`, `.txt`, `.tex`, `.bib`), ejecuta primero el validador determinista:
     ```bash
     python plugins/investigacion-y-estrategia/skills/auditor-academico/scripts/check_citations.py RUTA_MANUSCRITO
     ```
     *(O desde `~/.gemini/config/plugins/investigacion-y-estrategia/skills/auditor-academico/scripts/check_citations.py` cuando trabajes en otro workspace).* Esto detecta al instante citas en texto huérfanas, entradas bibliográficas no citadas, sintaxis DOI inválida y años discordantes.
2. **Verificación externa de identidad y estado editorial (Ejes 1, 2 y 3)**:
   - Contrasta cada referencia en bases primarias (registro DOI / editorial, OpenAlex, PubMed, Europe PMC, arXiv —usando además las skills de `scientific-literature` si están instaladas en el entorno— o delegando lotes grandes al subagente `verificador-evidencia`).
   - Revisa avisos editoriales (corrección / *erratum*, *expression of concern*, retractación en Crossmark / página de la revista / Retraction Watch) registrando fuente y fecha. Nunca uses resultados de un artículo retractado como evidencia científica válida.
3. **Evaluación metodológica y de soporte argumental (Eje 4)**:
   - Contrasta afirmación del manuscrito frente al alcance real del estudio: diseño experimental vs observacional, tamaño y selección muestral, tamaño del efecto e intervalos de confianza (no solo $p < 0.05$), variables de confusión y acceso efectivo (texto completo leído vs solo *abstract*).
   - Consulta las reglas de inferencia y formato en [normas-citacion-y-diseno.md](references/normas-citacion-y-diseno.md).
4. **Normalización bibliográfica**:
   - Formatea en la norma y edición pedida (`APA 7` por defecto explícito si no se indicó otra; `IEEE`, `Vancouver`, `Chicago` o `MLA`), verificando correspondencia 1:1 entre texto y lista final.

## Formato de entrega
- **Consulta sobre 1 referencia o extracto**: dictamen directo desglosando Identidad, Estado editorial, Alcance metodológico y Redacción corregida propuesta.
- **Auditoría de manuscrito o lote de referencias**: completa la matriz fila por fila usando [MATRIZ-AUDITORIA-CITAS.template.md](assets/MATRIZ-AUDITORIA-CITAS.template.md), seguida de la bibliografía depurada (separando siempre las referencias verificadas de las pendientes de localizar).

## Fronteras
- Investigación documental abierta sobre mercados, documentación de producto o prensa → `investigacion-profunda-verificada`.
- Si tienes disponible la herramienta interactiva de visualización de auditoría de citas de `scientific-literature`, puedes complementarla respetando estos 4 ejes.

## Ejemplo calibrado

**Entrada:** «Revisa este párrafo de mi tesis: “El teletrabajo incrementa la productividad individual en un 22 % en toda la industria del software (Bloom et al., 2015, doi:10.1093/qje/qju032)”».

**Salida:**
- **Ejes 1 y 2 (Identidad y Metadatos — Verificados):** Bloom, N., Liang, J., Roberts, J., & Ying, Z. J. (2015), *Does Working from Home Work? Evidence from a Chinese Experiment*, *The Quarterly Journal of Economics*, 130(1), 165–218. `https://doi.org/10.1093/qje/qju032`.
- **Eje 3 (Estado editorial):** vigente (sin avisos de retractación en Oxford Academic a la fecha de consulta).
- **Eje 4 (Soporte a la afirmación — Sobregeneralización y cifra imprecisa):** el experimento aleatorio se realizó con operadores de un *call center* de una agencia de viajes en China (Ctrip), no con ingenieros de toda la industria del software, y el incremento experimental principal de rendimiento reportado fue del **13 %** (9 % por más minutos trabajados por turno/menos bajas y 4 % por llamadas por minuto; el 22 % corresponde al efecto posterior tras permitir reelección voluntaria).
- **Redacción corregida propuesta (APA 7):** «En un experimento controlado con operadores de centro de llamadas en Ctrip, Bloom et al. (2015) observaron un aumento del 13 % en el rendimiento bajo teletrabajo (y ganancias cercanas al 22 % tras abrir la elección voluntaria), aunque su extrapolación directa al desarrollo de software requiere evidencia específica del sector.»

