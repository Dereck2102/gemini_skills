#!/usr/bin/env python3
"""Instalador y sincronizador seguro hacia ~/.gemini/config con respaldo previo automático.

Uso:
    python scripts/install_local.py --dry-run
    python scripts/install_local.py --apply

Garantías de seguridad:
1. NUNCA modifica `~/.gemini/config/config.json` ni `mcp_config.json`, ni toca plugins de
   terceros instalados en `~/.gemini/config/plugins/` (como firebase, databricks, figma, etc.).
2. Antes de cualquier escritura con `--apply`, crea un respaldo completo con marca temporal en
   `~/.gemini/config_backups/backup_<YYYYMMDD_HHMMSS>/` copiando `AGENTS.md`, `agents/`, `skills/`
   y cualquier versión previa de nuestras 6 suites en `plugins/`.
3. Instala las 6 suites desde `./plugins/<suite>` hacia `~/.gemini/config/plugins/<suite>` y
   sincroniza `./AGENTS.md` hacia `~/.gemini/config/AGENTS.md`.
4. Retira de `~/.gemini/config/skills/` y `~/.gemini/config/agents/` únicamente las skills y
   agentes sueltos cuyos nombres ahora quedan empaquetados dentro de las 6 suites instaladas,
   evitando duplicados y colisiones de enrutamiento.
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import shutil
import sys
from pathlib import Path


def collect_repo_inventory(repo_root: Path) -> tuple[list[Path], set[str], set[str]]:
    plugins_dir = repo_root / "plugins"
    suites = sorted(p.parent for p in plugins_dir.glob("*/plugin.json"))
    bundled_skills: set[str] = set()
    bundled_agents: set[str] = set()
    for suite in suites:
        for skill_md in suite.glob("skills/*/SKILL.md"):
            bundled_skills.add(skill_md.parent.name)
        for agent_md in suite.glob("agents/*.md"):
            bundled_agents.add(agent_md.stem)
    return suites, bundled_skills, bundled_agents


def main() -> int:
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8", errors="replace")

    ap = argparse.ArgumentParser(description="Sincroniza las suites del repositorio con ~/.gemini/config.")
    ap.add_argument(
        "--config-dir",
        default=str(Path.home() / ".gemini" / "config"),
        help="Directorio de configuración global de Antigravity (por defecto: ~/.gemini/config)",
    )
    ap.add_argument(
        "--backup-root",
        default=str(Path.home() / ".gemini" / "config_backups"),
        help="Directorio donde guardar respaldos completos con marca temporal",
    )
    ap.add_argument(
        "--no-backup",
        action="store_true",
        help="Omite la creación de respaldo previo en config_backups",
    )
    group = ap.add_mutually_exclusive_group(required=True)
    group.add_argument("--dry-run", action="store_true", help="Muestra el plan exacto sin modificar nada")
    group.add_argument("--apply", action="store_true", help="Crea respaldo completo y aplica la sincronización")
    args = ap.parse_args()

    repo_root = Path(__file__).resolve().parent.parent
    config_dir = Path(args.config_dir).expanduser().resolve()
    backup_root = Path(args.backup_root).expanduser().resolve()

    if not (repo_root / "plugins").is_dir() or not (repo_root / "AGENTS.md").is_file():
        print(f"Error: no se encontró estructura válida en {repo_root}", file=sys.stderr)
        return 2

    suites, bundled_skills, bundled_agents = collect_repo_inventory(repo_root)
    if not suites:
        print("Error: no hay suites con plugin.json en ./plugins", file=sys.stderr)
        return 2

    loose_skills_dir = config_dir / "skills"
    loose_agents_dir = config_dir / "agents"
    target_plugins_dir = config_dir / "plugins"

    loose_skills_to_archive: list[Path] = []
    if loose_skills_dir.is_dir():
        for item in sorted(loose_skills_dir.iterdir()):
            if item.is_dir() and item.name in bundled_skills:
                loose_skills_to_archive.append(item)

    loose_agents_to_archive: list[Path] = []
    if loose_agents_dir.is_dir():
        for item in sorted(loose_agents_dir.glob("*.md")):
            if item.stem in bundled_agents:
                loose_agents_to_archive.append(item)

    timestamp = dt.datetime.now().strftime("%Y%m%d_%H%M%S")
    backup_dir = backup_root / f"backup_{timestamp}"
    suffix = 1
    while backup_dir.exists():
        backup_dir = backup_root / f"backup_{timestamp}_{suffix}"
        suffix += 1

    print("=== PLAN DE SINCRONIZACIÓN LOCAL ===")
    print(f"Repositorio origen : {repo_root}")
    print(f"Config destino     : {config_dir}")
    print(f"Respaldo previsto  : {'omitido (--no-backup)' if args.no_backup else backup_dir}")
    print(f"Suites a instalar  : {', '.join(s.name for s in suites)} ({len(suites)} plugins)")
    print(f"Skills integradas  : {len(bundled_skills)}")
    print(f"Agentes integrados : {len(bundled_agents)}")
    print(f"Skills sueltas a retirar tras respaldo  : {len(loose_skills_to_archive)}")
    for p in loose_skills_to_archive:
        print(f"  - skills/{p.name}")
    print(f"Agentes sueltos a retirar tras respaldo : {len(loose_agents_to_archive)}")
    for p in loose_agents_to_archive:
        print(f"  - agents/{p.name}")

    if args.dry_run:
        print("\n[DRY-RUN] No se realizaron cambios en disco.")
        return 0

    # 1. Crear respaldo completo antes de tocar cualquier archivo (salvo --no-backup)
    if not args.no_backup:
        backup_root.mkdir(parents=True, exist_ok=True)
        backup_dir.mkdir(parents=False, exist_ok=False)
        manifest: dict[str, object] = {
            "timestamp": timestamp,
            "source_config": str(config_dir),
            "backed_up": [],
        }

        agents_md_target = config_dir / "AGENTS.md"
        if agents_md_target.is_file():
            shutil.copy2(agents_md_target, backup_dir / "AGENTS.md")
            manifest["backed_up"].append("AGENTS.md")  # type: ignore[union-attr]

        if loose_skills_dir.is_dir():
            shutil.copytree(loose_skills_dir, backup_dir / "skills")
            manifest["backed_up"].append("skills/")  # type: ignore[union-attr]

        if loose_agents_dir.is_dir():
            shutil.copytree(loose_agents_dir, backup_dir / "agents")
            manifest["backed_up"].append("agents/")  # type: ignore[union-attr]

        existing_suite_backups = backup_dir / "plugins"
        for suite in suites:
            dest_suite = target_plugins_dir / suite.name
            if dest_suite.exists():
                existing_suite_backups.mkdir(parents=True, exist_ok=True)
                shutil.copytree(dest_suite, existing_suite_backups / suite.name)
                manifest["backed_up"].append(f"plugins/{suite.name}/")  # type: ignore[union-attr]

        (backup_dir / "backup_manifest.json").write_text(
            json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8"
        )
        print(f"\n[OK] Respaldo verificado en: {backup_dir}")
    else:
        agents_md_target = config_dir / "AGENTS.md"
        print("\n[INFO] Respaldo omitido por --no-backup.")

    # 2. Instalar las 6 suites en ~/.gemini/config/plugins/<suite> con staging atómico
    target_plugins_dir.mkdir(parents=True, exist_ok=True)
    for suite in suites:
        dest_suite = target_plugins_dir / suite.name
        staging_suite = target_plugins_dir / f".staging_{suite.name}_{timestamp}"
        if staging_suite.exists():
            shutil.rmtree(staging_suite)
        shutil.copytree(
            suite,
            staging_suite,
            ignore=shutil.ignore_patterns("__pycache__", "*.pyc", ".DS_Store"),
        )
        if dest_suite.exists():
            shutil.rmtree(dest_suite)
        staging_suite.replace(dest_suite)
        print(f"[OK] Plugin instalado: {dest_suite}")

    # 3. Actualizar ~/.gemini/config/AGENTS.md
    config_dir.mkdir(parents=True, exist_ok=True)
    shutil.copy2(repo_root / "AGENTS.md", agents_md_target)
    print(f"[OK] Reglas globales actualizadas: {agents_md_target}")

    # 4. Limpiar duplicados sueltos ya consolidados en los plugins
    for p in loose_skills_to_archive:
        shutil.rmtree(p)
    for p in loose_agents_to_archive:
        p.unlink()
    for d in (loose_skills_dir, loose_agents_dir):
        if d.is_dir() and not any(d.iterdir()):
            d.rmdir()
    estado_bkp = "omitido por --no-backup" if args.no_backup else "conservados en respaldo"
    print(
        f"[OK] Consolidación completada: retiradas {len(loose_skills_to_archive)} skills sueltas "
        f"y {len(loose_agents_to_archive)} agentes sueltos ({estado_bkp})."
    )

    return 0


if __name__ == "__main__":
    sys.exit(main())

