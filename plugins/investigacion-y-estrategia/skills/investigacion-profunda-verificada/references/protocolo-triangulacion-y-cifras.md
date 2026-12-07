# Protocolo de Triangulación Documental y Reconciliación de Cifras

## 1. Matriz de auditoría rápida ante cifras discrepantes
Cuando la Fuente X reporta un número y la Fuente Y otro distinto para el «mismo» fenómeno, revisa estas 6 causas antes de declarar que una miente:

| Variable oculta | Ejemplo real de divergencia | Cómo reportarlo |
|---|---|---|
| **Denominador distinto** | Tasa sobre *usuarios registrados totales* vs sobre *usuarios activos mensuales (MAU)*. | Explicitar ambos denominadores y recalcular en base común si existen los brutos. |
| **Desfase temporal** | Año fiscal (abr–mar) vs año calendario (ene–dic), o fecha del corte de datos vs fecha de publicación del PDF. | Anotar siempre `(datos de <periodo>, publicado en <fecha>)`. |
| **Unidad / Moneda / Inflación** | Dólares corrientes vs dólares constantes ajustados, `MB` decimales vs `MiB` binarios, media vs mediana. | Normalizar unidad y señalar si es nominal o real. |
| **Población o geografía** | Solo clientes enterprise EE. UU. vs base global incluyendo plan gratuito. | Acotar el alcance poblacional junto al número. |
| **Método de recolección** | Telemetría observada en servidor vs encuesta autodeclarada voluntaria. | Ponderar mayor fiabilidad conductual en telemetría directa, señalando sesgo de cobertura. |
| **Conflicto de interés** | Benchmark financiado y publicado por uno de los proveedores comparados. | Mantener el dato atribuido («según pruebas internas del proveedor X») y buscar evaluación neutral. |

## 2. Escala cualitativa de confianza probatoria
Nunca inventes porcentajes subjetivos de certeza («estoy 87 % seguro»). Usa descriptores anclados a evidencia observable:
- **Confianza alta:** verificado directamente en fuente primaria autoritativa vigente (o confirmado por $\ge 2$ mediciones primarias independientes consistentes).
- **Confianza moderada:** respaldado por una única fuente primaria con incentivo parcial o por síntesis secundaria solvente cuyo original completo no es accesible.
- **Confianza baja / Preliminar:** evidencia fragmentaria (solo resumen/extracto), extrapolación entre versiones/periodos distintos o conflicto no resuelto entre fuentes competentes.

