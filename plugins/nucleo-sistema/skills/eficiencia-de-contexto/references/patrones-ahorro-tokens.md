# Patrones de Ahorro de Tokens y Antipatrones de Saturación

## 1. Sustitución de operaciones costosas por equivalentes quirúrgicos

| Antipatrón (satura ventana y cuota) | Alternativa eficiente |
|---|---|
| Volcar un JSON o comando RPC completo sin filtrar (p. ej. `GetAllPlugins` o `npm ls` crudo). | Filtrar campos estrictamente necesarios con `jq` o un one-liner de Python antes de imprimir en `stdout`. |
| Ejecutar `pytest` o `dotnet test` con verbosidad máxima sobre toda la solución en cada edición menor. | Ejecutar primero el test focalizado del módulo cambiado con salida silenciosa (`-q` / `--no-build` cuando proceda) y correr la suite completa al cerrar el cambio. |
| Leer un archivo de 1200 líneas de principio a fin para cambiar una sola función. | Localizar el número de línea del símbolo y usar `read_file` con `StartLine` / `EndLine` (±30 líneas de contexto). |
| Hacer 6 turnos consecutivos leyendo un archivo por turno. | Emitir las 6 llamadas `read_file` independientes en paralelo dentro del mismo turno. |
| Hacer *polling* con `sleep` o consultas repetidas sobre tareas en segundo plano o subagentes. | Configurar `NotificationTimeoutSeconds` o `schedule` con `TimerCondition` y detener llamadas hasta la notificación reactiva del sistema. |

## 2. Cuándo escribir un script auxiliar en `scratch/` vs resolver directo
- **Usa comando o lectura directa** si la operación ocurre 1–2 veces y toca pocos archivos.
- **Escribe un script determinista en `scratch/`** si debes transformar, cruzar o auditar más de 10 elementos estructurados (por ejemplo, validar 30 enlaces, comparar hashes entre carpetas o extraer métricas de múltiples CSV/JSON): el script procesa megabytes fuera del LLM e imprime solo una tabla resumen de 20 líneas.

