# Checklist Antifugas (*Anti-Leakage*) y Diseño de Experimentos A/B

## 1. Cinco vectores clásicos de *Data Leakage* que debes auditar
1. **Preprocesamiento global:** aplicar `StandardScaler.fit_transform(X)`, `TargetEncoder`, TF-IDF o imputación por mediana antes del `split`. *Solución:* encapsular en `Pipeline` ajustado exclusivamente sobre `X_train`.
2. **Columnas mutables sin marca temporal (*Snapshot Leakage*):** leer el estado actual de la tabla maestra `clientes` (que refleja el plan o estado de *hoy*) para entrenar eventos históricos de hace 6 meses. *Solución:* unir por validez temporal (`as-of join` / SCD Tipo 2).
3. **Agregaciones con ventana centrada o sin rezago:** promedios móviles que incluyen el día $t$ cuando en inferencia real el dato del día $t$ llega a $t+1$.
4. **Duplicados cuasi-idénticos o entidades compartidas:** reintentos del mismo evento o múltiples sesiones del mismo usuario repartidas entre `train` y `test`.
5. **Sobreajuste al conjunto de prueba (*Test-Set Peeking*):** iterar decenas de hiperparámetros mirando el conjunto `test` reservado en lugar de usar validación cruzada interna y tocar `test` una única vez al final.

## 2. Verificaciones mínimas para Experimentos A/B
- **Antes de lanzar:** métrica primaria única + métricas guardarraíl (latencia, errores, cancelaciones), tamaño muestral mínimo calculado para el MDE (*Minimum Detectable Effect*) con potencia $1-\beta \ge 0.80$ y nivel $\alpha$, y duración que cubra ciclos semanales completos.
- **Al analizar resultados:**
  1. Comprobar **SRM (*Sample Ratio Mismatch*)** mediante test $\chi^2$ sobre la proporción real de asignación (si se esperaba 50/50 y llegó 52.4/47.6 con $p < 0.001$, la telemetría o el enrutamiento están rotos y el experimento queda invalidado).
  2. Analizar por **Intención de Tratar (ITT)** sobre todos los usuarios asignados que cumplieron el disparo elegible, evitando filtrar post-tratamiento por comportamiento afectado por la variante.
  3. Aplicar corrección por multiplicidad (Holm-Bonferroni / Benjamini-Hochberg) si se evalúan múltiples variantes o subsegmentos simultáneos.

