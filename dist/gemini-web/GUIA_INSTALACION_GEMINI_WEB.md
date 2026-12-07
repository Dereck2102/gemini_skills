# Guía de despliegue en Gemini Web (Gems + Información guardada)

En lugar de pegar un único archivo `SKILL.md` monolítico de más de 50 KB (que mezcla programación, ficción, citas APA y ciberseguridad en la misma ventana y vuelve torpe al modelo), este compilador divide el catálogo en **1 configuración global ligera** + **6 Gems especializados de dominio**.

## Paso 1: Configurar «Información guardada» global (2 minutos)
1. Abre `https://gemini.google.com/saved-info`.
2. Añade los 4 bloques de [`INFORMACION_GUARDADA_GLOBAL.md`](./INFORMACION_GUARDADA_GLOBAL.md).
3. Esto corrige de inmediato los vicios de prosa, alucinaciones de citas y falta de rigor en cualquier chat normal de Gemini Web.

## Paso 2: Crear los 6 Gems especializados de dominio
En `https://gemini.google.com/gems/create`, crea cada Gem pegando el contenido de `INSTRUCCIONES_SISTEMA.md` en la caja **Instrucciones** y subiendo `CONOCIMIENTO_PLAYBOOKS.md` en la sección **Conocimiento**:

| Carpeta | Nombre sugerido del Gem | Cobertura | Instrucciones del Gem | Archivo para Conocimiento |
|---|---|---|---|---|
| `01-nucleo-sistema` | **Orquestador Analítico y Gobernanza** | `5` playbooks · `1` lentes | `01-nucleo-sistema/INSTRUCCIONES_SISTEMA.md` | `01-nucleo-sistema/CONOCIMIENTO_PLAYBOOKS.md` |
| `02-ingenieria-software` | **Arquitecto e Ingeniero de Software** | `3` playbooks · `2` lentes | `02-ingenieria-software/INSTRUCCIONES_SISTEMA.md` | `02-ingenieria-software/CONOCIMIENTO_PLAYBOOKS.md` |
| `03-datos-e-ia` | **Científico de Datos e Ingeniero IA-ML** | `3` playbooks · `1` lentes | `03-datos-e-ia/INSTRUCCIONES_SISTEMA.md` | `03-datos-e-ia/CONOCIMIENTO_PLAYBOOKS.md` |
| `04-ciberseguridad-y-sre` | **Auditor de Ciberseguridad, Cumplimiento y SRE** | `6` playbooks · `1` lentes | `04-ciberseguridad-y-sre/INSTRUCCIONES_SISTEMA.md` | `04-ciberseguridad-y-sre/CONOCIMIENTO_PLAYBOOKS.md` |
| `05-investigacion-y-estrategia` | **Investigador Verificado, Estratega y Revisor Legal** | `5` playbooks · `2` lentes | `05-investigacion-y-estrategia/INSTRUCCIONES_SISTEMA.md` | `05-investigacion-y-estrategia/CONOCIMIENTO_PLAYBOOKS.md` |
| `06-editorial-y-voz` | **Editor Ejecutivo, Voz Personal y Narrativa** | `4` playbooks · `1` lentes | `06-editorial-y-voz/INSTRUCCIONES_SISTEMA.md` | `06-editorial-y-voz/CONOCIMIENTO_PLAYBOOKS.md` |

## Paso 3: Mantenimiento desde una sola fuente de verdad
Nunca edites a mano los archivos dentro de `dist/gemini-web/`. Modifica las skills, referencias, agentes o plantillas dentro de `plugins/` y vuelve a ejecutar:

```bash
python scripts/audit_catalog.py --root plugins --strict-warnings
python scripts/build_web_gems.py
```
