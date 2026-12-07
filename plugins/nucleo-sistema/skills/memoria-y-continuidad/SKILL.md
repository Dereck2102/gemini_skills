---
name: memoria-y-continuidad
description: "Estructura, recupera y actualiza contexto persistente entre sesiones (decisiones, estado, bloqueos y traspasos) sin arrastrar transcripciones. Úsala cuando pidan retomar otro chat, guardar progreso o crear un handoff (use for session handoffs and state)."
---

# Memoria Operativa y Continuidad entre Sesiones

Garantiza que un proyecto pueda pausarse, compactarse o retomarse en otra conversación sin perder decisiones arquitectónicas, restricciones ni verificaciones pendientes, y sin inventar memoria mágica entre hilos.

## Principios operativos
- **Solo persiste lo escrito y verificado en disco o recuperado por herramienta real**: recordar algo dentro del turno actual no lo transfiere automáticamente a futuros chats.
- **Separación estricta por vida útil del dato**:
  - **Invariantes y convenciones estables del repositorio** → `AGENTS.md` (solo si el usuario autoriza tocar reglas del proyecto; conciso y < 24 KB).
  - **Estado evolutivo de una iniciativa o traspaso** → documento explícito de traspaso (`HANDOFF.md`, `STATE.md` o ruta acordada) basado en [HANDOFF.template.md](assets/HANDOFF.template.md).
- **Sustituir en vez de acumular**: al actualizar un documento de estado existente, léelo primero, reemplaza lo obsoleto y conserva únicamente decisiones vigentes y evidencia verificada. Nunca apiles transcripciones crudas.

## Flujo de ejecución

### Ruta A: Conservar estado / Preparar traspaso (`Handoff`)
1. **Auditar el estado real antes de escribir**:
   - Separa con exactitud qué cambios están **aplicados y probados**, cuáles están **escritos pero sin verificar** y cuáles quedan **pendientes**.
2. **Redactar el artefacto de continuidad**:
   - Usa la estructura de [HANDOFF.template.md](assets/HANDOFF.template.md).
   - Incluye siempre rutas exactas de archivos clave, decisiones tomadas con su razón (para que la siguiente sesión no las revierta por desconocimiento) y el **comando o paso exacto** con el que debe arrancar el próximo turno.
   - Excluye cualquier secreto, token, credencial o dato personal sensible.
3. **Confirmar persistencia y modo de reanudación**:
   - Verifica que el archivo quedó escrito e indica al usuario su ruta exacta y el prompt mínimo para retomarlo en un chat limpio (por ejemplo: `Lee HANDOFF.md y continúa desde el paso siguiente`).

### Ruta B: Recuperar contexto de trabajo previo
1. **Inspeccionar primero artefactos locales de estado**:
   - Revisa `AGENTS.md`, `HANDOFF.md` / `STATE.md` y `git status` / `git log -n 5` para contrastar si el documento de estado sigue alineado con el código real (el código actual manda sobre un resumen desactualizado).
2. **Consulta selectiva de otras conversaciones (solo si se solicita y hay herramienta disponible)**:
   - Si el usuario pide traer contexto de otro chat, usa únicamente las capacidades documentadas del entorno (como la skill `conversations` si aplica) leyendo el mínimo de turnos pertinentes, sin explorar conversaciones ajenas. Si hay ambigüedad entre varios hilos posibles, pide el ID o título antes de asumir.

## Formato de entrega
- Ruta del archivo creado o actualizado.
- Resumen ejecutivo en 4 líneas: **Estado verificado**, **Decisiones fijadas**, **Pendientes/Bloqueos** y **Prompt exacto de reanudación**.

## Fronteras
- Para gestionar programáticamente metadatos de conversaciones de Antigravity (listar, renombrar, archivar) → skill integrada `conversations`.
- Para decidir cuándo compactar una sesión activa → `eficiencia-de-contexto`.

## Ejemplo calibrado

**Entrada:** «Se está alargando mucho este chat. Guarda un traspaso limpio en `docs/HANDOFF-auth.md` para seguir mañana con la migración de JWT a sesiones opacas.»

**Salida tras escribir `docs/HANDOFF-auth.md`:**
Archivo actualizado en `docs/HANDOFF-auth.md`.
- **Estado verificado:** Esquema SQL `user_sessions` creado y probado (`pytest tests/auth/test_store.py` → 6/6 OK). Middleware de emisión activo en login.
- **Decisiones fijadas:** Cookie `HttpOnly; Secure; SameSite=Lax` con TTL deslizante de 7 días; coexistencia dual con JWT de lectura durante 14 días para no desconectar clientes móviles activos.
- **Pendiente:** Revocación en cambio de contraseña (`src/auth/password_reset.py`) y retiro del validador JWT tras ventana dual.
- **Cómo retomar mañana:** Abre sesión nueva y envía: `Lee docs/HANDOFF-auth.md, verifica git status y ejecuta el paso 1 pendiente en src/auth/password_reset.py.`

