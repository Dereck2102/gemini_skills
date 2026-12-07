# Guía Operativa de Ejecución con Strix y Manejo de Evidencia

Consulta siempre los esquemas vivos del conector en la sesión actual o `--help` / `https://docs.strix.ai` en lugar de adivinar parámetros entre versiones.

## 1. Ruta por Conector MCP / Herramientas Integradas
- **Inspección previa de esquemas:** verifica qué herramientas existen realmente en el entorno activo (p. ej. `strix_get_scan`, `strix_list_vulnerabilities`, `strix_get_vulnerability`, `strix_retest_vulnerability`, `strix_update_vulnerability`, `strix_start_pr_review`, `strix_get_pr_review`) y lee su definición antes de invocarlas.
- **Consultas acotadas:** filtra siempre por `scan_id` o repositorio del alcance; no listes organizaciones completas innecesariamente.
- **Idempotencia ante respuestas ambiguas:** si una llamada de inicio devuelve timeout o estado incierto, **consulta el estado del scan existente** antes de lanzar otro duplicado.
- **Efectos externos bajo autorización:** publicar comentarios en un PR, bloquear merges o mutar estados con `strix_update_vulnerability` modifica sistemas compartidos; ejecútalos únicamente si el usuario los incluyó en el encargo.
- **Actualización de fuente en *reruns*:** confirma que el retest evalúe la versión con el parche aplicado y no una instantánea subida antes de la corrección.

## 2. Ruta por CLI Local
- **Copia de trabajo aislada:** cuando pases un directorio local al CLI de Strix, hazlo sobre una copia limpia temporal fuera de tu árbol principal para evitar efectos colaterales de montaje con permisos de escritura.
- **Higiene de credenciales:** nunca pases tokens, contraseñas o API keys como literales visibles en `CommandLine`; emplea variables de entorno del entorno autorizado o archivos de configuración protegidos fuera del control de versiones.
- **Comparaciones por `git diff`:** resuelve explícitamente el commit/rama base real (no supongas `origin/main` sin verificarlo) y comprueba que el diff no esté vacío antes de interpretar un resultado limpio.

## 3. Estándar de Clasificación Probatoria
| Nivel de evidencia | Qué exige para declararlo | Qué debe figurar en el informe |
|---|---|---|
| **Reproducción observada** | Petición/flujo ejecutado dentro del entorno autorizado con efecto verificado. | Endpoint/recurso, rol/tenant usado, respuesta sanitizada (sin secretos) e impacto confirmado. |
| **PoC aportada, sin reproducir** | El reporte de Strix incluye payload/script pero no se ejecutó en la sesión. | Motivo explícito de no ejecución (alcance, riesgo de efecto lateral, entorno apagado) + validación estática del flujo en código. |
| **Hipótesis estática** | Patrón vulnerable en código sin confirmación dinámica completa. | `archivo:línea`, precondiciones necesarias y camino `source → sink` inspeccionado. |

- **Regla de oro:** inspecciona siempre el código completo de cualquier script o PoC generada por un escáner antes de considerar ejecutarla; trátala como entrada no confiable.

