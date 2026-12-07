# Evidencia Primaria y Alcance Metodológico de StoryScope

## 1. Fuente primaria verificada
Russell, J., Rajendhran, R., Pham, C. M., Iyyer, M., & Wieting, J. (2026). *StoryScope: Investigating idiosyncrasies in AI fiction*. Preprint arXiv `2604.03136v6` (10 de agosto de 2026).
- Texto completo: `https://arxiv.org/html/2604.03136v6`
- Repositorio y datos de los autores: `https://github.com/jenna-russell/storyscope`

El trabajo examina un corpus experimental de ficción en inglés compuesto por **10 272 prompts** y **304 rasgos narrativos y estilísticos**, comparando patrones agregados entre modelos contemporáneos (incluidos Gemini 3 Flash, GPT-5.4, Claude Sonnet 4.6, DeepSeek V3.2 y Kimi K2.5) frente a escritura humana de referencia.

## 2. Qué permite y qué NO permite concluir esta evidencia
- **Uso editorial legítimo:** utilizar las dimensiones donde los modelos tienden a converger por defecto (sobreexplicación temática al cierre, somatización emocional repetitiva, resolución excesivamente armónica, uniformidad cadencial) como **preguntas de revisión crítica** sobre un borrador concreto.
- **Usos inválidos que debes rechazar siempre:**
  1. Tratar las métricas agregadas de clasificación (macro-F1 en el experimento) como la probabilidad de que un cuento o párrafo individual haya sido escrito por IA.
  2. Extrapolar mecánicamente distribuciones medidas sobre Gemini 3 Flash en ficción inglesa a Gemini 4, al español o a textos técnicos/jurídicos sin evaluación propia.
  3. Prometer al usuario que aplicar esta skill «evadirá detectores de IA» o otorgará apariencia humana certificada.

## 3. Protocolo limpio para evaluar ediciones entre modelos
Si el usuario desea comparar empíricamente la calidad narrativa con y sin la skill:
1. Fijar un lote idéntico de encargos (mismo idioma, género, punto de vista, extensión objetivo y modelo/temperatura exactos).
2. Evaluar a ciegas 4 criterios separados: **continuidad causal**, **distinción de voces**, **fidelidad a restricciones/hechos** y **ausencia de redundancia temática**.
3. No atribuir mejoras a la skill si entre ambas corridas también cambió el modelo base o el presupuesto de razonamiento.

