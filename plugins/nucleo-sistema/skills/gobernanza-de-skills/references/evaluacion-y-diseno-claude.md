# Calibración de Grados de Libertad y Evaluación Empírica (Patrón `skill-creator`)

## 1. Calibrar los Grados de Libertad (*Degrees of Freedom*)
Uno de los errores principales al escribir skills es usar prosa vaga para operaciones frágiles o reglas rígidas para tareas creativas/contextuales:

| Grado de libertad | Cuándo aplicarlo | Forma correcta de escribirlo en la skill |
|---|---|---|
| **Bajo (Determinista)** | Validaciones estructurales, cálculo de contraste WCAG, conteo de citas/DOIs huérfanos, detección mecánica de muletillas, empaquetado de archivos. | No lo pidas en prosa: encapsúlalo en `scripts/<herramienta>.py` e instruye al agente a ejecutarlo y leer su salida. |
| **Medio (Estructurado con parámetros)** | Informes de auditoría, ADRs, planes de hitos, fichas de voz, paneles de decisión. | Define fases numeradas con compuertas claras y entrega una plantilla exacta en `assets/<nombre>.template.md` con secciones obligatorias y *escape hatches* para encargos simples. |
| **Alto (Heurístico con criterios)** | Edición literaria, diseño arquitectónico abierto, síntesis investigativa compleja. | Explica el **porqué** detrás de cada principio y usa matrices de decisión (`Dimensión | Cuándo intervenir | Cuándo conservar`) en `references/` para evitar cuotas artificiales que rompan el texto o el diseño. |

## 2. Protocolo de evaluación empírica de disparo y ejecución
La validación con `audit_catalog.py` demuestra integridad sintáctica y de enlaces, no calidad de enrutamiento semántico. Para cambios mayores:

1. **Construye una batería de 8–10 prompts realistas** (escritos con lenguaje natural de usuario, no copiando palabras literales del título):
   - **4 positivos directos**: casos centrales con distinto vocabulario (ES y EN si aplica).
   - **3 cuasi-colisiones negativas**: tareas que pertenecen a la skill vecina (p. ej. implementar una API vs hacerle pentest activo con Strix; editar un contrato legal vs editar un memo ejecutivo).
   - **2 triviales**: consultas de una línea donde el *escape hatch* debe evitar ceremonia innecesaria.
2. **Prueba en sesiones limpias con 2 modelos distintos**:
   - Un modelo rápido (p. ej. Gemini Flash / Hydrogen) y uno profundo (Gemini 4 Carbon o Claude Sonnet/Opus 5.5), ya que la sensibilidad a la `description` varía por familia.
3. **Registra y corrige según la tabla**:

| Prompt de prueba | Skill esperada | Modelo A | Modelo B | Calidad del entregable | Acción correctiva |
|---|---|---|---|---|---|
| <prompt> | `<nombre>` o `ninguna` | ¿Activó? | ¿Activó? | ¿Siguió contrato de salida? | <ajuste en Nivel 1, 2 o 3> |

