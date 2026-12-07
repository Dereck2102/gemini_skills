---
name: planificacion-y-ejecucion
description: "Estructura planes de proyecto con hitos verificables, dependencias, riesgos, contingencias y rollback, separando plan propuesto de estado ejecutado. Úsala al planificar proyectos o entregas (use for project planning); diseño técnico entre sistemas va en especificacion-y-arquitectura."
---

# Planificación Operativa de Proyectos y Gestión de Ejecución

Convierte objetivos complejos o ambiguos en hojas de ruta ejecutables con hitos inspeccionables, ruta crítica, criterios de aceptación objetivos, gestión de riesgos y puntos explícitos de reversión, sin inventar capacidad, fechas comprometidas ni responsables ficticios.

## Principios operativos y compuertas
- **Un plan propuesto jamás es trabajo realizado**: etiqueta cada hito con estado real (`Propuesto`, `Autorizado / En curso`, `Bloqueado`, `Verificado con evidencia`).
- **Prohibido fabricar compromisos**: si faltan equipo, velocidad o presupuesto, asigna **roles funcionales por cubrir** (`[Rol: DBA / SRE]`) y expresa duraciones como **rangos condicionados a supuestos explícitos** (nunca fechas fijas como si fueran compromisos firmados).
- **Compuerta de micro-tarea**: si el encargo tiene <= 3 pasos lineales inmediatos, ejecútalos o lístalos en 4 líneas sin desplegar matrices pesadas de gestión de proyectos.
- **Desbloqueo primero (*Risk-First Ordering*)**: coloca en el Hito 1 la prueba o validación que reduce la mayor incertidumbre técnica/operativa antes de invertir esfuerzo en tareas aguas abajo.

## Flujo de planificación en 4 fases

1. **Acotar contrato del proyecto, restricciones y exclusiones**:
   - Define objetivo medible, entregables concretos, qué queda explícitamente **fuera de alcance**, recursos/accesos reales hoy y condición que demuestra que el proyecto terminó.
2. **Descomponer en hitos con entregables observables y ruta crítica**:
   - Todo hito debe producir un **artefacto o estado que un tercero pueda verificar** (un backup restaurado en staging, un endpoint pasando contrato OpenAPI, un piloto con 50 usuarios), nunca actividades difusas como «avanzar desarrollo al 60 %».
   - Declara dependencias duras (`Hito 3 requiere cierre de Hito 1`) e identifica qué líneas de trabajo independientes pueden arrancar **en paralelo hoy mismo** aunque exista una decisión bloqueada en otra rama.
3. **Modelar incertidumbre, riesgos y puntos de reversión (*Rollback Gates*)**:
   - Antes de cada transición irreversible o costosa (corte de DNS, migración de datos, lanzamiento externo), inserta una **compuerta de pre-vuelo** y un **procedimiento concreto de vuelta atrás** con su señal disparadora.
   - Si hay dilemas estratégicos entre dos caminos de ejecución, apoya el análisis con `get-more-perspectives` o el subagente `panel-estrategico`.
4. **Cerrar con las próximas acciones inmediatas**:
   - Termina con las 1–3 acciones concretas que desbloquean la ruta crítica (acción + entregable esperado + decisión/insumo requerido del usuario).

## Formato de entrega
Usa [PLAN-EJECUCION.template.md](assets/PLAN-EJECUCION.template.md) para proyectos multi-fase; si ya estás ejecutando dentro de la sesión activa de Antigravity, sincroniza además los pasos vivos con la herramienta `update_steps`.

## Fronteras
- Decisiones de diseño de componentes de software, contratos API o modelos de datos → `especificacion-y-arquitectura`.
- Persistencia del estado de un proyecto al cerrar o cambiar de conversación → `memoria-y-continuidad`.

## Ejemplo calibrado

**Entrada:** «Planifica la migración de nuestro servidor PostgreSQL productivo a una nueva instancia gestionada. Existe un dump nocturno automático, pero nadie ha probado restaurarlo nunca y aún no tenemos ventana de mantenimiento aprobada.»

**Salida (secuencia priorizada por reducción de riesgo):**
1. **Hito 1 — Ensayo de restauración y medición real (`Propuesto · Ruta crítica · Paralelizable ya`):** restaurar el último dump nocturno en una instancia aislada de ensayo, ejecutar comprobaciones de integridad (`COUNT`/sumas de control en tablas críticas + migraciones pendientes) y cronometrar duración real. *Criterio de aceptación:* aplicación de staging levanta contra la copia restaurada y pasa flujos críticos de lectura/escritura.
2. **Hito 2 — Inventario de consumidores y estrategia de corte (`Propuesto · En paralelo a H1`):** listar todos los servicios, jobs cron y credenciales que conectan a la BD actual, y elegir mecanismo de corte (ventana breve en modo solo lectura vs replicación lógica CDC si el tiempo medido en H1 excede la ventana tolerable).
3. **Hito 3 — Ventana de corte con compuerta de rollback (`Bloqueado por H1 + aprobación de ventana`):** activar modo solo lectura en origen → sincronización final y validación de paridad → cambio de endpoint de conexión → humo funcional de 15 min. *Disparador de rollback:* si falla paridad o cualquier ruta crítica en los primeros 15 min, mantener origen intacto como maestro, revertir cadena de conexión y reabrir tráfico en origen.

