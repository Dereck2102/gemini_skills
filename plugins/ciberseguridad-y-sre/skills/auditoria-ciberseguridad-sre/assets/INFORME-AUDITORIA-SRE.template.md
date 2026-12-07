# Informe de Auditoría Defensiva y Fiabilidad SRE

> **Alcance inspeccionado:** `<archivos / componentes / entorno>` · **Fecha:** `<AAAA-MM-DD>`
> **Tipo de evidencia:** Revisión estática / Configuración / Telemetría aportada *(sin explotación activa)*

## 1. Matriz de cobertura
| Recurso / Módulo | Controles evaluados | Evidencia examinada | Estado | Pendiente de verificar |
|---|---|---|---|---|
| `<módulo>` | `<AuthN, AuthZ, SQLi, Secretos, SLO, Backups>` | `<archivo:líneas>` | `Con brechas` / `Sin hallazgos observados` / `No evaluado` | `<qué falta>` |

## 2. Hallazgos priorizados
### `[H-01]` <Título conciso del riesgo> — Severidad: `<Crítica|Alta|Media|Baja>` · Certeza: `<Confirmado|Hipótesis estática>`
- **Ubicación:** `<ruta/archivo:línea>` *(Rutas hermanas: `<rutas o ninguna>`)*
- **Evidencia y condición de impacto:** <flujo desde la entrada o fallo operativo hasta el impacto real>
- **Remediación recomendada:** <cambio concreto en código, configuración o arquitectura>
- **Validación dual requerida:**
  1. *Caso legítimo:* <prueba que confirma que el flujo autorizado sigue operando>
  2. *Caso bloqueado / resiliencia:* <prueba que confirma el rechazo seguro o recuperación>

## 3. Límites del dictamen
<Áreas fuera del alcance leído, configuraciones de infraestructura no visibles o pruebas dinámicas/restauración de backups pendientes>.

