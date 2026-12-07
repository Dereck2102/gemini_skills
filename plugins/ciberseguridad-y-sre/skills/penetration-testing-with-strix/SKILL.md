---
name: penetration-testing-with-strix
description: "Coordina pentests activos autorizados con Strix (conector o CLI aislado) sobre aplicaciones, repositorios o infraestructura con control estricto de alcance y evidencia. Úsala solo ante pedidos explícitos de pentest activo con Strix; revisión defensiva va en auditoria-ciberseguridad-sre."
license: Apache-2.0
---

# Pentesting Activo Autorizado con Strix

Coordina pruebas activas de seguridad con Strix respetando de forma estricta los límites de autorización, aislamiento de datos, presupuesto de escaneo y trazabilidad probatoria.

## Compuerta de autorización (obligatoria)
- **Una solicitud ordinaria de «revisa la seguridad del código» jamás habilita un pentest activo ni la subida de código a un servicio remoto**: para revisiones defensivas usa `auditoria-ciberseguridad-sre` (y el subagente `auditor-seguridad`).
- Si el usuario pide explícitamente un pentest activo pero aún faltan objetivos, entorno o exclusiones críticas, **no dispares tráfico activo**: prepara el plan de alcance exacto, adelanta el reconocimiento pasivo local si procede y solicita únicamente la confirmación del alcance faltante.

## Enrutamiento dentro de la familia Strix
- Pruebas activas focalizadas en endpoints REST, GraphQL o gRPC → [api-security-testing](../api-security-testing/SKILL.md).
- Análisis de repositorios o pull requests con motor Strix → [find-security-vulnerabilities-in-code](../find-security-vulnerabilities-in-code/SKILL.md).
- Remediación y *retest* de reportes Strix ya existentes → [fix-security-vulnerabilities-with-strix](../fix-security-vulnerabilities-with-strix/SKILL.md).
- Pentest integral o multi-superficie → sigue el flujo de abajo.

## Flujo operativo en 4 pasos

Lee las reglas técnicas de conector MCP frente a CLI en [ejecucion-y-evidencia.md](references/ejecucion-y-evidencia.md) antes de invocar cualquier comando o herramienta.

1. **Fijar contrato de alcance (*Rules of Engagement*)**:
   - Documenta: dominios/IPs/rutas incluidas, **rutas y efectos excluidos** (cobros reales, envíos masivos de correo/SMS, borrados destructivos, endpoints de administración críticos), entorno (`staging` / copia local aislada), cuentas/tenants de prueba y techo de carga/presupuesto.
   - Nunca extiendas el permiso a subdominios, terceros o tenants ajenos solo porque aparezcan enlazados o compartan credenciales.
2. **Seleccionar canal de ejecución seguro**:
   - Descubre qué herramientas del conector Strix o binario CLI existen realmente en la sesión actual; prefiere el conector si ya está autenticado salvo que el usuario pida CLI explícitamente.
   - Nunca subas un repositorio local a un servicio en la nube en silencio cuando el usuario pidió una corrida local. En CLI, monta siempre una **copia aislada** del directorio objetivo.
   - Transporta tokens y credenciales exclusivamente por mecanismos protegidos, nunca en texto plano de comandos, logs, commits ni informes.
3. **Ejecutar de forma acotada y clasificar evidencia**:
   - Conserva el `scan_id` / ruta de corrida y evita reintentar a ciegas creaciones con estado ambiguo (consulta estado primero).
   - Clasifica cada hallazgo con rigor en uno de tres niveles:
     1. **`Reproducción observada`** (verificada en el entorno autorizado, con traza sanitizada sin secretos).
     2. **`PoC aportada sin reproducción local`** (reportada por el motor pero no reejecutada por límite de alcance o seguridad).
     3. **`Hipótesis estática`** (flujo en código pendiente de validación dinámica).
4. **Cerrar con cobertura real y ruta de remediación**:
   - Registra rutas probadas, fallos de autenticación, timeouts o límites de presupuesto que hayan reducido la cobertura (un `0 findings` o `exit 0` nunca certifica ausencia de vulnerabilidades).

## Formato de entrega
1. **Alcance ejecutado, canal utilizado (`scan_id` / CLI) y cobertura efectiva** (incluidos bloqueos o exclusiones).
2. **Hallazgos priorizados** por impacto × nivel de evidencia (sin secretos).
3. **Plan de remediación y verificación** (enlazando con `fix-security-vulnerabilities-with-strix` si se autoriza corregir).

## Ejemplo calibrado

**Entrada:** «Corre un pentest con Strix contra nuestro entorno `https://staging.miapp.internal` usando las cuentas de prueba Tenant-A y Tenant-B, excluyendo `/api/billing/charge`.»

**Salida (estructura de ejecución controlada):**
- **Pre-vuelo de alcance:** objetivo único `staging.miapp.internal`; exclusión dura `/api/billing/charge` y webhooks externos; aislamiento multi-tenant entre `Tenant-A` y `Tenant-B`; verificación previa de disponibilidad del conector/CLI Strix en la sesión.
- **Reporte tras ejecución:** tabla de cobertura (`rutas autenticadas evaluadas`, `exclusiones respetadas`, `errores de sesión`) + hallazgos separados en `[Reproducción observada]` vs `[Hipótesis estática]`, con pasos sanitizados y sin volcar tokens `Bearer` en el documento.

