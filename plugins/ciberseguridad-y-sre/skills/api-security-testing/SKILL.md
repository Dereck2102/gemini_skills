---
name: api-security-testing
description: "Ejecuta pruebas activas autorizadas en APIs REST, GraphQL o gRPC con Strix (BOLA/IDOR, BFLA, asignación masiva, tokens y rate limits). Úsala solo para pruebas activas de endpoints (use for active API pentesting); revisar o diseñar APIs va en auditoria-ciberseguridad-sre."
license: Apache-2.0
---

# Pruebas Activas de Seguridad en APIs (REST, GraphQL, gRPC) con Strix

Diseña y ejecuta casos verificables de seguridad activa sobre endpoints de API bajo alcance autorizado, contrastando matrices de identidad/tenant contra el comportamiento real del servidor.

## Compuerta de alcance
- Exclusiva para **pruebas activas autorizadas** sobre APIs. Para diseñar o auditar estáticamente controladores y esquemas sin tráfico de ataque, usa `auditoria-ciberseguridad-sre` e `ingenieria-fullstack-y-refactor`.
- Revisa obligatoriamente las reglas de aislamiento, credenciales e idempotencia en [penetration-testing-with-strix](../penetration-testing-with-strix/SKILL.md) y [ejecucion-y-evidencia.md](../penetration-testing-with-strix/references/ejecucion-y-evidencia.md).

## Matriz de casos verificables (referencia OWASP API Security Top 10)

1. **Extraer contrato e identidades del alcance**:
   - Localiza en el repositorio o documentación existente especificaciones OpenAPI/Swagger, esquemas GraphQL o archivos `.proto`, rutas excluidas (pagos, borrados masivos, notificaciones externas) y pares de cuentas de prueba (`Usuario A / Tenant 1` vs `Usuario B / Tenant 2` vs `Rol Básico / Rol Admin` vs `Anónimo`).
   - Pide al usuario únicamente las credenciales o límites que desbloqueen pruebas autorizadas; registra como `[pendiente por falta de identidad dual]` lo que no pueda cruzarse.

| Vector de riesgo API | Prueba verificable y criterio de interpretación |
|---|---|
| **BOLA / IDOR (Objetos y Tenants)** | Acceder, editar o borrar IDs reales del `Tenant 2` autenticándose como `Tenant 1` (y sin token). *Nota:* un `200 OK` con lista vacía `[]` no es fuga; confirma si expone o muta datos ajenos. |
| **BFLA (Funciones privilegiadas)** | Invocar rutas administrativas, exportación masiva o cambio de roles con token de usuario estándar. |
| **BOPLA / Asignación masiva** | Inyectar propiedades privilegiadas (`role`, `tenant_id`, `credits`, `verified`) en `POST/PATCH/PUT` y comprobar si persisten en lecturas posteriores. |
| **Autenticación y JWT / Sesiones** | Expiración (`exp`), audiencia/emisor (`aud`/`iss`), aceptación de tokens revocados, algoritmos débiles y reutilización de sesiones tras logout. |
| **Consumo de recursos / Rate Limits** | Paginación desbocada (`limit=1000000`) y ráfagas estrictamente dentro del techo de carga acordado en las reglas del pentest. |
| **GraphQL específico** | Autorización en cada *resolver* anidado y arista del grafo (no solo en la raíz), mutaciones por lotes (*batching/aliasing*) e introspección según política del entorno. |
| **gRPC específico** | Metadatos de identidad por llamada unaria/streaming, reflexión expuesta y soporte real de `.proto` en la versión activa de Strix. |

2. **Ejecutar y documentar evidencia limpia**:
   - Ejecuta con conector o CLI aislado respetando exclusiones y presupuestos.
   - Reporta por endpoint probado: `Método + Ruta`, `Identidad/Tenant empleado`, `Resultado esperado vs observado`, `Nivel de evidencia` (`Reproducción observada` / `PoC sin reproducir` / `Hipótesis estática`) y `Impacto`, redactando todo token o secreto.
   - Si se solicita corregir los fallos hallados, enlaza con [fix-security-vulnerabilities-with-strix](../fix-security-vulnerabilities-with-strix/SKILL.md).

## Ejemplo calibrado

**Entrada:** «Prueba con Strix si `PATCH /v1/projects/{id}` en nuestro entorno QA permite que un `member` del Tenant A modifique proyectos del Tenant B o escale su propio campo `plan_tier`.»

**Salida (estructura de caso ejecutado):**
- **Caso 1 (BOLA inter-tenant):** `PATCH /v1/projects/proj_B01` con sesión `member@tenant-a` → observado `404 Not Found` y lectura posterior con `admin@tenant-b` sin cambios (**control efectivo observado**).
- **Caso 2 (BOPLA / Asignación masiva intra-tenant):** `PATCH /v1/projects/proj_A01` con payload `{"name": "Demo", "plan_tier": "enterprise"}` como `member@tenant-a` → observado `200 OK` y persistencia confirmada en `GET /v1/projects/proj_A01` (**Vulnerabilidad Alta — Reproducción observada**; derivar remediación de DTO estricto en servidor).

