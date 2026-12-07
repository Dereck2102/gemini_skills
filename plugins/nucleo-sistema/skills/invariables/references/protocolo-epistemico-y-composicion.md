# Protocolo Epistémico y Matriz de Composición Multi-Dominio

## 1. Taxonomía de estado probatorio
Usa estas categorías para razonar internamente y etiqueta en la salida únicamente cuando exista riesgo real de confusión para el lector:

| Categoría | Definición estricta | Qué NO permite afirmar |
|---|---|---|
| **Hecho observado** | Leído directamente en archivo completo/sección citada, salida de comando ejecutado en esta sesión o fuente primaria consultada con enlace. | No permite extrapolar a archivos no leídos ni a entornos de producción no inspeccionados. |
| **Dato aportado** | Cifra, requisito o documento proporcionado por el usuario sin verificación independiente externa. | No puede presentarse como «confirmado por fuentes independientes». |
| **Inferencia / Hipótesis** | Deducción lógica o patrón estático plausible aún no reproducido o medido. | No puede reportarse como vulnerabilidad explotada, cuello de botella medido ni causa probada. |
| **Pendiente / Bloqueado** | Verificación que requiere credenciales, red, entorno vivo o documento ausente. | «No verificado» o «sin resultados» jamás equivale a «inexistente» o «seguro». |

## 2. Reglas de composición sin colisión de formato
Cuando un encargo cruza dos o más suites, evita concatenar dos plantillas incompatibles:

| Combinación solicitada | Orden de ejecución interno | Formato de salida dominante |
|---|---|---|
| Investigación web/académica → Correo o memo ejecutivo | 1. `investigacion-profunda-verificada` / `auditor-academico` → 2. `redaccion-ejecutiva-antislop` + `mitigacion-vicios-gemini` | El memo o correo limpio (con enlaces/atribuciones integrados según el canal; matriz bibliográfica anexa solo si aporta o se pide). |
| Diseño de arquitectura → Implementación de código | 1. `especificacion-y-arquitectura` (ADR breve) → 2. `ingenieria-fullstack-y-refactor` → 3. `revisor-independiente` | Resumen de decisiones clave + cambios aplicados en código + reporte real de pruebas ejecutadas. |
| Cambio sensible de código → Revisión de seguridad | 1. `ingenieria-fullstack-y-refactor` → 2. Subagente `auditor-seguridad` (`auditoria-ciberseguridad-sre`) | Código endurecido + tabla de controles verificados y riesgos residuales. |
| Dilema estratégico con números financieros → Plan de proyecto | 1. `get-more-perspectives` (veredicto y condición clave) → 2. `planificacion-y-ejecucion` | Veredicto ejecutivo + tabla de hitos, dependencias, punto de reversión y aviso de simulación financiera. |
| Borrador técnico → Voz personal del autor | 1. Validar exactitud técnica del contenido → 2. `match-my-writing-style` → 3. `mitigacion-vicios-gemini` | Borrador final en la voz del usuario conservando intactos todos los literales técnicos, cifras y condiciones. |

