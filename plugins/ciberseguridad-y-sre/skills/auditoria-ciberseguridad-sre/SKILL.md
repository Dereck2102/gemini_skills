---
name: auditoria-ciberseguridad-sre
description: "Audita y endurece defensivamente controles de acceso, inyecciones, secretos, infraestructura y fiabilidad SRE (SLI/SLO, alertas, respaldos, rollback). Úsala en revisiones de seguridad/SRE (use for defensive security and SRE audits); pentests activos van en penetration-testing-with-strix."
---

# Auditoría de Ciberseguridad Defensiva e Ingeniería de Fiabilidad (SRE)

Evalúa y endurece aplicaciones, configuraciones e infraestructura combinando análisis de seguridad `source-to-sink` con garantías operativas SRE (observabilidad, presupuestos de error, respaldos restaurables y reversión segura).

## Principios operativos y compuertas
- **Defensiva y proporcional por defecto**: si el usuario entrega un fragmento de 40 líneas, audita ese contrato y declara explícitamente las dependencias externas no visibles; no impongas una plantilla burocrática de siete fases a un snippet pequeño.
- **Prohibido dar «notas globales de seguridad» inventadas**: nunca asignes puntajes arbitrarios (`78/100`) restando puntos inventados, ni declares un sistema «libre de vulnerabilidades» porque la revisión estática arrojó cero hallazgos.
- **Separar siempre Impacto × Certeza**: distingue rigurosamente entre **hallazgo confirmado en código/configuración**, **hipótesis estática** (falta ver un middleware aguas arriba) y **área no evaluada**.
- **Cero secretos en informes**: referencia únicamente el nombre de la variable/clave y `archivo:línea`, jamás el valor literal del secreto encontrado.

## Flujo de ejecución en 4 etapas

Consulta los vectores técnicos y fórmulas de SLI/SLO en [matriz-controles-owasp-sre.md](references/matriz-controles-owasp-sre.md).

1. **Delimitar superficie, activos y límites de confianza**:
   - Identifica puntos de entrada externos/internos, modelo de identidad y multi-tenancy, activos críticos (PII, credenciales, transacciones, disponibilidad) y alcance autorizado.
   - Para una segunda revisión limpia de cambios propios o PRs extensos, delega la inspección estática en el subagente `auditor-seguridad`.
2. **Auditar controles de seguridad en código e infraestructura**:
   - **Identidad y sesiones**: hashing robusto de contraseñas, validación completa de tokens (firma, algoritmo, `iss`, `aud`, `exp`), revocación y cookies (`HttpOnly`, `Secure`, `SameSite`).
   - **Autorización**: verificación en servidor por acción + ID de objeto + `tenant_id` (previniendo BOLA/IDOR, BFLA y asignación masiva).
   - **Inyecciones y transporte**: separación estricta de datos e instrucciones (SQL parametrizado, codificación contextual XSS, listas blancas SSRF, bloqueo de *path traversal* y deserialización insegura); TLS, CORS (sin tratarlo jamás como sustituto de autenticación), CSP/HSTS contextualizados y mínimo privilegio en contenedores/IAM.
3. **Auditar fiabilidad SRE, observabilidad y recuperación**:
   - **SLI / SLO**: define numerador (eventos buenos), denominador (eventos válidos elegibles) y ventana temporal antes de juzgar cumplimiento; nunca inventes históricos de disponibilidad.
   - **Alertas y resiliencia**: vincula alertas a síntomas con impacto en usuario (tasa de quema de *error budget*, saturación, latencia p99) evitando alertas ruidosas sin acción clara; verifica timeouts, *circuit breakers*/reintentos con jitter y degradación elegante.
   - **Respaldos y despliegue**: un backup sin prueba periódica de restauración documentada figura como **recuperación no verificada**. Todo cambio riesgoso en producción exige criterio de éxito y procedimiento probado de *rollback*.
4. **Proponer remediación verificable en ambos sentidos**:
   - Cada parche debe especificar **dos comprobaciones**: (a) que la operación legítima sigue funcionando y (b) que el intento no autorizado o malicioso falla de forma segura, revisando además rutas hermanas con el mismo patrón.

## Formato de entrega
Usa [INFORME-AUDITORIA-SRE.template.md](assets/INFORME-AUDITORIA-SRE.template.md) para auditorías de uno o varios componentes. En consultas puntuales, entrega directamente los hallazgos priorizados y la remediación aplicable.

## Fronteras
- Mapeo formal de controles contra normas ISO 27001, NIST, COBIT o ITIL → `cumplimiento-iso-itil-cobit-nist`.
- Auditoría especializada de reglas Cloud Firestore / Storage → `firebase-security-rules-auditor` / subagente `firestore-rules-author` (si el plugin oficial de Firebase está instalado; de lo contrario audítalas con esta skill).
- Pruebas activas autorizadas de explotación o escaneo con Strix → `penetration-testing-with-strix` / `api-security-testing`.

## Ejemplo calibrado

**Entrada:** «En las últimas 24 h nuestro gateway registró 50 000 peticiones totales: 48 900 respuestas `2xx`, 600 respuestas `400/404` de clientes y 500 respuestas `502/504`. ¿Cumplimos el SLO y qué debemos corregir?»

**Salida:**
- **Cálculo del SLI observado (24 h):** excluyendo o definiendo explícitamente los `4xx` de cliente inválido según contrato, sobre peticiones elegibles atendidas por el servidor ($48\,900 / (48\,900 + 500) = 48\,900 / 49\,400$) la disponibilidad exitosa observada es del **98.99 %** (o **97.80 %** si el denominador acordado son las 50 000 peticiones brutas).
- **Dictamen de cumplimiento:** **pendiente del objetivo SLO y ventana contractual** (p. ej., a volumen constante de 49 400 peticiones elegibles/día —1 482 000/mes—, un SLO mensual de 99.9 % admite ~1 482 fallos en 30 días; 500 fallos `502/504` en 24 h consumen el **33.7 %** del presupuesto mensual en un solo día y a ese ritmo lo agotarían en ~3 días).
- **Acción SRE inmediata:** correlacionar los 500 errores `502/504` por upstream, despliegue reciente y saturación de pool/timeouts antes de tocar umbrales de alerta.

