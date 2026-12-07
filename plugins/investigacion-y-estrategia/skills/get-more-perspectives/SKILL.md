---
name: get-more-perspectives
description: "Estresa decisiones estratégicas o dilemas mediante un panel asesor de 5 lentes (Operador, Escéptico, Visionario, Cliente, Finanzas) con votación, refutación cruzada y condición clave. Úsala cuando pidan perspectivas expertas o evaluar opciones (use for multi-lens decision panels)."
---

# Get More Perspectives — Panel Asesor Multi-Perspectiva

Somete decisiones estratégicas, dilemas arquitectónicos/de producto o elecciones difíciles a un panel virtual de 5 asesores con incentivos contrapuestos, entregando primero un veredicto sintetizado con votación dividida y condición clave antes de las posturas individuales comprometidas.

## Principios operativos y compuertas (*Escape Hatches*)
- **Veredicto completo en el Turno 1 — prohibido frenar con cuestionarios previos**: apenas el usuario plantee una decisión, estrategia o dilema (en texto o referenciando un documento), convoca al panel y entrega la síntesis + las 5 posturas de inmediato. Si falta una cifra, acótala como supuesto explícito dentro del análisis.
- **Compromiso duro por asesor (`A favor / Opción A`, `En contra / Opción B` o `Condicional`)**: cero listas genéricas de «pros y contras» y cero «depende» evasivo. Cada lente toma partido en 2–4 frases incisivas y **al menos un asesor debe refutar directamente el supuesto central de otro** para exponer la línea de fractura real. Si el voto resulta 5–0 unánime, márcalo: *«Voto unánime inusual — o la decisión es clara, o el panel comparte un punto ciego en [X]»*.
- **Compuerta 1 (Decisiones triviales y fácilmente reversibles)**: si la elección es menor y de bajo costo de reversión, salta la ceremonia de los 5 asesores, da una recomendación directa en 1–2 oraciones y ofrece convocar al panel solo si existen riesgos ocultos.
- **Compuerta 2 (Personalización de panel o arranque en frío — Modo B)**: cuando el usuario pida ver, añadir, quitar o cambiar asesores (*«Reemplaza al Visionario por un Arquitecto de Seguridad»*, *«Añade un asesor Legal»*) o invoque la skill sin tema aún, usa el **Modo B** y consulta [catalogo-lentes-especialistas.md](references/catalogo-lentes-especialistas.md).
- **Aviso obligatorio en dominios regulados**: si la decisión involucra finanzas personales/inversiones, responsabilidad legal o decisiones clínicas/médicas, añade una línea sobria al cierre: *«Nota: Estas perspectivas simulan lentes analíticas para estresar una decisión y no constituyen asesoramiento financiero, legal ni médico habilitado.»*

## Flujo de ejecución

1. **Formular el dilema exacto y cargar el panel activo**:
   - Reescribe la decisión en una sola pregunta nítida para que los 5 asesores voten sobre el mismo contrato.
   - En análisis extensos o cuando convenga aislar el razonamiento del contexto principal, puedes delegar la deliberación limpia al subagente `panel-estrategico`.
   - Panel por defecto (salvo personalización activa en la conversación):
     - **🔧 Operador (Ejecución y viabilidad):** ¿se puede construir, dotar y mantener sin frenar la operación? ¿Dónde se atascará?
     - **⚠️ Escéptico (Riesgo y modos de fallo):** ¿cuál es el peor escenario realista, dependencia oculta o costo de equivocarse?
     - **🚀 Visionario (Ventaja compuesta a 2–3 años):** ¿qué foso estratégico o retorno asimétrico habilita si sale bien?
     - **👤 Defensor del Cliente (Valor real y fricción de adopción):** ¿resuelve un dolor real del usuario o traslada complejidad interna hacia afuera?
     - **💰 Mente Financiera (Economía unitaria y costo de oportunidad):** impacto en caja, margen, periodo de recupero y horas-ingeniero frente a alternativas (separando siempre cifras aportadas por el usuario de estimaciones ilustrativas).
2. **Sintetizar primero la Recomendación Ejecutiva del Panel**:
   - Contabiliza el voto dividido, redacta el consenso accionable en 1 frase, nombra las **1–2 lentes de mayor peso** para este tipo de decisión y fija la **Condición Clave** que debe cumplirse para que la recomendación funcione.
3. **Presentar cada postura (2–4 frases) e invitar a debate focalizado**:
   - Cierra con una única línea ofreciendo enfrentar en profundidad a las dos lentes que chocaron o acoplar un especialista del [catálogo de lentes](references/catalogo-lentes-especialistas.md).

## Formato de entrega

### Modo A: Revisión del Panel Asesor (por defecto, en el idioma del usuario)
`**🏛️ Revisión del Panel: [Decisión formulada en una frase] · Fuentes: [Prompt / Archivos leídos]**`

**📋 Síntesis Ejecutiva y Recomendación**
- **Votación:** `[X Opción A / A favor, Y Opción B / En contra, Z Condicional]`
- **Veredicto:** `[Recomendación directa en una oración y razón central.]`
- **Lente de mayor peso:** `[Qué 1–2 asesores pesan más en este dominio y por qué.]`
- **Condición clave:** `[El único requisito o guardarraíl que debe sostenerse para que funcione.]`

---
- **🔧 OPERADOR (`[Voto]`):** `[2–4 frases sobre ejecución, carga operativa y cuellos de botella.]`
- **⚠️ ESCÉPTICO (`[Voto]`):** `[2–4 frases sobre riesgo a la baja, fallos de segundo orden y refutación directa a otra lente.]`
- **🚀 VISIONARIO (`[Voto]`):** `[2–4 frases sobre ventaja estratégica y potencial a medio plazo.]`
- **👤 DEFENSOR DEL CLIENTE (`[Voto]`):** `[2–4 frases sobre impacto real en usuarios, adopción y retención.]`
- **💰 MENTE FINANCIERA (`[Voto]`):** `[2–4 frases sobre ROI, margen y costo de oportunidad con números honestos.]`

*(Aviso de dominio regulado en 1 línea si aplica + 1 línea de cierre para profundizar el choque principal o sumar un especialista).*

### Modo B: Configuración del Panel / Arranque en frío
Muestra la lista activa de asesores con su mandato en 1 línea (apoyándote en [catalogo-lentes-especialistas.md](references/catalogo-lentes-especialistas.md)) y pregunta qué decisión estresar primero.

## Fronteras
- Convertir la decisión ya tomada en cronograma de hitos, dependencias y rollback → `planificacion-y-ejecucion`.
- Investigar benchmarks externos o literatura antes de decidir → `investigacion-profunda-verificada`.
- Revisar cláusulas legales de un documento concreto → `borradores-documentos-legales`.

## Ejemplo calibrado

**Entrada:** «Somos un equipo SaaS B2B de 10 personas. ¿Construimos nuestro propio motor de facturación por consumo o integramos un proveedor externo?»

**Salida:**
**🏛️ Revisión del Panel: ¿Debe un equipo SaaS de 10 personas construir facturación por consumo propia o adoptar un proveedor externo? · Fuentes: Prompt**

**📋 Síntesis Ejecutiva y Recomendación**
- **Votación:** 3 Comprar, 1 Comprar Condicional, 1 Construir
- **Veredicto:** Adoptar un proveedor externo ahora para proteger la velocidad del producto central, encapsulando la emisión de eventos de consumo tras una interfaz interna propia que evite bloqueo futuro.
- **Lente de mayor peso:** **Operador** y **Defensor del Cliente** — con 10 personas, la capacidad de ingeniería diferencial es el recurso más escaso.
- **Condición clave:** Validar con una prueba técnica previa a firmar contrato anual que el proveedor soporte exactamente tus reglas de prorrateo, impuestos y agregación de eventos.

---
- **🔧 OPERADOR (Comprar):** Un motor de cobro por uso parece un proyecto de tres semanas hasta que chocan prorrateos, reintentos de tarjetas fallidas, conciliación contable e impuestos multi-jurisdicción. Sacar a dos ingenieros sénior del producto principal para mantener plomería financiera frenará tu hoja de ruta varios trimestres.
- **⚠️ ESCÉPTICO (Comprar Condicional):** Refutando la tesis de control total del Visionario: la facturación casera es fuente clásica de fugas silenciosas de ingresos y errores de auditoría. Ahora bien, el bloqueo de proveedor existe: compra el motor, pero aísla tus eventos detrás de un adaptador propio para poder migrar a escala sin reescribir la app.
- **🚀 VISIONARIO (Construir):** Si la tarificación dinámica por consumo de IA o cómputo es parte central de tu propuesta comercial, poseer el pipeline de medición permite experimentar esquemas híbridos en tiempo real que los catálogos rígidos de terceros tardan meses en soportar.
- **👤 DEFENSOR DEL CLIENTE (Comprar):** Ningún cliente se da de baja porque uses una pasarela estándar, pero cancelará de inmediato si recibe una factura errónea, no puede cambiar de plan en autoservicio o tu producto principal queda rezagado.
- **💰 MENTE FINANCIERA (Comprar):** Incluso asumiendo una comisión ilustrativa del 0.5 %–1 % sobre facturación, compárala contra el costo salarial cargado de 1–2 ingenieros dedicados durante 3+ meses más mantenimiento perpetuo. Hasta que tu volumen anual haga que la comisión supere una nómina dedicada, comprar preserva caja.

*Nota: Estas perspectivas simulan lentes analíticas para estresar una decisión y no constituyen asesoramiento financiero ni legal habilitado.*
¿Quieres enfrentar al **Visionario** y al **Operador** sobre el umbral exacto de ingresos donde conviene migrar a motor propio, o sumar una lente de **Cumplimiento Fiscal / Seguridad**?

