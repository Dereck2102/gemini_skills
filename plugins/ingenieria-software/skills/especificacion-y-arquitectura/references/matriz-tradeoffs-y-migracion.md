# Matriz de Trade-offs Arquitectónicos y Patrones de Migración

## 1. Decisiones recurrentes y sus costes reales

| Decisión | Cuándo elegir Opción Simple | Cuándo escalar a Opción Distribuida / Asíncrona | Coste oculto que debes declarar |
|---|---|---|---|
| **Monolito modular vs Microservicios** | Equipo pequeño/mediano, dominio aún evolucionando, necesidad de transacciones ACID simples. | Límites de dominio estables, requisitos de escalado/despliegue o aislamiento regulatorio radicalmente distintos por módulo. | Transacciones distribuidas (Sagas), latencia de red, versionado de contratos, observabilidad distribuida y cascadas de fallos. |
| **Cola en BD (`FOR UPDATE SKIP LOCKED`) vs Broker dedicado (Kafka/RabbitMQ/SQS)** | Miles de trabajos por minuto o menos, donde la atomicidad transaccional entre negocio y encolado evita el problema de doble escritura. | Alto caudal sostenido, múltiples consumidores independientes (*fan-out*) o retención/reproducción de flujos (*replay*). | Sin patrón *Transactional Outbox*, escribir en BD y publicar en broker por separado pierde o duplica mensajes ante caídas. |
| **Consistencia fuerte síncrona vs Eventual** | Saldos, inventario crítico, revocación de permisos, facturación. | Vistas analíticas, notificaciones, índices de búsqueda secundarios, contadores no críticos. | La consistencia eventual obliga a la UI y a los clientes a manejar lecturas obsoletas (*read-your-writes*) y estados de compensación. |
| **Caché externa (Redis) vs Optimización de consulta/índice** | Cuando la consulta SQL optimizada e indexada ya cumple el p95 con holgura. | Cómputos costosos repetidos con alta relación lectura/escritura o límites duros de API externa. | Invalidación de caché inconsistente, *cache stampede* al expirar claves calientes y dependencia de disponibilidad adicional. |

## 2. Protocolo *Expand → Migrate → Contract* para cambios sin caída
1. **Expand (Aditivo y retrocompatible):** añade columnas anulables/con valor por defecto, nuevos endpoints o campos opcionales sin eliminar ni renombrar los actuales.
2. **Dual-Write / Backfill idempotente:** la aplicación empieza a poblar tanto el formato antiguo como el nuevo (o rellena históricos en lotes acotados sin bloquear tablas calientes), manteniendo lecturas desde la fuente validada.
3. **Verificación de paridad (*Shadow Read*):** compara lecturas entre ruta antigua y ruta nueva registrando discrepancias sin afectar la respuesta al usuario.
4. **Cutover con interruptor reversible:** conmuta las lecturas al nuevo esquema/servicio conservando la escritura dual durante una ventana de seguridad por si se requiere rollback inmediato.
5. **Contract (Limpieza):** solo tras confirmar estabilidad durante la ventana acordada, elimina código de escritura dual y columnas/rutas obsoletas.

