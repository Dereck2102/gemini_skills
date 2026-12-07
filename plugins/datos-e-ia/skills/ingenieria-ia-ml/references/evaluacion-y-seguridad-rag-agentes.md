# Matriz de Evaluación y Controles de Seguridad para RAG y Agentes LLM

## 1. Descomposición de métricas en sistemas RAG (aislar dónde ocurre el fallo)
No evalúes solo la respuesta final en texto libre; mide por separado **Recuperación** y **Generación**:

| Capa | Qué medir | Síntoma de fallo típico | Corrección técnica |
|---|---|---|---|
| **Recuperación (*Retrieval*)** | `Recall@K`, `MRR`, cobertura del documento fuente correcto dentro del `top-K`. | El modelo alucina o se abstiene porque el pasaje relevante nunca entró en contexto (tablas partidas o términos exactos perdidos por embeddings puros). | Búsqueda híbrida (BM25 + vectorial), *chunking* consciente de estructura (encabezados/tablas) y *reranking*. |
| **Fidelidad (*Faithfulness / Groundedness*)** | Proporción de afirmaciones de la respuesta respaldadas literalmente por los fragmentos entregados. | El modelo completa huecos con conocimiento paramétrico desactualizado o mezcla dos documentos distintos. | Salida estructurada que vincule cada afirmación a `source_ids` verificados y regla explícita de abstención cuando la evidencia no baste. |
| **Relevancia y Abstención** | Exactitud sobre preguntas contestables + tasa de rechazo limpio en preguntas fuera de corpus. | El asistente inventa políticas inexistentes por complacer al usuario. | Incluir al menos 20–30 % de ejemplos negativos («no consta en la documentación») en el *golden set* de evaluación. |
| **Operación (SLO)** | Latencia TTFT / p95 extremo a extremo, costo por consulta, tasa de fallos de esquema JSON. | Cascada de timeouts o explosión de costos por bucles de reintento de agentes. | Presupuesto duro de pasos (`max_turns`), límite de tokens de entrada, timeouts por llamada y *fallback* determinista. |

## 2. Guardarraíles obligatorios en Agentes que invocan herramientas (*Tool Calling*)
1. **Identidad derivada del servidor, nunca de los argumentos generados por el LLM:** el parámetro `user_id` o `tenant_id` nunca debe ser un argumento libre del esquema de herramienta que el LLM pueda elegir; inyéctalo desde el contexto autenticado del servidor.
2. **Clasificación de herramientas por efecto:**
   - *Lectura acotada* → ejecución automática con límite de filas/tamaño de salida.
   - *Escritura reversible interna* → validación estricta de esquema + registro de auditoría.
   - *Acción destructiva, externa o con gasto* (borrar datos, enviar correos a clientes, mover dinero, desplegar) → **compuerta obligatoria de confirmación explícita del usuario** mostrando los parámetros exactos que se ejecutarán.

