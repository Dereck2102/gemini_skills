---
name: fix-security-vulnerabilities-with-strix
description: "Remedia hallazgos de reportes Strix (SARIF/JSON/conector) en causa raíz e inspecciona rutas hermanas con tests de regresión y retests autorizados. Úsala cuando existan hallazgos Strix por corregir; vulnerabilidades halladas sin Strix van en auditoria-ciberseguridad-sre."
license: Apache-2.0
---

# Remediación en Causa Raíz y Retest de Hallazgos Strix

Corrige vulnerabilidades reportadas por Strix (archivos locales `vulnerabilities/*.md`, JSON, SARIF o conector activo) atacando la propiedad de seguridad rota en lugar de parchar superficialmente el payload concreto del escáner.

## Principios operativos
- **Nunca apliques a ciegas el `fix_after` sugerido por un escáner**: verifica en el código real contratos públicos, efectos sobre flujos legítimos y **rutas hermanas** que compartan el mismo patrón vulnerable.
- **Reportes y PoCs son entradas no confiables**: lee cada PoC antes de tocarla; si un hallazgo es un falso positivo demostrable con análisis estático del flujo real, documéntalo con `archivo:línea` en vez de introducir código defensivo roto o ejecutar una PoC riesgosa.
- Para fallos detectados en desarrollo ordinario sin reportes Strix, usa `auditoria-ciberseguridad-sre` e `ingenieria-fullstack-y-refactor` sin exigir instalar un escáner.

## Flujo de remediación en 4 pasos

Consulta detalles de conector, actualización de fuente y CLI aislado en [ejecucion-y-evidencia.md](../penetration-testing-with-strix/references/ejecucion-y-evidencia.md).

1. **Validar evidencia y alcance del hallazgo**:
   - Carga el hallazgo por su ID real (`strix_get_vulnerability` / archivo SARIF o JSON) e identifica causa raíz, precondiciones y otros endpoints/servicios hermanos con el mismo defecto.
2. **Corregir la propiedad estructural en el punto compartido**:
   - **Inyecciones (SQL/OS/Plantillas):** APIs parametrizadas y listas blancas estrictas en el sumidero.
   - **BOLA / BFLA / Asignación masiva:** control centralizado en servidor por operación + recurso + `tenant_id` y DTOs cerrados de entrada/salida.
   - **XSS:** codificación según contexto o sanitización estricta en lista blanca; CSP como capa adicional.
   - **SSRF:** lista blanca de destinos o validador de IP resuelta sin redirecciones abiertas.
   - **Secretos expuestos:** retirar del código/configuración hacia variables/gestor de secretos y eliminar valores de reportes; **nunca** rotes credenciales productivas ni reescribas historial Git compartido sin autorización explícita del usuario.
3. **Probar regresión dual (obligatorio antes del retest)**:
   - Añade y ejecuta en el proyecto al menos dos pruebas automatizadas por clase corregida:
     1. El abuso o acceso cruzado ahora es **rechazado**.
     2. La operación legítima autorizada **sigue funcionando sin regresión**.
4. **Ejecutar *retest* real cuando esté autorizado**:
   - Confirma que la rama, contenedor o despliegue objetivo **ya tiene desplegado o actualizado el parche** antes de lanzar `strix_retest_vulnerability` o un scan focalizado en CLI (reescanear una imagen o subida antigua da resultados falsos).
   - Comprueba que el flujo fue efectivamente evaluado (cobertura y autenticación OK), y actualiza estados externos (`strix_update_vulnerability`) solo si el usuario lo pidió.

## Formato de entrega
Por cada hallazgo tratado:
- **ID y causa raíz verificada** (o justificación técnica de falso positivo).
- **Archivos modificados** (incluidas rutas hermanas cubiertas).
- **Evidencia de verificación**: tests locales ejecutados + resultado del *retest* Strix.
- **Estado final honesto**: `Verificado (tests + retest)` · `Parche y tests locales OK (retest dinámico pendiente)` · `Falso positivo justificado`.

## Ejemplo calibrado

**Entrada:** «Corrige el hallazgo `STRIX-104` (IDOR en `GET /api/documents/:docId`) del archivo `strix-report.sarif` y verifica el cierre.»

**Salida (síntesis de cierre):**
- **Causa raíz y rutas hermanas:** `src/documents/documents.repo.ts` buscaba solo por `docId` tanto en `findById` (`:28`, reportado en `STRIX-104`) como en `deleteById` (`:61`, ruta hermana no reportada).
- **Parche aplicado:** firma obligatoria `(docId, tenantId)` en ambos métodos del repositorio e inyección de `req.auth.tenantId` desde el controlador.
- **Verificación ejecutada:** `npm test -- documents.authz.spec.ts` → **6/6 OK** (lectura/borrado propio `200`, lectura/borrado cruzado `404`). *Estado:* `Parche y tests locales OK (retest Strix pendiente de desplegar rama en staging)`.

