# DESIGN — <nombre del sitio>

> Fuente: <URL(s)> · Fecha de inspección: <AAAA-MM-DD> · Viewport base: <ancho×alto>
> Método: inspección en vivo con el subagente `browser`. Lo no medido directamente figura como **[no observado]** y lo deducido como **[inferido]**.

## 1. Propósito y carácter visual
Qué es la página, a quién se dirige y 3–5 principios visuales dominantes (densidad, jerarquía, atmósfera).

## 2. Sistema de color y contraste WCAG
| Rol funcional | Variable CSS / Token | Valor Claro | Valor Oscuro | Dónde se aplica | Evidencia |
|---|---|---|---|---|---|
| Fondo base | | | | | |
| Superficie elevada | | | | | |
| Texto principal | | | | | |
| Texto secundario | | | | | |
| Acento primario | | | | | |
| Texto sobre acento | | | | | |
| Borde / divisor | | | | | |
| Estados (éxito / aviso / error) | | | | | |

### Pares de contraste auditados (`validate_design_tokens.py`)
<!-- Formato leído por validate_design_tokens.py: Rol: #HEX_TEXTO sobre #HEX_FONDO -->
- Texto principal claro: `#000000` sobre `#FFFFFF` — <ratio y nivel WCAG>
- Texto secundario claro: `#4B5563` sobre `#FFFFFF` — <ratio y nivel WCAG>
- Botón primario: `#FFFFFF` sobre `#2563EB` — <ratio y nivel WCAG>

## 3. Tipografía
| Rol | Familia | Tamaño (`rem`/`px`) | Peso | Interlineado | Tracking |
|---|---|---|---|---|---|
| Display / H1 | | | | | |
| H2 | | | | | |
| H3 | | | | | |
| Cuerpo | | | | | |
| Etiqueta / Botón | | | | | |
| Código / Monoespaciado | | | | | |

Fuentes cargadas y pila de respaldo (*fallback*): …

## 4. Espaciado, rejilla y layout
Unidad base, escala espacial observada, `max-width` de contenedor, columnas/gaps y puntos de ruptura (*breakpoints*).

## 5. Superficie, bordes y elevación
Radios (`border-radius`), grosores de borde, sombras (`box-shadow`), desenfoques (`backdrop-filter`) y jerarquía de capas (`z-index`).

## 6. Catálogo de componentes y estados
Para cada componente representativo (botón, input, tarjeta, barra de navegación, badge, tabla, modal): estructura, padding, tipografía y estados observados (**normal · hover · focus-visible · active · disabled · loading · error**).

## 7. Comportamiento responsive
Cambios estructurales reales en navegación, rejillas y escalas tipográficas entre escritorio, tablet y móvil.

## 8. Temas (Claro / Oscuro)
Mecanismo de conmutación (`prefers-color-scheme`, clase o atributo `data-theme`) y ajustes de contraste/sombras entre variantes.

## 9. Movimiento y microinteracciones
Duraciones, curvas (`cubic-bezier`), propiedades animadas y soporte de `prefers-reduced-motion`.

## 10. Brechas de evidencia
Estados o vistas que no pudieron inspeccionarse (autenticación requerida, flujos mutables omitidos por seguridad, orígenes bloqueados).

