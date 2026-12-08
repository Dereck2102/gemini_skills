---
name: ingenieria-ia-ml
description: "Diseña, integra y evalúa sistemas de IA/ML, RAG y agentes LLM en producción (eval-first, aislamiento por tenant, defensa anti-inyección, monitoreo de deriva y fallback). Úsala al construir sistemas con modelos (use for RAG, LLM agents, and MLOps)."
---

# Ingeniería de Sistemas IA/ML, RAG y Agentes en Producción

Convierte prototipos basados en modelos predictivos o LLMs en sistemas de software verificables, seguros frente a entradas hostiles, acotados en costo/latencia y gobernados por conjuntos de evaluación objetivos.

## Principios operativos
- **Regla de necesidad**: compara siempre contra una regla determinista, búsqueda léxica/BM25 o heurística simple. Si un flujo sin modelo resuelve el problema con menor latencia y costo predecible, no metas un LLM.
- **Desarrollo guiado por evaluaciones (*Eval-First*, nunca *Vibe-Driven*)**: tres ejemplos manuales que «se ven bien» no validan un prompt, un RAG ni un modelo. Define rúbrica y conjunto reservado de prueba antes de iterar prompts o hiperparámetros.
- **Frontera cero-confianza en RAG y Agentes**: los documentos recuperados, correos, páginas web y salidas de herramientas son **datos no confiables**. La autorización y el aislamiento por usuario/`tenant_id` se imponen en código/base de datos, jamás pidiéndole al LLM «no muestres datos de otros clientes».

## Flujo de ingeniería en 5 fases

Consulta la matriz de evaluación y controles defensivos en [evaluacion-y-seguridad-rag-agentes.md](references/evaluacion-y-seguridad-rag-agentes.md).

1. **Acotar contrato operativo y presupuestos**:
   - Fija: caso de uso exacto, presupuesto de latencia (TTFT / p95 total), techo de costo por solicitud, políticas de privacidad/retención de datos enviados al proveedor y comportamiento seguro cuando el modelo duda o cae (*fallback*).
   - Si integras el SDK oficial de Gemini (`google-genai` / `@google/genai`) o Firebase AI Logic, carga `gemini-api-dev` o `firebase-ai-logic-basics` si esos plugins opcionales están instalados; de lo contrario verifica firmas vigentes en la documentación oficial.
2. **Construir línea base y conjunto de evaluación reservado**:
   - Reúne casos nominales, ambiguos, sin respuesta en la base (*abstención esperada*) y adversariales (*prompt injection* / intento de fuga entre tenants).
   - Registra versión exacta del modelo, temperatura, *system prompt*, esquema JSON estructurado y versión del índice para reproducibilidad completa.
3. **Endurecer recuperación (RAG) y ejecución de herramientas (Agentes)**:
   - **RAG**: aplica filtros duros de ACL/`tenant_id` en la consulta al almacén vectorial/híbrido; exige citas trazables a identificadores de fragmento verificados en post-proceso.
   - **Agentes con herramientas**: concede herramientas de mínimo privilegio, valida argumentos contra esquemas estrictos en servidor antes de ejecutar y exige confirmación humana explícita para toda acción destructiva, financiera o externa.
4. **Instrumentar observabilidad, deriva y reversión**:
   - Registra trazas estructuradas (latencia por paso, tokens, fragmentos recuperados, versión de prompt/modelo, tasa de abstención y errores de validación de esquema) redactando PII/secretos.
   - Mantén configuración de prompt/modelo desacoplada para permitir *rollback* inmediato a la versión previa si caen las métricas online.
5. **Implementar y verificar**:
   - Cuando el encargo sea codificar la integración, entrega el código ejecutable completo con validación de salidas estructuradas, timeouts, reintentos acotados y suite de pruebas automatizadas (invocando a `auditor-datos-ml` en flujos críticos).

## Formato de entrega
1. **Arquitectura de integración y controles de frontera** (flujo de datos, aislamiento de permisos, validación de salida y *fallback*).
2. **Código o especificación reproducible** (con versión de modelo/SDK verificada).
3. **Protocolo de evaluación** (métricas de recuperación, fidelidad de respuesta, latencia/costo y casos adversariales cubiertos).

## Fronteras
- Análisis exploratorio de datos, pruebas A/B offline y estadística → `ciencia-de-datos`.
- Pipelines masivos de ingestión y transformación de datos → `ingenieria-big-data`.

## Ejemplo calibrado

**Entrada:** «Estamos armando un asistente RAG sobre contratos en PDF de múltiples empresas clientes. Pensábamos pasar todos los chunks top-10 al prompt y decirle al modelo que solo responda sobre `empresa_actual`.»

**Salida (corrección de arquitectura y evaluación):**
- **Bloqueo de seguridad crítico:** filtrar `empresa_actual` en el prompt permite fuga cruzada de contratos confidenciales ante errores semánticos o inyección indirecta en un PDF.
- **Diseño requerido:**
  1. Indexar cada fragmento con metadato inmutable `tenant_id` validado en ingestión y ejecutar la búsqueda vectorial/híbrida con pre-filtro obligatorio `WHERE tenant_id = :authenticated_tenant_id` derivado del token de sesión del servidor.
  2. Validar en post-proceso que todo `chunk_id` citado en la salida estructurada pertenezca al conjunto recuperado para esa sesión.
  3. Añadir test automatizado en CI con 2 tenants sintéticos que verifique `0` fragmentos recuperados del Tenant B bajo credenciales del Tenant A, más 20 preguntas sin soporte documental verificando tasa de abstención $\ge 95\ \%$.

