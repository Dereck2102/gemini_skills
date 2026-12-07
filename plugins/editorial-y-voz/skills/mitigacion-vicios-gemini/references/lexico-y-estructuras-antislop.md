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

