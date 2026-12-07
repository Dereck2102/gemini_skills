---
name: eficiencia-de-contexto
description: "Reduce consumo de ventana de contexto, lecturas redundantes y gasto de cuota en tareas largas o repositorios extensos sin omitir verificaciones. Úsala cuando pidan ahorrar tokens/tiempo o notes el contexto saturado (use when optimizing context or quota)."
---

# Eficiencia de Contexto y Control de Cuota

Minimiza el ruido en la ventana de contexto y el número de invocaciones de herramientas manteniendo intacta la evidencia exigida por el riesgo de la tarea.

## Principios operativos
- **Ahorrar tokens es eliminar trabajo redundante, nunca recortar verificaciones**: toda prueba, lectura de frontera o comprobación de seguridad que sostenga una conclusión sigue siendo obligatoria.
- **El contexto es un bien escaso con degradación no lineal**: volcar archivos enteros, salidas JSON sin filtrar o logs de miles de líneas deteriora la precisión del modelo y multiplica el costo de cada turno subsiguiente.
- **No inventes métricas de ahorro**: nunca declares porcentajes exactos de tokens ahorrados sin medición real del entorno.

## Flujo operativo de ahorro en 4 reglas

Consulta tácticas detalladas de filtrado CLI y delegación en [patrones-ahorro-tokens.md](references/patrones-ahorro-tokens.md).

1. **Fijar criterio de parada antes de explorar**:
   - Define exactamente qué evidencia basta para responder o editar. Detén la búsqueda apenas confirmes el contrato y sus consumidores directos.
2. **Lectura quirúrgica en embudo (Índice → Símbolo → Rango de líneas)**:
   - Localiza primero con búsqueda exacta o filtrado en consola; luego lee con `read_file` usando `StartLine` y `EndLine` sobre la función o bloque afectado en vez de cargar archivos de 800 líneas completos.
   - Agrupa todas las lecturas independientes en **un único turno paralelo** para evitar rondas secuenciales costosas.
3. **Aislar exploraciones ruidosas en subagentes**:
   - Si necesitas rastrear más de 6–8 archivos, inspeccionar logs extensos o contrastar múltiples fuentes, delega en `research` (o en el subagente de dominio correspondiente con `model: flash` cuando sea triaje) exigiendo como retorno únicamente un resumen estructurado con `ruta:línea` y hallazgo verificado.
4. **Caché de evidencia en la sesión e higiene de conversación**:
   - Registra mentalmente o en un archivo de `scratch/` los hallazgos (`archivo:línea → contrato`) para no releer el mismo archivo dos veces salvo que haya sido modificado.
   - Si la conversación acumula mucho historial resuelto y cambia de fase, recomienda al usuario ejecutar `/compact` o iniciar fase limpia apoyándose en un resumen de estado (`memoria-y-continuidad`).

## Formato de entrega
Aplica estas reglas silenciosamente durante el trabajo. Si el usuario pide explícitamente un diagnóstico o plan de optimización de flujo/cuota, entrega:
1. **Fugas de contexto detectadas** (lecturas masivas, bucles de sondeo, salidas sin filtrar, skills con descripciones sobredimensionadas).
2. **Ajustes concretos aplicados o recomendados** (comandos filtrados, división en subagentes, uso de `/compact`).

## Fronteras
- Para elegir qué familia de modelo o tier usar → `enrutamiento-de-modelos`.
- Para guardar el estado antes de compactar o cerrar un chat largo → `memoria-y-continuidad`.

## Ejemplo calibrado

**Entrada:** «Tengo un monorepo con 40 microservicios y necesito saber cuáles llaman al método deprecado `chargeLegacyCard` sin llenar el chat ni gastar toda la cuota.»

**Salida (patrón de ejecución aplicado):**
En lugar de abrir servicio por servicio en la sesión principal, se ejecuta una única búsqueda filtrada por línea exacta (o se delega en `research` con tier ligero) que devuelve exclusivamente `ruta:línea` y firma de llamada:
- `services/checkout/src/payments.ts:142` — llamada activa en flujo de reintento.
- `services/subscriptions/src/renewal.ts:88` — llamada activa en cobro recurrente.
- `services/legacy-admin/tests/mock.ts:19` — solo mock de prueba.
Después se leen en paralelo únicamente los rangos de líneas `130–160` de `payments.ts` y `75–105` de `renewal.ts` para diseñar el reemplazo.

