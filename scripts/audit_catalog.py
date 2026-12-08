#!/usr/bin/env python3
"""Auditor estructural integral de plugins, subagentes y skills (estándar Agent Skills + Antigravity).

Uso:
    python scripts/audit_catalog.py [--root plugins] [--json reporte.json] [--strict-warnings]

Verifica:
1. Manifiestos `plugin.json`: JSON válido, campos permitidos por el cargador de Antigravity,
   unicidad de nombres de plugin y coherencia de rutas de logo.
2. Subagentes `agents/*.md`: frontmatter YAML, `name`, `description`, `subagent`, `mainAgent`,
   `model` válido (`inherit`, `flash_lite`, `flash`, `pro`), herramientas nativas válidas
   y ausencia de nombres duplicados.
3. Skills `skills/<nombre>/SKILL.md`: frontmatter YAML, `name == carpeta`, longitud de
   `description` (<= 300 recomendado, <= 1024 duro), pistas explícitas de disparo,
   cuerpo <= 500 líneas, enlaces relativos existentes (`references/`, `assets/`, `scripts/`),
   ausencia de menciones a skills retiradas y unicidad global de `name`.

Solo utiliza la biblioteca estándar de Python (usa PyYAML opcionalmente si está instalado).
Código de salida: 1 si hay errores (o avisos con --strict-warnings), 0 si pasa limpio.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any

NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
SEMVER_RE = re.compile(r"^\d+\.\d+\.\d+(?:-[0-9A-Za-z.-]+)?(?:\+[0-9A-Za-z.-]+)?$")
LINK_RE = re.compile(r"\[[^\]]*\]\(([^)\s]+)\)")
PATH_RE = re.compile(r"`((?:references|scripts|assets|examples|resources)/[^`\s]+)`")
TRIGGER_HINTS = (
    "cuando",
    "úsala",
    "usala",
    "úsalo",
    "usalo",
    "use when",
    "use this",
    "ante ",
    "al ",
    "para ",
)

MAX_NAME = 64
MAX_DESC_HARD = 1024
MAX_DESC_SOFT = 300
MAX_BODY_LINES = 500

ALLOWED_PLUGIN_FIELDS = {
    "name",
    "displayName",
    "version",
    "description",
    "logo",
    "suggestedPrompts",
    "author",
    "homepage",
    "repository",
    "disabled",
}

ALLOWED_AGENT_MODELS = {"inherit", "flash_lite", "flash", "pro"}
ALLOWED_AGENT_TOOLS = {
    "read_file",
    "edit_file",
    "write_file",
    "run_command",
    "manage_task",
    "search_web",
}
LEGACY_AGENT_TOOLS = {
    "view_file",
    "grep_search",
    "find_by_name",
    "list_dir",
    "write_to_file",
    "replace_file_content",
}

RETIRED_SKILLS = {
    "arquitectura-de-software",
    "automatizacion-de-procesos",
    "ciberseguridad-defensiva",
    "documentacion-tecnica",
    "gestion-de-procesos",
    "ingenieria-bases-de-datos",
    "ingenieria-cloud",
    "ingenieria-devops",
    "mejora-continua-optimizacion",
    "qa-buenas-practicas",
    "site-reliability-engineering",
    "ux-principios-diseno",
}


def split_frontmatter(text: str) -> tuple[str | None, str]:
    text = text.lstrip("\ufeff")
    if not text.startswith("---"):
        return None, text
    lines = text.splitlines()
    for idx in range(1, len(lines)):
        if lines[idx].strip() == "---":
            return "\n".join(lines[1:idx]), "\n".join(lines[idx + 1 :])
    return None, text


def parse_simple_yaml(fm: str) -> dict[str, Any]:
    """Parser ligero de YAML de primer nivel con soporte de escalares, bloques (> / |) y listas simples."""
    data: dict[str, Any] = {}
    key: str | None = None
    mode: str = "scalar"
    buf: list[str] = []

    def flush() -> None:
        nonlocal key, mode, buf
        if key is None:
            return
        if mode == "folded":
            data[key] = " ".join(buf).strip()
        elif mode == "literal":
            data[key] = "\n".join(buf).strip()
        elif mode == "list":
            data[key] = buf[:]
        else:
            raw_val = buf[0] if buf else ""
            if raw_val.lower() in ("true", "false"):
                data[key] = raw_val.lower() == "true"
            else:
                data[key] = raw_val
        key = None
        buf = []
        mode = "scalar"

    for raw in fm.splitlines():
        stripped = raw.strip()
        if not stripped or stripped.startswith("#"):
            continue
        if re.match(r"^[A-Za-z_][\w-]*:", raw):
            flush()
            k, val = raw.split(":", 1)
            key = k.strip()
            val = val.strip()
            if val in (">", ">-"):
                mode = "folded"
            elif val in ("|", "|-"):
                mode = "literal"
            elif val == "":
                mode = "list"
            elif val.startswith("[") and val.endswith("]"):
                mode = "list"
                items = [x.strip().strip("\"'") for x in val[1:-1].split(",") if x.strip()]
                buf = items
            else:
                mode = "scalar"
                buf = [val.strip("\"'")]
        elif key is not None and raw.startswith((" ", "\t")):
            if mode == "list" and stripped.startswith("- "):
                buf.append(stripped[2:].strip().strip("\"'"))
            elif mode in ("folded", "literal"):
                buf.append(stripped)
    flush()
    return data


def parse_frontmatter(fm: str) -> tuple[dict[str, Any], str | None]:
    try:
        import yaml  # type: ignore

        parsed = yaml.safe_load(fm)
        if not isinstance(parsed, dict):
            return {}, "el frontmatter YAML no es un mapa clave-valor"
        return {k: ("" if v is None else v) for k, v in parsed.items()}, None
    except ImportError:
        return parse_simple_yaml(fm), None
    except Exception as exc:
        return {}, f"frontmatter YAML inválido: {exc}"


def check_links(body: str, base_dir: Path) -> list[dict[str, str]]:
    issues: list[dict[str, str]] = []
    seen: set[str] = set()
    fenced_stripped = re.sub(r"```.*?```", "", body, flags=re.DOTALL)
    refs = list(LINK_RE.findall(fenced_stripped)) + list(PATH_RE.findall(fenced_stripped))
    for ref in refs:
        if ref in seen:
            continue
        seen.add(ref)
        if ref.startswith(("http://", "https://", "mailto:", "#", "file://", "customization://", "conversation://")):
            continue
        if any(ch in ref for ch in "*<>{}$"):
            continue
        rel_part = ref.split("#", 1)[0]
        if not rel_part:
            continue
        target = (base_dir / rel_part).resolve()
        if not target.exists():
            issues.append({"level": "error", "message": f"referencia relativa rota: '{ref}'"})
    return issues


def audit_plugin_manifest(plugin_json: Path) -> dict[str, Any]:
    issues: list[dict[str, str]] = []
    folder = plugin_json.parent.name
    try:
        data = json.loads(plugin_json.read_text(encoding="utf-8"))
    except Exception as exc:
        return {
            "kind": "plugin",
            "path": str(plugin_json),
            "name": folder,
            "issues": [{"level": "error", "message": f"JSON inválido: {exc}"}],
        }

    if not isinstance(data, dict):
        issues.append({"level": "error", "message": "plugin.json debe contener un objeto JSON"})
        return {"kind": "plugin", "path": str(plugin_json), "name": folder, "issues": issues}

    unknown = sorted(set(data.keys()) - ALLOWED_PLUGIN_FIELDS)
    if unknown:
        issues.append(
            {
                "level": "warn",
                "message": f"campos desconocidos descartados por Antigravity: {', '.join(unknown)}",
            }
        )

    raw_name = data.get("name")
    if not isinstance(raw_name, str) or not raw_name.strip():
        issues.append({"level": "warn", "message": "se recomienda declarar `name` explícito en plugin.json"})
    name = str(raw_name if isinstance(raw_name, str) and raw_name.strip() else folder).strip()
    if not NAME_RE.match(name) or len(name) > MAX_NAME:
        issues.append({"level": "error", "message": f"`name` inválido en plugin.json: '{name}'"})
    if name != folder:
        issues.append({"level": "warn", "message": f"`name` ('{name}') difiere de la carpeta ('{folder}')"})

    desc = str(data.get("description", "")).strip()
    if not desc:
        issues.append({"level": "error", "message": "falta `description` en plugin.json"})

    version = data.get("version")
    if version is None or not str(version).strip():
        issues.append({"level": "warn", "message": "se recomienda declarar `version` SemVer en plugin.json"})
    elif not isinstance(version, str) or not SEMVER_RE.match(version.strip()):
        issues.append({"level": "error", "message": f"`version` inválida en plugin.json: '{version}' (esperado SemVer X.Y.Z)"})

    prompts = data.get("suggestedPrompts")
    if prompts is not None:
        if not isinstance(prompts, list) or not all(isinstance(p, str) and p.strip() for p in prompts):
            issues.append({"level": "error", "message": "`suggestedPrompts` debe ser lista de strings no vacíos"})
        elif len(prompts) > 3:
            issues.append({"level": "warn", "message": "`suggestedPrompts` tiene más de 3 entradas (la UI ignora a partir de la 4.ª)"})

    logo = data.get("logo")
    if isinstance(logo, str) and logo:
        if logo.startswith(("http://", "https://", "/")):
            issues.append({"level": "warn", "message": "`logo` debe ser ruta relativa dentro del plugin"})
        elif not (plugin_json.parent / logo).exists():
            issues.append({"level": "error", "message": f"`logo` no existe: '{logo}'"})

    return {"kind": "plugin", "path": str(plugin_json), "name": name, "issues": issues}


def audit_agent(agent_md: Path) -> dict[str, Any]:
    issues: list[dict[str, str]] = []
    stem = agent_md.stem
    text = agent_md.read_text(encoding="utf-8")
    fm_text, body = split_frontmatter(text)
    if fm_text is None:
        return {
            "kind": "agent",
            "path": str(agent_md),
            "name": stem,
            "issues": [{"level": "error", "message": "falta frontmatter YAML"}],
        }

    meta, err = parse_frontmatter(fm_text)
    if err:
        issues.append({"level": "error", "message": err})

    name = str(meta.get("name", "")).strip()
    desc = str(meta.get("description", "")).strip()
    if not name:
        issues.append({"level": "error", "message": "falta `name` en agente"})
    elif not NAME_RE.match(name) or len(name) > MAX_NAME:
        issues.append({"level": "error", "message": f"`name` inválido en agente: '{name}'"})
    elif name != stem:
        issues.append({"level": "warn", "message": f"`name` ('{name}') no coincide con el archivo ('{stem}.md')"})

    if not desc:
        issues.append({"level": "error", "message": "falta `description` en agente"})
    elif len(desc) > MAX_DESC_HARD:
        issues.append({"level": "error", "message": f"`description` excede {MAX_DESC_HARD} caracteres"})

    model = str(meta.get("model", "inherit")).strip()
    if model and model not in ALLOWED_AGENT_MODELS:
        issues.append(
            {
                "level": "error",
                "message": f"`model` inválido ('{model}'); valores admitidos: {sorted(ALLOWED_AGENT_MODELS)}",
            }
        )

    tools = meta.get("tools")
    if not isinstance(tools, list) or not tools:
        issues.append({"level": "error", "message": "el agente debe declarar una lista `tools` explícita"})
    else:
        for t in tools:
            t_str = str(t).strip()
            if t_str in LEGACY_AGENT_TOOLS:
                issues.append({"level": "error", "message": f"herramienta heredada obsoleta '{t_str}'; usa nombres nativos ({sorted(ALLOWED_AGENT_TOOLS)})"})
            elif t_str not in ALLOWED_AGENT_TOOLS:
                issues.append({"level": "warn", "message": f"herramienta no estándar '{t_str}'"})

    if meta.get("subagent") is not True:
        issues.append({"level": "warn", "message": "se recomienda `subagent: true` explícito"})
    if not isinstance(meta.get("mainAgent"), bool):
        issues.append({"level": "warn", "message": "se recomienda declarar `mainAgent: false` (booleano explícito)"})

    if len(body.strip().splitlines()) < 15:
        issues.append({"level": "warn", "message": "cuerpo del agente demasiado breve (< 15 líneas)"})

    issues.extend(check_links(body, agent_md.parent))
    return {"kind": "agent", "path": str(agent_md), "name": name or stem, "issues": issues}


def audit_skill(skill_md: Path) -> dict[str, Any]:
    issues: list[dict[str, str]] = []
    folder = skill_md.parent.name
    text = skill_md.read_text(encoding="utf-8")
    fm_text, body = split_frontmatter(text)
    meta: dict[str, Any] = {}

    if fm_text is None:
        issues.append({"level": "error", "message": "falta el frontmatter YAML (--- ... ---)"})
    else:
        meta, err = parse_frontmatter(fm_text)
        if err:
            issues.append({"level": "error", "message": err})

    name = str(meta.get("name", "")).strip()
    desc = str(meta.get("description", "")).strip()

    if not name:
        issues.append({"level": "error", "message": "falta `name` en frontmatter"})
    else:
        if len(name) > MAX_NAME or not NAME_RE.match(name):
            issues.append({"level": "error", "message": f"`name` inválido: '{name}'"})
        if name != folder:
            issues.append({"level": "error", "message": f"`name` ('{name}') no coincide con la carpeta ('{folder}')"})

    if not desc and fm_text is not None:
        issues.append({"level": "error", "message": "falta `description` (obligatoria)"})
    elif desc:
        if len(desc) > MAX_DESC_HARD:
            issues.append({"level": "error", "message": f"descripción de {len(desc)} caracteres (máx. {MAX_DESC_HARD})"})
        elif len(desc) > MAX_DESC_SOFT:
            issues.append({"level": "warn", "message": f"descripción larga ({len(desc)} caracteres > {MAX_DESC_SOFT})"})
        if not any(h in desc.lower() for h in TRIGGER_HINTS):
            issues.append({"level": "warn", "message": "la descripción no incluye pista clara de cuándo activar la skill"})

    body_lines = len(body.splitlines())
    if body_lines > MAX_BODY_LINES:
        issues.append({"level": "warn", "message": f"cuerpo de {body_lines} líneas (> {MAX_BODY_LINES}); externaliza detalle a references/"})
    elif body_lines < 25:
        issues.append({"level": "warn", "message": f"cuerpo muy corto ({body_lines} líneas): verifica que incluya flujo, contrato de salida y ejemplo"})

    issues.extend(check_links(body, skill_md.parent))

    full_lower = text.lower()
    for retired in sorted(RETIRED_SKILLS):
        if retired in full_lower:
            issues.append({"level": "warn", "message": f"menciona skill retirada '{retired}'"})

    return {
        "kind": "skill",
        "path": str(skill_md),
        "name": name or folder,
        "desc_len": len(desc),
        "body_lines": body_lines,
        "issues": issues,
    }


def detect_duplicates(items: list[dict[str, Any]], label: str) -> None:
    by_name: dict[str, list[dict[str, Any]]] = {}
    for item in items:
        by_name.setdefault(item["name"], []).append(item)
    for name, group in by_name.items():
        if len(group) > 1:
            for item in group:
                item["issues"].append(
                    {"level": "error", "message": f"nombre de {label} duplicado '{name}' ({len(group)} ocurrencias)"}
                )


def main() -> int:
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8", errors="replace")

    ap = argparse.ArgumentParser(description="Audita plugins, subagentes y skills del repositorio.")
    ap.add_argument("--root", default="plugins", help="Directorio raíz a inspeccionar (por defecto: plugins)")
    ap.add_argument("--json", dest="json_out", help="Ruta opcional para guardar reporte JSON")
    ap.add_argument("--strict-warnings", action="store_true", help="Falla con código 1 también si hay avisos")
    args = ap.parse_args()

    root = Path(args.root)
    if not root.exists():
        print(f"No existe la ruta: {root}", file=sys.stderr)
        return 2

    plugin_files = sorted(root.rglob("plugin.json"))
    agent_files = sorted(p for p in root.rglob("agents/*.md") if p.is_file())
    skill_files = sorted(root.rglob("SKILL.md"))

    if not plugin_files and not skill_files:
        print(f"No se encontraron plugins ni SKILL.md bajo {root}", file=sys.stderr)
        return 2

    plugins = [audit_plugin_manifest(p) for p in plugin_files]
    agents = [audit_agent(a) for a in agent_files]
    skills = [audit_skill(s) for s in skill_files]

    detect_duplicates(plugins, "plugin")
    detect_duplicates(agents, "agente")
    detect_duplicates(skills, "skill")

    all_items = plugins + agents + skills
    errors = sum(1 for item in all_items for i in item["issues"] if i["level"] == "error")
    warns = sum(1 for item in all_items for i in item["issues"] if i["level"] == "warn")

    for section_title, collection in (
        ("PLUGINS", plugins),
        ("SUBAGENTES", agents),
        ("SKILLS", skills),
    ):
        if not collection:
            continue
        print(f"=== {section_title} ({len(collection)}) ===")
        for item in collection:
            status = (
                "OK "
                if not item["issues"]
                else ("ERR" if any(i["level"] == "error" for i in item["issues"]) else "WRN")
            )
            extra = ""
            if item["kind"] == "skill":
                extra = f" (desc={item['desc_len']}c, líneas={item['body_lines']})"
            print(f"[{status}] {item['name']}{extra}")
            for issue in item["issues"]:
                print(f"      {issue['level']}: {issue['message']}")

    print(
        f"\nResumen: {len(plugins)} plugins · {len(agents)} subagentes · {len(skills)} skills · "
        f"{errors} errores · {warns} avisos"
    )

    if args.json_out:
        out_path = Path(args.json_out)
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(
            json.dumps(
                {
                    "plugins": plugins,
                    "agents": agents,
                    "skills": skills,
                    "errors": errors,
                    "warnings": warns,
                },
                ensure_ascii=False,
                indent=2,
            ),
            encoding="utf-8",
        )

    if errors > 0 or (args.strict_warnings and warns > 0):
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())

