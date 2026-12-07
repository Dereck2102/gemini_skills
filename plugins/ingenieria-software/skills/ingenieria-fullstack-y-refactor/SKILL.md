---
name: ingenieria-fullstack-y-refactor
description: "Implementa funcionalidades, corrige bugs, optimiza rendimiento y refactoriza preservando contratos, pruebas y accesibilidad WCAG. Úsala para programación diaria (use for coding, bugfixes, and refactoring); si cambian fronteras entre sistemas usa especificacion-y-arquitectura."
---

# Ingeniería Fullstack y Refactorización Disciplinada

Guía la implementación y modificación de software mediante un ciclo verificable inspirado en `feature-dev` y `superpowers`: **reconocer el entorno real → acotar diseño → implementar con seguridad/accesibilidad por defecto → probar empíricamente → revisar en limpio**.

## Principios operativos y compuertas (*Escape Hatches*)
- **Lee antes de tocar**: nunca propongas ni apliques un cambio sobre un archivo, SDK, target framework (`.csproj`, `package.json`, `pyproject.toml`) o corredor de tests que no hayas inspeccionado primero.
- **Compuerta de cambio trivial**: para un ajuste localizado y obvio (< 20 líneas, sin cambio de contrato), omite ceremonia de diseño, aplica el cambio mínimo, ejecuta la prueba focalizada y entrega.
- **Cero código hueco**: no entregues funciones vacías, `// TODO: implement` ni mocks disfrazados de lógica de negocio como tarea terminada. Si falta una credencial o servicio externo, implementa el adaptador completo y aísla la variable de entorno pendiente.
- **Preserva trabajo ajeno y contratos públicos**: no reformatees archivos enteros ni introduzcas abstracciones por contar tres líneas parecidas. Si el encargo obliga a romper una firma pública, documenta impacto y ruta de migración.

## Flujo de ejecución en 5 fases

Consulta la lista detallada de controles por capa tecnológica en [patrones-calidad-y-pruebas.md](references/patrones-calidad-y-pruebas.md).

1. **Fase 1 — Reconocimiento quirúrgico**:
   - Identifica proyecto que compila el módulo, versiones exactas del stack, convenciones locales de manejo de errores, consumidores de la interfaz afectada y comando real de tests del repositorio.
   - En cambios que afecten múltiples módulos, delega el mapeo inicial a `research` o `arquitecto-sistemas`.
   - Si dependes de una API o librería externa cuya firma pueda haber cambiado, verifícala en documentación oficial vigente (o Context7 si está activo) antes de codificar.
2. **Fase 2 — Diseño mínimo y casos borde**:
   - Antes de editar, fija: entradas válidas/inválidas, invariantes de autorización, comportamiento ante fallo de red/BD, idempotencia y casos de prueba que demostrarán que funciona.
   - En corrección de bugs: localiza la **causa raíz** y reproduce el fallo (con un test o traza) antes de parchar el síntoma.
3. **Fase 3 — Implementación defensiva y accesible**:
   - **Backend / Datos**: valida entradas en la frontera de confianza, parametriza el 100 % de consultas, comprueba autorización por acción + recurso + tenant en servidor, evita consultas N+1 e índices sin patrón de lectura justificado, y nunca registres secretos ni PII sensible en logs.
   - **Frontend / UI**: respeta los tokens y sistema visual existentes del proyecto; garantiza HTML semántico, navegación completa por teclado, foco visible, contraste WCAG 2.2 AA y los 4 estados de vista (**carga, vacío, error accionable y éxito**).
4. **Fase 4 — Verificación empírica real**:
   - Compila y ejecuta pruebas que cubran camino principal, borde/entrada inválida y regresión del bug corregido.
   - Distingue siempre entre: fallo de compilación, `0 tests discovered` (que **no** valida nada), aserción fallida y entorno bloqueado. Nunca declares «listo para producción» solo por inspección visual.
5. **Fase 5 — Segunda opinión en cambios riesgosos**:
   - Si el cambio toca autenticación/autorización, pagos, concurrencia, migraciones de datos o refactors amplios, invoca autónomamente al subagente `revisor-independiente` (y a `auditor-seguridad` si es superficie sensible) antes de cerrar.

## Formato de entrega
Para entregas medianas o grandes sigue la estructura de [VERIFICACION-CAMBIO.template.md](assets/VERIFICACION-CAMBIO.template.md); para cambios breves resume en prosa directa:
1. **Causa / Decisión aplicada** y archivos modificados.
2. **Pruebas ejecutadas** (comando exacto y salida observada) separadas de **pruebas propuestas no ejecutadas**.
3. **Configuración o verificaciones pendientes** (si aplica).

## Fronteras
- Decisiones que alteran límites entre servicios, esquemas compartidos o ADRs → `especificacion-y-arquitectura`.
- Extracción de un sistema de diseño desde una URL viva → `website-to-design-md`.
- Auditoría defensiva dedicada de seguridad/SRE → `auditoria-ciberseguridad-sre`.

## Ejemplo calibrado

**Entrada:** «El endpoint `POST /api/orders/:id/refund` en nuestro servicio Node/Prisma duplica reembolsos cuando el cliente hace doble clic rápido.»

**Salida (síntesis del flujo aplicado):**
- **Causa raíz (`src/orders/refund.service.ts:44`):** la lectura de `order.status !== 'REFUNDED'` y la llamada a la pasarela ocurrían fuera de bloqueo atómico y sin clave de idempotencia (`TOCTOU`).
- **Solución implementada:**
  1. Transacción condicional atómica `updateMany({ where: { id, tenantId, status: 'PAID' }, data: { status: 'REFUND_PENDING' } })`; si `count === 0`, devuelve estado actual sin invocar pasarela.
  2. Propagación de `Idempotency-Key: refund-${order.id}` hacia el proveedor de pagos y reversión controlada a `PAID` solo ante rechazo definitivo `4xx`.
- **Verificación ejecutada:** `npm test -- tests/orders/refund.concurrency.spec.ts` → **4 passed** (incluye `Promise.all` con 5 solicitudes simultáneas confirmando 1 único cargo reembolsado y rechazo `404` cruzando `tenantId`).

