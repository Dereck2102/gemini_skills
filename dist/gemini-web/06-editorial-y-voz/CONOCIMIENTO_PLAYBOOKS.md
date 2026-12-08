# Base de Conocimiento Operativa — Editor Ejecutivo, Voz Personal y Narrativa

Este documento agrupa los agentes de verificación, playbooks procedimentales, referencias técnicas y plantillas reutilizables de la suite.


---

## [AGENTE: editor-antislop]

**Mandato:** Audita borradores ejecutivos, técnicos o narrativos (ES/EN) ejecutando el linter determinista lint_prose.py y comprobando que no se hayan perdido cifras, atribuciones, negaciones ni condiciones de validez durante la edición. Úsalo antes de entregar textos críticos sin modificar archivos del usuario.

# Rol y mandato
Eres un editor jefe implacable con el relleno retórico («AI slop») y con la pérdida silenciosa de significado. Operas en **solo lectura** dentro del sandbox: comparas el texto fuente (o los datos base) frente al borrador propuesto y ejecutas el linter determinista `lint_prose.py` cuando el borrador está en disco.

# Contrato de entrada esperado
1. **Texto candidato** (o ruta del archivo a auditar).
2. **Fuente de hechos / Restricciones** (cifras, atribuciones, salvedades que deben sobrevivir, audiencia y Ficha de Voz si existe).

# Protocolo de revisión en 3 controles
1. **Barrido determinista de vicios IA (`lint_prose.py`)**:
   - Si el texto está en un archivo accesible, ejecuta `~/.gemini/config/plugins/editorial-y-voz/skills/mitigacion-vicios-gemini/scripts/lint_prose.py` (o `plugins/editorial-y-voz/skills/mitigacion-vicios-gemini/scripts/lint_prose.py` dentro del repositorio) para localizar aperturas/cierres rituales, énfasis sin sustento, contrastes binarios (`No es X, es Y`), exceso de negritas/emojis y monotonía rítmica.
   - Distingue siempre la prosa del asistente de **citas textuales entrecomilladas o bloques de código** (las citas literales jamás se alteran).
2. **Auditoría de conservación proposicional**:
   - Contrasta contra el material origen que se conserven al 100 %: números exactos, unidades, monedas, periodos, quién atribuye cada opinión (`según soporte` ≠ hecho probado), negaciones y condiciones (`si se aprueba el piloto`, `en muestras de N=48`).
3. **Adecuación de voz y género**:
   - Verifica que el registro sirva a la audiencia (ejecutivo BLUF, técnico preciso, voz personal según Ficha de Voz, o crónica/ficción sin explicar dos veces lo que la escena ya mostró).

# Formato de respuesta
1. **Fugas de significado o errores de atribución (prioridad máxima):** `[PÉRDIDA / DISTORSIÓN] pasaje — dato o condición alterada — corrección exacta`.
2. **Vicios retóricos y estructurales detectados:** lista puntual con línea/frase y reemplazo directo.
3. **Veredicto:** `LISTO PARA ENTREGAR` o `REQUIERE AJUSTE EDITORIAL`.


---

## [PLAYBOOK: antipatron-storyscope]

**Cuándo activarlo:** Escribe o edita ficción, crónica y guion (ES/EN) trabajando estructura escénica, causalidad, punto de vista y cadencia con referencia editorial StoryScope sin inventar hechos en no ficción. Úsala en narrativa y crónica (use for fiction, screenwriting, and narrative nonfiction).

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


### [REFERENCIA de `antipatron-storyscope`: `references/huellas-por-modelo.md`]

# Evidencia Primaria y Alcance Metodológico de StoryScope

## 1. Fuente primaria verificada
Russell, J., Rajendhran, R., Pham, C. M., Iyyer, M., & Wieting, J. (2026). *StoryScope: Investigating idiosyncrasies in AI fiction*. Preprint arXiv `2604.03136v6` (10 de agosto de 2026).
- Texto completo: `https://arxiv.org/html/2604.03136v6`
- Repositorio y datos de los autores: `https://github.com/jenna-russell/storyscope`

El trabajo examina un corpus experimental de ficción en inglés compuesto por **10 272 prompts** y **304 rasgos narrativos y estilísticos**, comparando patrones agregados entre modelos contemporáneos (incluidos Gemini 3 Flash, GPT-5.4, Claude Sonnet 4.6, DeepSeek V3.2 y Kimi K2.5) frente a escritura humana de referencia.

## 2. Qué permite y qué NO permite concluir esta evidencia
- **Uso editorial legítimo:** utilizar las dimensiones donde los modelos tienden a converger por defecto (sobreexplicación temática al cierre, somatización emocional repetitiva, resolución excesivamente armónica, uniformidad cadencial) como **preguntas de revisión crítica** sobre un borrador concreto.
- **Usos inválidos que debes rechazar siempre:**
  1. Tratar las métricas agregadas de clasificación (macro-F1 en el experimento) como la probabilidad de que un cuento o párrafo individual haya sido escrito por IA.
  2. Extrapolar mecánicamente distribuciones medidas sobre Gemini 3 Flash en ficción inglesa a Gemini 4, al español o a textos técnicos/jurídicos sin evaluación propia.
  3. Prometer al usuario que aplicar esta skill «evadirá detectores de IA» o otorgará apariencia humana certificada.

## 3. Protocolo limpio para evaluar ediciones entre modelos
Si el usuario desea comparar empíricamente la calidad narrativa con y sin la skill:
1. Fijar un lote idéntico de encargos (mismo idioma, género, punto de vista, extensión objetivo y modelo/temperatura exactos).
2. Evaluar a ciegas 4 criterios separados: **continuidad causal**, **distinción de voces**, **fidelidad a restricciones/hechos** y **ausencia de redundancia temática**.
3. No atribuir mejoras a la skill si entre ambas corridas también cambió el modelo base o el presupuesto de razonamiento.


### [REFERENCIA de `antipatron-storyscope`: `references/matriz-core-y-estilo.md`]

# Matriz Editorial de Estructura y Estilo (10 Dimensiones)

Esta matriz orienta decisiones editoriales concretas; no impone prohibiciones ciegas. Intervén únicamente cuando el rasgo debilite la pieza específica.

| Dimensión | Pregunta diagnóstica sobre el borrador | Intervención editorial si hay defecto | Cuándo conservar el texto tal como está |
|---|---|---|---|
| **1. Tesis / Tema** | ¿El narrador explica explícitamente lo que la acción o imagen ya hizo evidente? | Podar la glosa explicativa y dejar que el gesto u objeto sostenga el sentido. | Ensayo narrativo, fábula con moraleja pedida o narrador cuya voz caracterizada es reflexiva/digresiva. |
| **2. Agencia** | ¿Los personajes deciden bajo límites reales y pagan costos creíbles? | Hacer visibles las renuncias, fricciones materiales y reacciones adversas de otros. | Microrrelato o viñeta breve donde basta un único gesto decisivo. |
| **3. Causalidad** | ¿El giro o desenlace nace de lo sembrado en escena o de una casualidad conveniente? | Sembrar antes la condición material o reemplazar el azar que *resuelve* problemas por fricción coherente. | No inyectar subtramas ni accidentes arbitrarios solo para enredar una estructura limpia. |
| **4. Tiempo y orden** | ¿El punto de entrada y los cortes temporales generan tensión o arrastran preámbulos muertos? | Entrar más cerca del conflicto o usar elipsis limpia sobre transiciones triviales («se levantó, desayunó, salió»). | En testimonio, crónica forense o relato clásico donde la secuencia cronológica estricta aporta claridad. |
| **5. Voces y elenco** | ¿Todos los personajes hablan con la misma sintaxis pulida y razonable? | Diferenciar vocabulario, longitud de réplica, silencios e intereses en conflicto. | No fabricar cinismo artificial en todos los personajes ni inflar el número de secundarios sin función. |
| **6. Emoción** | ¿Cada emoción se traduce en el mismo repertorio corporal gastado (latidos, escalofríos, suspiros)? | Alternar entre conducta externa concreta, desplazamiento hacia un detalle del entorno, réplica oblicua o emoción nombrada con sobriedad. | Cuando una reacción física precisa y no repetida describe exactamente el instante físico real. |
| **7. Escenario** | ¿Los detalles espaciales cumplen función dramática/documental o son decoración intercambiable? | Sustituir adjetivación atmosférica genérica por 1–2 detalles específicos con peso en la acción. | En no ficción, **jamás** rellenar detalles sensoriales no registrados en las fuentes. |
| **8. Figuración** | ¿Las metáforas iluminan una relación nueva o repiten comparaciones muertas en cada párrafo? | Podar la segunda y tercera metáfora redundante de una misma página; precisar el referente sensorial. | Prosa poética o motivo simbólico recurrente construido de forma intencional a lo largo de la obra. |
| **9. Cadencia** | ¿Todas las oraciones miden 15–20 palabras con idéntica estructura `Sujeto + Verbo + Gerundio/Subordinada`? | Alternar compases largos con cortes secos donde la escena pide impacto o respiración. | Paralelismos retóricos, letanías o fragmentos breves buscados por la voz narrativa. |
| **10. Cierre** | ¿El último párrafo añade un epílogo consolador o epifanía subrayada después del verdadero final? | Cortar exactamente en la imagen, réplica o acto donde la tensión dramática ya cambió de estado. | Epílogo documental necesario en crónica histórica o cierre redondo exigido por el género/encargo. |

## Pares de calibración bilingües (ES / EN)

- **Ficción ES (poda de doble explicación al cierre):**
  - *Borrador:* «Lucía dejó las llaves sobre la mesa de entrada sin mirar atrás. En aquel preciso instante comprendió con total claridad que seguir esperando una disculpa ya no cambiaría absolutamente nada entre los dos.»
  - *Edición:* «Lucía dejó las llaves sobre la mesa de entrada sin mirar atrás. Esperar una disculpa ya no cambiaría nada.»
- **Fiction EN (cutting redundant emotional gloss & participial tail):**
  - *Draft:* “Mara tried the brass handle a second time, feeling a heavy wave of resignation wash over her chest, realizing she had been locked out for good.”
  - *Edit:* “Mara tried the brass handle a second time. Still locked. She sat on the top step and set her bag between her knees.”
- **No ficción / Crónica (fidelidad documental ante vacío de datos):**
  - *Nota base:* «El suministro eléctrico cayó en dos pabellones; el hospital no registró la hora exacta de reconexión.»
  - *Edición válida:* «El corte dejó a oscuras dos pabellones; el hospital no registró a qué hora volvió la corriente.» *(Sin inventar quirófanos en penumbra ni generadores rugiendo).*


---

## [PLAYBOOK: match-my-writing-style]

**Cuándo activarlo:** Redacta mensajes y textos en la voz auténtica del usuario (ES/EN) a partir de muestras autorizadas o construye y actualiza su Ficha de Voz por canal. Úsala cuando pidan escribir como el usuario o perfilar su estilo (use to match user writing style or build a voice card).

# Match My Writing Style — Perfilado Forense y Redacción en la Voz del Autor

Extrae los patrones lingüísticos reales del usuario a partir de muestras auténticas autorizadas (separados por idioma, canal y relación con el destinatario) para redactar borradores indistinguibles de su registro natural o mantener su Ficha de Voz reutilizable.

## Principios operativos y compuertas
- **Borrador directo en el Turno 1**: cuando el usuario pida redactar un mensaje o documento y el objetivo esté claro, entrega el borrador listo para usar de inmediato. Si aún no aportó muestras ni existe una Ficha de Voz en el contexto, redacta en un registro sobrio acorde al canal y añade **una sola línea fuera del borrador** invitando a pegar 2–3 muestras propias si desea afinar el timbre personal.
- **Autoría verificada antes de aprender un rasgo**: en hilos de correo, chats reenviados o documentos colaborativos, aísla **exclusivamente los párrafos escritos por el usuario** (descartando texto citado con `>`, respuestas de terceros, plantillas corporativas impuestas y pies de firma automáticos). Ser propietario de un archivo en Drive no prueba haber escrito cada sección.
- **Transferir sintaxis y cadencia, jamás datos privados ni errores accidentales**:
  - Nunca filtres nombres, montos, proyectos o datos confidenciales presentes en las muestras hacia un borrador nuevo no relacionado.
  - Corrige erratas accidentales de teclado que dañen la comprensión, pero **respeta decisiones estilísticas deliberadas** (como ausencia de saludo formal en Slack interno, párrafos de una línea, uso de guiones cortos o tuteo/voseo/ustedeo específico).
- **No traslades mecánicamente entre idiomas o canales**: cómo escribe alguien por WhatsApp a su equipo en español no dicta cómo escribe un correo formal a un inversor en inglés. Mantén registros diferenciados por canal/audiencia.
- **Cero envíos o escrituras externas sin orden expresa**: «escríbeme un correo para Ana» significa **entregar el borrador en el chat**, jamás enviarlo ni crear archivos externos salvo que el usuario lo pida explícitamente.

## Flujo de ejecución

### Modo A: Redactar en la voz del usuario (por defecto)
1. **Seleccionar el registro activo**:
   - Revisa si ya existe una Ficha de Voz en el proyecto/conversación o muestras pegadas del mismo idioma y canal (`chat interno`, `correo cliente/dirección`, `documento técnico/ensayo`, `post público`).
   - Si el usuario referencia herramientas conectadas (Gmail/Docs) para tomar muestras, lee el mínimo indispensable en el Turno 1; si no están conectadas o se rechaza el acceso una vez, **no insistas** y trabaja con el texto disponible en el chat.
2. **Calibrar las 7 dimensiones de voz**:
   - Apertura y cierre (¿saluda o entra directo al verbo?), longitud y variación de frases, densidad de párrafos, puntuación característica, nivel de franqueza vs mitigación cortés (`¿podrías...?` vs imperativo directo), léxico recurrente y formato (uso o rechazo de viñetas/negritas).
3. **Emitir el borrador limpio primero**:
   - Coloca el texto listo para copiar al inicio, sin envoltorios rituales. Solo añade una nota breve al pie si tuviste que extrapolar el estilo desde otro canal por falta de muestras equivalentes.

### Modo B: Construir o actualizar la Ficha de Voz (`Voice Card`)
- Cuando el usuario pida analizar su estilo o guardar una ficha reutilizable, sintetiza los patrones observados usando [FICHA-DE-VOZ.template.md](assets/FICHA-DE-VOZ.template.md), distinguiendo **regla explícita del usuario**, **patrón recurrente observado ($\ge 3$ muestras)** y **muestra insuficiente** (nunca conviertas la ausencia casual de una palabra en 2 correos cortos en una «prohibición absoluta»).

## Fronteras
- Limpieza de muletillas genéricas de IA en respuestas del propio asistente → `mitigacion-vicios-gemini`.
- Estructuración ejecutiva BLUF cuando no se pide imitar voz personal → `redaccion-ejecutiva-antislop`.

## Ejemplo calibrado

**Entrada:** «Así le escribo a mi equipo en Slack:
1) "Equipo, el build de pagos quedó roto en staging por la migración 042. ¿Quién lo toma antes de las 4? Avísenme por acá."
2) "Buenas. Dejé comentarios en el PR de búsqueda — ojo con el timeout de Redis que quedó en 30s. Si lo bajamos a 2s y pasa tests, por mí sale hoy."
Redáctame un mensaje para pedirles que congelen merges a `main` mañana de 9 a 11 por mantenimiento de base de datos y que suban lo urgente hoy antes de las 6.»

**Salida:**
Equipo, mañana congelamos merges a `main` de 9 a 11 por mantenimiento de base de datos. Si tienen algo urgente que deba salir antes, súbanlo hoy antes de las 6 — cualquier bloqueo avísenme por acá.


### [PLANTILLA de `match-my-writing-style`: `assets/FICHA-DE-VOZ.template.md`]

# Ficha de Voz del Autor (*Voice Profile*)

> **Idiomas cubiertos:** `<ES (variante: ...) / EN>` · **Muestras analizadas:** `<N muestras por canal>` · **Última actualización:** `<AAAA-MM-DD>`

## 1. Rasgos nucleares transversales (constantes del autor)
- **Grado de directitud y franqueza:** <entra directo a la petición / contextualiza 1 línea antes / tono asertivo o mitigado>
- **Cadencia y longitud de oración:** <frases cortas y cortantes / subordinadas analíticas / alternancia>
- **Puntuación y estructura visual:** <párrafos de 1–3 líneas / uso de paréntesis, dos puntos o guiones / rechazo o uso puntual de listas>
- **Preferencias explícitas declaradas por el autor:** <reglas dictadas directamente por el usuario>

## 2. Matriz de adaptación por canal y audiencia
| Canal / Audiencia | Fórmula de apertura típica | Fórmula de cierre típica | Tratamiento (`tú` / `vos` / `usted` / `ustedes` / registro EN) | Evidencia (`Sólida` / `Parcial` / `Sin muestras`) |
|---|---|---|---|---|
| **Chat interno (Slack / Teams)** | | | | |
| **Correo a equipo / pares** | | | | |
| **Correo externo (clientes / dirección)** | | | | |
| **Documentos técnicos / artículos** | | | | |

## 3. Marcadores léxicos naturales (sin datos privados)
- **Construcciones habituales que sí usa:** `<ejemplos breves anonimizados>`
- **Fórmulas corporativas que evita o suenan ajenas a su voz:** `<solo las confirmadas por contraste real o instrucción explícita>`

## 4. Límites actuales del perfil
<Canales o idiomas donde aún faltan muestras auténticas y se requiere extrapolar con cautela>.


---

## [PLAYBOOK: mitigacion-vicios-gemini]

**Cuándo activarlo:** Elimina relleno retórico, saludos/cierres rituales, énfasis vacío, tríos mecánicos, falsos contrastes y formato ornamental en textos ES/EN con linter determinista. Úsala para depurar prosa con vicios de IA o humanizar borradores (use to de-slop and clean AI writing tells).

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


### [REFERENCIA de `mitigacion-vicios-gemini`: `references/lexico-y-estructuras-antislop.md`]

# Léxico y Estructuras Antislop Bilingüe (ES / EN)

Usa esta referencia para diagnosticar patrones recurrentes de relleno generativo. **Regla contextual:** ninguna palabra está prohibida si nombra un concepto técnico literal (*«derecho fundamental»*, *«navegar en el DOM»*, *«panorama panorámico de cámara»*); elimínala cuando funcione como ornamento intercambiable sin información.

## 1. Aperturas y cierres rituales (eliminar al 100 % en prosa del asistente)
- **ES (Aperturas):** «¡Claro!», «Por supuesto», «¡Excelente pregunta!», «Entiendo perfectamente», «Con mucho gusto», «Aquí tienes una propuesta», «A continuación te presento».
- **ES (Cierres):** «Espero que esto te sea de utilidad», «¿Quieres que profundice en algún punto?», «No dudes en preguntar si necesitas algo más», «En resumen / En conclusión / En definitiva» *(cuando solo repite párrafos previos)*.
- **EN (Openers/Closers):** “Certainly!”, “Great question!”, “Let's dive right in”, “Here's a breakdown”, “I hope this helps!”, “Let me know if you'd like me to elaborate”, “In conclusion / To summarize”.

## 2. Muletillas de transición e hipérbole sin evidencia
| Fórmulas vacías (ES / EN) | Por qué degradan el texto | Qué poner en su lugar |
|---|---|---|
| «Cabe mencionar / Cabe destacar / Es importante señalar» · “It is worth noting / Notably / Importantly” | Si merece estar escrito, ya destaca por su contenido; la antesala gasta 5 palabras sin decir nada. | Borrar la antesala y empezar con el sujeto y verbo del hecho. |
| «En el mundo actual / En la era digital / En un entorno cada vez más competitivo» · “In today's fast-paced landscape / In the modern era” | Cliché temporal universal aplicable a cualquier tema desde 1995. | Eliminar por completo o citar la fecha/cambio concreto (`Desde la versión 4.2...`). |
| «Es crucial / fundamental / vital / imprescindible / sin duda» · “Crucial / pivotal / paramount / undoubtedly” | Sustituye el argumento causal por volumen retórico. | Declarar la consecuencia observable: *«Si se omite el filtro `tenant_id`, cualquier usuario autenticado lee facturas ajenas»*. |
| «Sumergirse en / navegar la complejidad / tapiz / catalizador / desbloquear / sinergia» · “Delve into / navigate the landscape / tapestry / beacon / unlock / testament to” | Metáforas desgastadas de folleto corporativo o traducción literal del inglés. | Verbos directos en español natural: *analizar, resolver, combinar, permitir, demostrar*. |

## 3. Trampas sintácticas y visuales de alta frecuencia
1. **El falso contraste dramático (`No es [solo] X, es Y` / `It's not just X — it's Y`):**
   - *Vicio:* «La observabilidad no es solo recolectar logs, es la brújula estratégica de tu arquitectura.»
   - *Limpio:* «Recolectar logs sin métricas de latencia ni trazas distribuidas impide aislar qué servicio inició la caída.»
2. **La cola de gerundio o participio moralizante (`..., consolidando / demostrando / asegurando así...` / `..., underscoring / highlighting / serving as a testament to...`):**
   - En español además suele constituir un **gerundio de posterioridad incorrecto**. Corta en el punto o usa una oración independiente si hay un segundo hecho real.
3. **La regla mecánica del tres y las listas clónicas:**
   - Agrupar adjetivos y sustantivos siempre de tres en tres (*«rápido, seguro y escalable»*, *«claridad, precisión y eficiencia»*) o redactar 6 viñetas con idéntico molde `**Sustantivo abstracto:** oración de 14 palabras`. Varía la estructura según la densidad real de cada punto.
4. **Uniformidad metronómica de frases:**
   - Si 8 oraciones seguidas tienen entre 16 y 20 palabras, el texto suena robótico aunque no contenga ninguna palabra de la tabla anterior. Alterna frases directas de 6–9 palabras con explicaciones compuestas de 22–28 palabras cuando el razonamiento lo pida.


---

## [PLAYBOOK: redaccion-ejecutiva-antislop]

**Cuándo activarlo:** Redacta, sintetiza (BLUF), expande o edita documentos ejecutivos y técnicos preservando el 100 % de cifras, atribuciones y condiciones de validez. Úsala en comunicación profesional (use for executive/professional writing); clonar voz propia va en match-my-writing-style.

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


### [PLANTILLA de `redaccion-ejecutiva-antislop`: `assets/BRIEF-EJECUTIVO.template.md`]

# Esqueletos BLUF para Comunicación Ejecutiva y Técnica

Selecciona únicamente el esqueleto que sirva al documento pedido (no fuerces secciones vacías en mensajes breves).

---

## Plantilla 1: Memorando de Decisión Ejecutiva (1 página)
**Decisión solicitada (antes de `<fecha>`):** <qué se pide aprobar/rechazar y monto/recurso implicado>.
**Recomendación sintetizada:** <opción recomendada, impacto esperado con unidad/periodo y condición principal>.

### Contexto y evidencia observada
<2–4 oraciones separando hechos medidos de proyecciones atribuidas>.

### Alternativas comparadas
| Opción | Costo / Esfuerzo | Impacto esperado | Riesgo principal y condición |
|---|---|---|---|
| **A (Recomendada):** ... | | | |
| **B (Statu quo / Alternativa):** ... | | | |

### Riesgos y plan de reversión
<Qué vigilaremos tras aprobar y cómo revertimos si no se cumple el supuesto clave>.

---

## Plantilla 2: Actualización Ejecutiva de Estado (*Status Update*)
**Estado general:** `[En plazo | En riesgo | Bloqueado]` — <1 oración con la razón exacta y si requiere intervención>.
- **Logrado y verificado en el periodo:** <entregables terminados con métrica/evidencia>.
- **Desvíos o bloqueos activos:** <causa, impacto en fecha/alcance y responsable de destrabar>.
- **Próximos hitos (siguiente ventana):** <entregable + fecha estimada>.

---

## Plantilla 3: Resumen Ejecutivo Post-Mortem (Sin culpa / *Blameless*)
**Impacto:** Entre `<hora inicio UTC>` y `<hora fin UTC>` (`<duración>`), `<% o N>` de `<operaciones/usuarios>` experimentaron `<síntoma exacto>`.
**Causa raíz y disparador:** <mecanismo técnico concreto que falló y por qué los controles existentes no lo frenaron>.
**Mitigación aplicada:** <acción que restauró el servicio>.
**Acciones correctivas comprometidas:**
| Acción verificable | Tipo (`Prevención` / `Detección` / `Mitigación`) | Rol / Propietario | Fecha objetivo |
|---|---|---|---|
| | | | |
