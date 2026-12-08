#!/usr/bin/env python3
"""Compilador determinista de artefactos de Release para GitHub (SemVer 2.0.0).

Uso:
    python scripts/build_release.py [--version 1.0.0] [--out-dir dist/release]

Ejecuta en secuencia verificable:
1. Valida coherencia de versión SemVer en los manifiestos `plugins/*/plugin.json`.
2. Ejecuta `scripts/audit_catalog.py --root plugins --strict-warnings`.
3. Regenera `dist/gemini-web/` mediante `scripts/build_web_gems.py`.
4. Empaqueta tres archivos `.zip` deterministas en `<out-dir>/v<version>/`:
   - `gemini-skills-plugins-v<version>.zip` (suites completas + scripts + AGENTS.md + .agents/plugins.json)
   - `gemini-skills-web-gems-v<version>.zip` (paquetes compilados para Gemini Web)
   - `gemini-skills-agentskills-v<version>.zip` (estructura plana `skills/` + `agents/` compatible con agentskills.io)
5. Genera `SHA256SUMS.txt` y `RELEASE_NOTES.md`.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import shutil
import subprocess
import sys
import zipfile
from pathlib import Path

SEMVER_RE = re.compile(r"^\d+\.\d+\.\d+(?:-[0-9A-Za-z.-]+)?(?:\+[0-9A-Za-z.-]+)?$")
FIXED_ZIP_DT = (2026, 12, 8, 0, 0, 0)


def should_skip(path: Path) -> bool:
    if any(part in (".git", ".vs", "__pycache__") for part in path.parts):
        return True
    if path.name in (".DS_Store", "Thumbs.db") or path.name.endswith((".pyc", ".pyo", ".bak", ".tmp")):
        return True
    return False


def write_zip_entries(zip_path: Path, entries: list[tuple[Path, str]]) -> None:
    entries_sorted = sorted(entries, key=lambda pair: pair[1])
    with zipfile.ZipFile(zip_path, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as zf:
        for src_file, arcname in entries_sorted:
            info = zipfile.ZipInfo(arcname, date_time=FIXED_ZIP_DT)
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o644 << 16
            zf.writestr(info, src_file.read_bytes())


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def resolve_version(plugins_dir: Path, requested_version: str | None) -> str:
    manifests = sorted(plugins_dir.glob("*/plugin.json"))
    if not manifests:
        raise RuntimeError(f"No se encontraron manifiestos plugin.json en {plugins_dir}")

    found_versions: dict[str, str] = {}
    for mf in manifests:
        data = json.loads(mf.read_text(encoding="utf-8"))
        ver = str(data.get("version", "")).strip()
        if not ver or not SEMVER_RE.match(ver):
            raise RuntimeError(f"Versión SemVer inválida o ausente en {mf}: '{ver}'")
        found_versions[mf.parent.name] = ver

    unique_versions = set(found_versions.values())
    if len(unique_versions) != 1:
        raise RuntimeError(f"Versiones inconsistentes entre plugins: {found_versions}")

    common_version = next(iter(unique_versions))
    if requested_version:
        req = requested_version.lstrip("v").strip()
        if not SEMVER_RE.match(req):
            raise RuntimeError(f"Versión solicitada inválida (esperado SemVer X.Y.Z): '{requested_version}'")
        if req != common_version:
            raise RuntimeError(
                f"La versión solicitada ({req}) no coincide con los manifiestos ({common_version})."
            )
        return req
    return common_version


def collect_dir_entries(base_dir: Path, prefix: str) -> list[tuple[Path, str]]:
    entries: list[tuple[Path, str]] = []
    for f in sorted(base_dir.rglob("*")):
        if f.is_file() and not should_skip(f):
            rel = f.relative_to(base_dir).as_posix()
            arc = f"{prefix}/{rel}" if prefix else rel
            entries.append((f, arc))
    return entries


def build_release_notes(
    version: str,
    suites_count: int,
    agents_count: int,
    skills_count: int,
    checksums: list[tuple[str, str, int]],
) -> str:
    rows = "\n".join(
        f"| `{fname}` | {size / 1024:.1f} KB | `{digest}` |"
        for digest, fname, size in checksums
    )
    return f"""# Release `v{version}` — `gemini_skills`

Lanzamiento modular con **{suites_count} suites de plugins**, **{agents_count} subagentes especializados en modo lectura** y **{skills_count} skills estructuradas** bajo el estándar abierto [`agentskills.io`](https://agentskills.io), compatible con Google Antigravity, Gemini CLI, Claude Code y Gemini Web.

## Artefactos incluidos

| Archivo | Tamaño | SHA-256 |
|---|---|---|
{rows}

## Instalación según plataforma

### 1. Google Antigravity / Gemini CLI (`gemini-skills-plugins-v{version}.zip`)
```bash
unzip gemini-skills-plugins-v{version}.zip -d gemini_skills
cd gemini_skills
python scripts/install_local.py --dry-run
python scripts/install_local.py --apply
```

### 2. Gemini Web Gems (`gemini-skills-web-gems-v{version}.zip`)
1. Descomprime el paquete y abre `gemini-web/GUIA_INSTALACION_GEMINI_WEB.md`.
2. Carga los 4 bloques de `INFORMACION_GUARDADA_GLOBAL.md` en tu configuración global de Gemini Web.
3. Crea los 6 Gems temáticos pegando `INSTRUCCIONES_SISTEMA.md` y adjuntando `CONOCIMIENTO_PLAYBOOKS.md`.

### 3. Agentes compatibles con `agentskills.io` y Claude Code (`gemini-skills-agentskills-v{version}.zip`)
Descomprime en la raíz de tu proyecto o configuración personal (`.agents/` o `.claude/`): incluye `skills/<nombre>/SKILL.md`, `agents/<agente>.md` y `AGENTS.md`.
"""


def main() -> int:
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8", errors="replace")

    ap = argparse.ArgumentParser(description="Compila paquetes ZIP verificados para GitHub Releases.")
    ap.add_argument("--version", help="Versión SemVer esperada (p. ej. 1.0.0)")
    ap.add_argument("--out-dir", default="dist/release", help="Directorio raíz de salida (por defecto: dist/release)")
    ap.add_argument("--web-dir", help="Directorio opcional para regenerar paquetes web sin tocar dist/gemini-web")
    args = ap.parse_args()

    repo_root = Path(__file__).resolve().parent.parent
    plugins_dir = repo_root / "plugins"
    web_dir = Path(args.web_dir).resolve() if args.web_dir else (repo_root / "dist" / "gemini-web")
    out_root = Path(args.out_dir)
    if not out_root.is_absolute():
        out_root = (repo_root / out_root).resolve()

    try:
        version = resolve_version(plugins_dir, args.version)
    except RuntimeError as exc:
        print(f"Error de versión: {exc}", file=sys.stderr)
        return 1

    # 1. Auditoría estricta del catálogo
    audit_res = subprocess.run(
        [sys.executable, str(repo_root / "scripts" / "audit_catalog.py"), "--root", str(plugins_dir), "--strict-warnings"],
        capture_output=True,
        text=True,
        encoding="utf-8",
    )
    if audit_res.returncode != 0:
        print(audit_res.stdout)
        print(audit_res.stderr, file=sys.stderr)
        return 1

    # 2. Compilación fresca de paquetes de Gemini Web
    web_res = subprocess.run(
        [sys.executable, str(repo_root / "scripts" / "build_web_gems.py"), "--plugins-dir", str(plugins_dir), "--out-dir", str(web_dir)],
        capture_output=True,
        text=True,
        encoding="utf-8",
    )
    if web_res.returncode != 0:
        print(web_res.stdout)
        print(web_res.stderr, file=sys.stderr)
        return 1

    release_dir = out_root / f"v{version}"
    if release_dir.exists():
        shutil.rmtree(release_dir)
    release_dir.mkdir(parents=True, exist_ok=True)

    # 3. Paquete 1: Plugins completos para Antigravity / Gemini CLI
    plugins_zip = release_dir / f"gemini-skills-plugins-v{version}.zip"
    pkg1_entries: list[tuple[Path, str]] = []
    pkg1_entries.extend(collect_dir_entries(plugins_dir, "plugins"))
    pkg1_entries.extend(collect_dir_entries(repo_root / "scripts", "scripts"))
    for rel_file in (".agents/plugins.json", "AGENTS.md", "GEMINI.md", "README.md", "CHANGELOG.md", "LICENSE"):
        p = repo_root / rel_file
        if p.is_file():
            pkg1_entries.append((p, rel_file))
    write_zip_entries(plugins_zip, pkg1_entries)

    # 4. Paquete 2: Gems especializados para Gemini Web
    web_zip = release_dir / f"gemini-skills-web-gems-v{version}.zip"
    pkg2_entries = collect_dir_entries(web_dir, "gemini-web")
    write_zip_entries(web_zip, pkg2_entries)

    # 5. Paquete 3: Estructura plana estándar agentskills.io / Claude Code
    agentskills_zip = release_dir / f"gemini-skills-agentskills-v{version}.zip"
    pkg3_entries: list[tuple[Path, str]] = []
    skills_count = 0
    agents_count = 0
    suites_count = len(list(plugins_dir.glob("*/plugin.json")))

    for skill_md in sorted(plugins_dir.glob("*/skills/*/SKILL.md")):
        skill_dir = skill_md.parent
        skills_count += 1
        pkg3_entries.extend(collect_dir_entries(skill_dir, f"skills/{skill_dir.name}"))

    for agent_md in sorted(plugins_dir.glob("*/agents/*.md")):
        agents_count += 1
        pkg3_entries.append((agent_md, f"agents/{agent_md.name}"))

    for rel_file in ("AGENTS.md", "README.md", "CHANGELOG.md", "LICENSE"):
        p = repo_root / rel_file
        if p.is_file():
            pkg3_entries.append((p, rel_file))
    write_zip_entries(agentskills_zip, pkg3_entries)

    # 6. Checksums SHA-256 y notas de release
    zips = [plugins_zip, web_zip, agentskills_zip]
    checksums: list[tuple[str, str, int]] = []
    for z in zips:
        checksums.append((sha256_file(z), z.name, z.stat().st_size))

    sums_text = "\n".join(f"{digest}  {fname}" for digest, fname, _ in checksums) + "\n"
    (release_dir / "SHA256SUMS.txt").write_text(sums_text, encoding="utf-8")

    notes = build_release_notes(version, suites_count, agents_count, skills_count, checksums)
    (release_dir / "RELEASE_NOTES.md").write_text(notes, encoding="utf-8")

    print(f"=== RELEASE v{version} COMPILADO EN {release_dir} ===")
    for digest, fname, size in checksums:
        print(f"  [ZIP] {fname} ({size / 1024:.1f} KB) SHA256={digest[:16]}...")
    print("  [OK ] SHA256SUMS.txt y RELEASE_NOTES.md generados.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
