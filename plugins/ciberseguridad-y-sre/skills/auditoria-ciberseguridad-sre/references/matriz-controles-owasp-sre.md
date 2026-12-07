# Matriz Práctica de Controles Defensivos (OWASP) y Fiabilidad (SRE)

## 1. Mapa rápido `Source → Control Exacto → Sink`

| Clase de riesgo | Control obligatorio en el punto exacto | Falsa defensa habitual (insuficiente por sí sola) |
|---|---|---|
| **SQL / NoSQL Injection** | Consultas parametrizadas / *prepared statements* y listas blancas estrictas para identificadores dinámicos (`ORDER BY` columna). | Escapar comillas a mano o validar longitud/regex en el frontend. |
| **BOLA / IDOR / Multi-tenant** | Predicado `WHERE id = :id AND tenant_id = :session_tenant_id` (o política RLS) en servidor sobre cada operación CRUD. | Usar UUIDs difíciles de adivinar u ocultar el botón en la interfaz. |
| **Asignación masiva (BOPLA)** | DTOs de entrada explícitos por rol y operación (permitir solo campos editables; bloquear `role`, `tenantId`, `balance`, `isVerified`). | Pasar `req.body` directo a `Model.update()` o `Object.assign()`. |
| **XSS (DOM / Reflejado / Almacenado)** | Auto-escape contextual del motor de vistas; para HTML rico obligatorio, sanitizador estricto en lista blanca (DOMPurify) + CSP sin `unsafe-inline`. | Filtrar la cadena `<script>` mediante expresiones regulares. |
| **SSRF** | Lista blanca de hosts/esquemas permitidos; si acepta URLs arbitrarias, resolver DNS una sola vez, bloquear rangos privados/link-local (`169.254.169.254`, RFC1918, IPv6 local) y desactivar redirecciones abiertas. | Comprobar únicamente `url.startsWith('https://')` antes de seguir redirecciones `302`. |
| **Path Traversal / Archivos** | Generar nombres internos aleatorios o resolver `realpath` verificando que el prefijo canónico permanezca estrictamente dentro del directorio base autorizado. | Reemplazar `../` una sola vez (`....//` evade el filtro simple). |

## 2. Definición verificable de SLIs, SLOs y Respaldos en SRE
- **Estructura obligatoria de un SLI:**
  $$\text{SLI} = \frac{\text{Eventos válidos que cumplen el criterio de éxito (p. ej. HTTP < 500 y latencia < 400 ms)}}{\text{Total de eventos válidos elegibles en la ventana de medición}} \times 100$$
- **Tres reglas de alertas accionables:**
  1. Alertar por **tasa de consumo de presupuesto de error (*burn rate*)** en ventanas múltiples (rápida + lenta), no por picos instantáneos de CPU sin impacto en usuarios.
  2. Toda alerta que despierta a guardia debe enlazar a una acción concreta (mitigación / rollback / escalado).
  3. Reintentos (*retries*) siempre con **límite máximo, *exponential backoff + jitter* y presupuesto global** para no provocar tormentas de reintentos sobre un servicio degradado.

