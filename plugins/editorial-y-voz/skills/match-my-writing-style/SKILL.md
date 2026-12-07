---
name: match-my-writing-style
description: "Redacta mensajes y textos en la voz auténtica del usuario (ES/EN) a partir de muestras autorizadas o construye y actualiza su Ficha de Voz por canal. Úsala cuando pidan escribir como el usuario o perfilar su estilo (use to match user writing style or build a voice card)."
---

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

