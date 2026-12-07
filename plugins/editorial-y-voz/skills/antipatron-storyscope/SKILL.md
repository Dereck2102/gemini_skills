---
name: antipatron-storyscope
description: "Escribe o edita ficción, crónica y guion (ES/EN) trabajando estructura escénica, causalidad, punto de vista y cadencia con referencia editorial StoryScope sin inventar hechos en no ficción. Úsala en narrativa y crónica (use for fiction, screenwriting, and narrative nonfiction)."
---

# Antipatrón StoryScope — Escritura y Edición de Ficción, Crónica y Guion

Guía la creación y edición literaria, dramática y periodística en español e inglés operando en **dos capas deliberadas** (arquitectura escénica antes que pulido de frase), evitando los tics repetitivos de la ficción generada por modelos sin imponer nuevas fórmulas rígidas ni traicionar los hechos en no ficción.

## Principios operativos y ética documental
- **Frontera sagrada entre Ficción y No Ficción (crónica / perfil / testimonio)**:
  - *En ficción y guion:* respeta el canon establecido, el punto de vista elegido y el margen de invención concedido por el autor.
  - *En crónica, memorias o periodismo narrativo:* puedes reordenar el punto de entrada escénico o podar redundancias, pero **jamás inventes diálogos, gestos, colores, horas, causas ni testigos que no consten en el material base**. Ante un vacío documental, conserva la incertidumbre explícita antes que fabricar «color literario».
- **Cero cuotas mecánicas disfrazadas de humanidad**: no metas flashbacks forzados, finales abiertos obligatorios, personajes moralmente grises por decreto ni errores gramaticales artificiales. Un relato lineal, una fábula con cierre nítido o un tono lírico/solemne son plenamente legítimos cuando sirven a la pieza.
- **Intervención mínima eficaz en edición**: al revisar el borrador de un autor humano, diagnostica primero qué funciona en su voz y aplica la poda o reajuste más pequeño que resuelva el problema escénico.
- **Honestidad científica sobre StoryScope**: el estudio StoryScope (Russell et al., 2026) documenta tendencias agregadas en corpus de ficción en inglés; **no** es un detector de autoría individual ni garantiza puntuaciones ante clasificadores. Consulta límites exactos en [huellas-por-modelo.md](references/huellas-por-modelo.md).

## Flujo de trabajo en 2 capas

Consulta las 10 dimensiones de decisión (cuándo intervenir frente a cuándo conservar) y los pares calibrados ES/EN en [matriz-core-y-estilo.md](references/matriz-core-y-estilo.md).

### Capa 1 — Decisiones estructurales y dramáticas (antes de pulir prosa)
1. **Entrada, punto de vista y agencia**:
   - Define desde qué conciencia o cámara se observa la escena, qué desea o arriesga cada personaje y qué restricción real hace que sus actos tengan costo (evitando resoluciones por coincidencia cómoda).
2. **Eliminar la doble explicación (*Show + Tell redundante*)**:
   - Comprueba si el narrador traduce en abstracto lo que el gesto, objeto o diálogo acaba de mostrar, o si el último párrafo resume como moraleja una conclusión que el lector ya cerró dos frases antes.
3. **Diálogo con fricción o subtexto**:
   - Cada réplica debe responder a una intención distinta, ocultar algo o desplazar la situación, no funcionar como ping-pong informativo para explicar la trama al espectador.

### Capa 2 — Decisiones de estilo, sensorio y cadencia
1. **Desactivar clichés psicosomáticos automáticos**:
   - Revisa la acumulación refleja de corazones acelerados, nudos en el estómago, alientos contenidos, luces de neón parpadeantes o paisajes que espejan mecánicamente el estado de ánimo. Sustituye por acción específica, objeto concreto, diálogo o silencio.
2. **Idioma natural sin falsas reglas importadas**:
   - En español busca precisión léxica y ritmo sintáctico propio del idioma (no importes la regla anglosajona de «preferir raíz germánica corta frente a cultismo latino»). En inglés ajusta contracciones, sintaxis e idiomatismo a la época y clase/registro del narrador.
3. **Cadencia intencional**:
   - Rompe la monotonía de oraciones de idéntico compás cuando adormezca la acción, conservando paralelismos, fragmentos o repeticiones deliberadas que tengan función rítmica.

## Formato de entrega
- **Modo Creación o Reescritura (por defecto)**: entrega la pieza o escena terminada directamente en el idioma pedido. Solo si hubo una reestructuración mayor (o una restricción documental en crónica), añade al cierre 2–3 líneas sobrias explicando la decisión estructural tomada.
- **Modo Diagnóstico Editorial**: tabla o notas por escena (`Pasaje → Efecto actual en el lector → Intervención sugerida y su coste → Qué conservar intacto`), sin emitir jamás «porcentajes de texto humano».

## Fronteras
- Documentos corporativos, informes técnicos o correos ejecutivos → `redaccion-ejecutiva-antislop`.
- Limpieza mecánica de aperturas/muletillas del asistente fuera de narrativa → `mitigacion-vicios-gemini`.

## Ejemplo calibrado

**Entrada (Crónica — no ficción):** «Reescribe la apertura en dos frases entrando por lo que vio Eva, sin inventar nada fuera de esta nota de campo: “18:40. El tren quedó detenido antes del túnel. Eva estaba en el andén norte y vio al maquinista bajar con una linterna hacia el segundo vagón. La empresa aún no informó la causa.”»

**Salida:**
Desde el andén norte, Eva vio al maquinista apearse a las 18:40 del tren detenido antes del túnel y avanzar con una linterna hacia el segundo vagón. La empresa aún no ha informado qué provocó la parada.

