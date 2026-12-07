---
name: mitigacion-vicios-gemini
description: "Elimina relleno retórico, saludos/cierres rituales, énfasis vacío, tríos mecánicos, falsos contrastes y formato ornamental en textos ES/EN con linter determinista. Úsala para depurar prosa con vicios de IA o humanizar borradores (use to de-slop and clean AI writing tells)."
---

# Mitigación de Vicios Retóricos y Control Antislop (ES / EN)

Depura textos en español e inglés eliminando tics predecibles de modelos generativos (aperturas serviles, hipérboles sin evidencia, muletillas de transición, contrastes teatrales, simetría mecánica y abuso de formato) mientras preserva al 100 % las citas literales, términos técnicos precisos y condiciones que alteran el significado.

## Alcance y límites honestos
- **Control de calidad editorial, no camuflaje forense**: este procedimiento eleva densidad informativa y naturalidad sintáctica, pero no identifica quién escribió un texto ni sirve para prometer evasión de detectores ni emitir «porcentajes de humanidad».
- **Respeto absoluto de zonas protegidas**: jamás edites ni «limpies» texto dentro de **citas textuales entrecomilladas**, bloques de código, extractos legales literales o muestras cuya voz original deba conservarse intacta.

## Flujo de depuración en 3 pasadas

Consulta el diccionario completo ES/EN de patrones prohibidos y reemplazos en [lexico-y-estructuras-antislop.md](references/lexico-y-estructuras-antislop.md).

1. **Pasada 1 — Escaneo determinista (`lint_prose.py`) cuando haya archivo o texto largo**:
   - Si trabajas sobre un archivo `.md` o `.txt` (o un borrador guardado en `scratch/`), ejecuta el linter determinista:
     ```bash
     python plugins/editorial-y-voz/skills/mitigacion-vicios-gemini/scripts/lint_prose.py RUTA_ARCHIVO
     ```
     *(O desde `~/.gemini/config/plugins/editorial-y-voz/skills/mitigacion-vicios-gemini/scripts/lint_prose.py` fuera de este repositorio).* También puedes delegar el control cruzado de fidelidad y estilo en el subagente `editor-antislop`.
2. **Pasada 2 — Cirugía estructural y léxica (las 6 podas)**:
   - **Aperturas y cierres rituales**: corta todo «¡Claro!», «Excelente pregunta», «A continuación exploraremos», «En conclusión/En resumen» que solo repita lo dicho, y «¿Quieres que profundice?».
   - **Énfasis vacío → Consecuencia concreta**: reemplaza «es crucial/vital/fundamental/sin duda» por **qué se rompe o qué cuesta** si no se hace (conservando usos técnicos reales como *«derecho fundamental»* o *«signos vitales»*).
   - **Muletillas y calcos gastados**: poda «cabe destacar», «en el panorama actual», «sumergirse en / delve into», «tapiz / tapestry», «testamento de / testament to», y colas de gerundio colgante (`«...consolidando así una visión integral»`).
   - **Contrastes binarios teatrales**: elimina el tic `«No es solo X, es Y»` / `«No se trata de X, sino de Y»` cuando solo dramatiza; exprésalo en afirmación directa (conserva únicamente distinciones técnicas reales, como *«autenticación no equivale a autorización»*).
   - **Ruptura de simetría metronómica**: desarma listas donde cada viñeta sigue mecánicamente `**Título en negrita:** explicación de una frase` o agrupa todo en tríos forzados (`A, B y C` en cada párrafo).
   - **Higiene de formato**: elimina emojis decorativos, exceso de negritas en prosa corrida, rayas largas (`—`) usadas como muleta en cada oración y encabezados H2/H3 en respuestas de tres párrafos.
3. **Pasada 3 — Verificación de incertidumbre específica**:
   - Sustituye el *hedging* cobarde («quizás podría ser interesante considerar...») por **incertidumbre específica**: qué dato falta, de qué condición depende y qué sí puede afirmarse hoy.

## Formato de entrega
- **Modo Reescritura (por defecto)**: entrega directamente el texto depurado limpio, sin comentarios previos ni posteriores.
- **Modo Auditoría Antislop**: salida de `lint_prose.py` sintetizada en tabla `Línea / Frase → Vicio detectado → Corrección directa` (sin asignar «scores de IA»).

## Fronteras
- Estructurar desde cero memorandos BLUF o informes ejecutivos → `redaccion-ejecutiva-antislop`.
- Ajustar el texto a muestras personales del usuario → `match-my-writing-style`.
- Edición dramática y escénica de ficción o crónica → `antipatron-storyscope`.

## Ejemplo calibrado

**Entrada:** «Limpia este borrador conservando intacta la cita de Marta:
“¡Excelente punto! En el vertiginoso panorama tecnológico actual, cabe destacar que optimizar la caché no es solo una mejora técnica, es una transformación fundamental para la experiencia del usuario, garantizando velocidad, escalabilidad y resiliencia. Como escribió Marta en el ticket: ‘¡Claro! Es vital no borrar la clave de sesión’. ¿Te gustaría que profundice en Redis?”»

**Salida:**
Optimizar la caché reduce la latencia de lectura y absorbe picos de tráfico antes de saturar la base de datos. Como escribió Marta en el ticket: ‘¡Claro! Es vital no borrar la clave de sesión’.

