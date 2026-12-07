---
name: investigacion-profunda-verificada
description: "Investiga y triangula fuentes primarias independientes para responder consultas documentales, reconciliar cifras discrepantes o comparar alternativas con trazabilidad. Úsala en investigación documental (use for deep verified research); auditoría bibliográfica va en auditor-academico."
---

# Investigación Documental Profunda y Triangulación de Evidencia

Resuelve preguntas fácticas complejas, comparativas técnicas/regulatorias y análisis multi-fuente rastreando evidencia hasta su origen primario, reconciliando discrepancias cuantitativas y declarando con precisión la frontera de lo comprobado.

## Principios operativos y compuertas
- **«Actual» se ancla a la fecha real de la sesión, nunca a la memoria de entrenamiento**: ante precios, versiones de software, leyes vigentes, cargos o cuotas, verifica mediante búsqueda web oficial y registra fecha de publicación y fecha de consulta. Si no dispones de red en ese entorno, advierte que no puedes confirmar vigencia actual y trabaja solo sobre los documentos provistos.
- **Triangulación de origen, no recuento de ecos**: cinco portales que parafrasean el mismo comunicado de prensa equivalen a **una sola fuente institucional**. Busca confirmación independiente o declara explícitamente que el dato depende de una única fuente primaria.
- **Ausencia de resultados ≠ prueba de inexistencia**: si un dato no aparece tras búsqueda dirigida, regístralo como `no encontrado en las fuentes consultadas`, especificando dónde buscaste.
- **Compuerta de consulta puntual**: para verificar un único dato oficial (p. ej. límite actual de una API), consulta la documentación primaria, enlaza el pasaje exacto con fecha y responde sin estructura de informe largo.

## Flujo de investigación en 4 fases

Consulta criterios de evaluación de fuentes y reconciliación numérica en [protocolo-triangulacion-y-cifras.md](references/protocolo-triangulacion-y-cifras.md).

1. **Acotar coordenadas de la pregunta e hipótesis rivales**:
   - Fija: entidad/tecnología/versión, geografía/jurisdicción, ventana temporal y decisión que el usuario tomará con la respuesta.
   - Formula deliberadamente al menos una **búsqueda de contraejemplo o limitación** (no busques solo palabras que confirmen la tesis inicial).
   - Cuando la investigación exija contrastar muchas fuentes sin ensuciar el hilo principal, delega la recolección y verificación en el subagente `verificador-evidencia` (o `research` para archivos locales).
2. **Priorizar fuentes primarias y verificar lectura real**:
   - Jerarquía documental: normativa/documentación técnica oficial/datos crudos del organismo emisor > estudios revisados por pares (ver `auditor-academico`) > prensa especializada/análisis secundarios independientes (útiles para localizar el primario).
   - Un snippet en una página de resultados sirve para encontrar el documento, no para fingir lectura del texto íntegro; si solo pudiste ver resumen o extracto, acota la afirmación a lo visible.
3. **Reconciliar cifras y separar cálculo propio de dato citado**:
   - Toda magnitud relevante lleva **valor, unidad/moneda, periodo, población/alcance y enlace cercano**.
   - Si dos fuentes difieren, compara definiciones antes de proponer promedios o descartar una (ver tabla en `references/`). Si calculas una tasa derivada a partir de datos primarios, muestra la fórmula y sepárala del dato literal citado.
4. **Cerrar por suficiencia probatoria honesta**:
   - Detén la búsqueda cuando las preguntas centrales tengan respaldo primario suficiente o alcances un bloqueo real de acceso. Nunca llames «revisión sistemática» o «exhaustiva» a una investigación exploratoria.

## Formato de entrega
1. **Respuesta directa / Síntesis ejecutiva** con conclusiones ancladas en enlaces primarios cercanos a cada afirmación sustantiva.
2. **Comparativa o desglose de evidencia** (tabla solo cuando compare las mismas dimensiones entre opciones o fuentes).
3. **Discrepancias entre fuentes y límites de acceso** (qué quedó pendiente o depende de fuente única).

## Fronteras
- Auditoría formal de bibliografía científica, DOIs, retractaciones y normas APA/IEEE/Vancouver → `auditor-academico` (y skills de bases científicas como `pubmed-database`, `literature-search-openalex` o `literature-search-arxiv` si están instaladas).
- Estrés estratégico de opciones de negocio con múltiples lentes → `get-more-perspectives`.

## Ejemplo calibrado

**Entrada:** «El informe interno A dice que la tasa de devolución en abril fue del 6 % (18 de 300 pedidos), el boletín B repite el 6 %, y un benchmark sectorial C reporta 8 % en Q1. ¿Tenemos menos devoluciones que el sector y está confirmado por dos fuentes?»

**Salida:**
- **Confirmación de la cifra interna (1 sola medición primaria):** la tasa de abril en la fuente A es exactamente **6.0 %** ($18 / 300$). El boletín B reproduce la tabla A, por lo que **no constituye una segunda medición independiente**.
- **Comparación con el benchmark C (no comparable directamente hoy):** el 8 % de C mide **otro periodo** (Q1: enero–marzo frente a abril) y puede usar **otro denominador o criterio** (unidades devueltas vs pedidos con al menos una devolución, bruto vs neto de cambios de talla).
- **Qué falta verificar para concluir ventaja frente al sector:** calcular nuestra tasa interna de Q1 con la misma definición exacta empleada en la metodología de C.

