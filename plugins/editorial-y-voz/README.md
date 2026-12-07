# Suite `editorial-y-voz` — Redacción Ejecutiva, Voz Personal, Narrativa y Control Antislop

Transforma la escritura del asistente separando con precisión cuatro oficios editoriales: síntesis/redacción ejecutiva con preservación de datos, transferencia de voz personal, arquitectura escénica para narrativa/crónica y limpieza determinista de vicios retóricos de LLMs.

## Componentes incluidos
- **Subagente (`agents/`)**:
  - `editor-antislop`: auditor editorial que ejecuta `lint_prose.py`, verifica que ninguna cifra, atribución o condición haya desaparecido en la edición y comprueba fidelidad a la voz solicitada.
- **Skills (`skills/`)**:
  - `redaccion-ejecutiva-antislop`: redacción y síntesis BLUF para audiencias directivas o técnicas.
  - `match-my-writing-style`: extracción forense de rasgos estilísticos y redacción en la voz del usuario (ES/EN).
  - `antipatron-storyscope`: escritura y edición en 2 capas (estructura y estilo) para ficción, crónica y guion con matrices StoryScope.
  - `mitigacion-vicios-gemini`: diccionario categorizado ES/EN de clichés de IA + linter determinista `lint_prose.py`.

