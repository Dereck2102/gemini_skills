#!/usr/bin/env python3
"""Suite de pruebas automatizadas para todos los validadores, linters, compilador e instalador."""
from __future__ import annotations

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
AUDIT_ROOT_SCRIPT = REPO_ROOT / "scripts" / "audit_catalog.py"
AUDIT_SKILL_SCRIPT = (
    REPO_ROOT / "plugins" / "nucleo-sistema" / "skills" / "gobernanza-de-skills" / "scripts" / "audit_catalog.py"
)
BUILD_GEMS_SCRIPT = REPO_ROOT / "scripts" / "build_web_gems.py"
INSTALL_SCRIPT = REPO_ROOT / "scripts" / "install_local.py"
WCAG_SCRIPT = (
    REPO_ROOT / "plugins" / "ingenieria-software" / "skills" / "website-to-design-md" / "scripts" / "validate_design_tokens.py"
)
CITATIONS_SCRIPT = (
    REPO_ROOT / "plugins" / "investigacion-y-estrategia" / "skills" / "auditor-academico" / "scripts" / "check_citations.py"
)
PROSE_SCRIPT = (
    REPO_ROOT / "plugins" / "editorial-y-voz" / "skills" / "mitigacion-vicios-gemini" / "scripts" / "lint_prose.py"
)


class TestCatalogAndScripts(unittest.TestCase):
    def test_audit_catalog_strict_and_parity(self) -> None:
        self.assertEqual(
            AUDIT_ROOT_SCRIPT.read_bytes(),
            AUDIT_SKILL_SCRIPT.read_bytes(),
            "Las dos copias de audit_catalog.py deben permanecer idénticas.",
        )
        res = subprocess.run(
            [sys.executable, str(AUDIT_ROOT_SCRIPT), "--root", str(REPO_ROOT / "plugins"), "--strict-warnings"],
            capture_output=True,
            text=True,
            encoding="utf-8",
        )
        self.assertEqual(res.returncode, 0, msg=res.stdout + res.stderr)
        self.assertIn("6 plugins · 8 subagentes · 26 skills · 0 errores · 0 avisos", res.stdout)

    def test_check_citations_numbered_dot_and_cross_entry_orphan(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            doc = Path(tmp) / "manuscript.md"
            doc.write_text(
                "Según [1] y [3], además de (Smith, 2020) y Bloom et al. (2015).\n\n"
                "## Referencias\n"
                "1. Bloom, N., Liang, J. (2015). Study. https://doi.org/10.1093/qje/qju032\n"
                "2. Smith, A. (2018). Otro año.\n"
                "3. Jones, B. (2020). Otro autor.\n",
                encoding="utf-8",
            )
            out_json = Path(tmp) / "rep.json"
            res = subprocess.run(
                [sys.executable, str(CITATIONS_SCRIPT), str(doc), "--json", str(out_json)],
                capture_output=True,
                text=True,
                encoding="utf-8",
            )
            self.assertEqual(res.returncode, 1, "Debe fallar al detectar a Smith (2020) como huérfana")
            data = json.loads(out_json.read_text(encoding="utf-8"))
            self.assertEqual(data["potential_orphan_author_year_citations"], ["Smith (2020)"])
            self.assertEqual(data["missing_numeric_bibliography_entries"], [])

    def test_lint_prose_protects_single_and_double_quotes_and_keeps_contractions(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            clean = Path(tmp) / "clean.md"
            clean.write_text(
                "We don't ship untested code because it's risky. "
                "Como escribió Juan: '¡Claro! Es crucial revisar eso hoy.' "
                'Y Ana añadió: "¡Excelente pregunta!".\n',
                encoding="utf-8",
            )
            res_clean = subprocess.run(
                [sys.executable, str(PROSE_SCRIPT), str(clean)],
                capture_output=True,
                text=True,
                encoding="utf-8",
            )
            self.assertEqual(res_clean.returncode, 0, msg=res_clean.stdout)

            sloppy = Path(tmp) / "sloppy.md"
            sloppy.write_text(
                "¡Claro! En el mundo actual cabe destacar que esto no es solo un script, es una revolución.\n",
                encoding="utf-8",
            )
            res_sloppy = subprocess.run(
                [sys.executable, str(PROSE_SCRIPT), str(sloppy)],
                capture_output=True,
                text=True,
                encoding="utf-8",
            )
            self.assertEqual(res_sloppy.returncode, 1)

    def test_validate_design_tokens_wcag_math(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            design = Path(tmp) / "DESIGN.md"
            design.write_text(
                "# DESIGN — Demo\n"
                "- Primario: `#000000` sobre `#FFFFFF`\n"
                "- Bajo contraste: `#999999` sobre `#FFFFFF`\n",
                encoding="utf-8",
            )
            out_json = Path(tmp) / "wcag.json"
            res = subprocess.run(
                [sys.executable, str(WCAG_SCRIPT), str(design), "--json", str(out_json)],
                capture_output=True,
                text=True,
                encoding="utf-8",
            )
            self.assertEqual(res.returncode, 0)
            data = json.loads(out_json.read_text(encoding="utf-8"))
            self.assertEqual(data["contrast_pairs"][0]["ratio"], 21.0)
            self.assertEqual(data["contrast_pairs"][0]["normal_text"], "AAA")
            self.assertTrue(data["contrast_pairs"][1]["normal_text"].startswith("FAIL"))

    def test_install_local_handles_same_second_collision_and_preserves_third_party(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            cfg = Path(tmp) / "config"
            bkp = Path(tmp) / "backups"
            (cfg / "plugins" / "firebase").mkdir(parents=True)
            (cfg / "plugins" / "firebase" / "plugin.json").write_text('{"name":"firebase"}', encoding="utf-8")
            (cfg / "skills" / "invariables").mkdir(parents=True)
            (cfg / "skills" / "invariables" / "SKILL.md").write_text("old", encoding="utf-8")
            (cfg / "skills" / "custom-user-skill").mkdir(parents=True)
            (cfg / "skills" / "custom-user-skill" / "SKILL.md").write_text("keep", encoding="utf-8")
            (cfg / "config.json").write_text('{"secret":true}', encoding="utf-8")

            for _ in range(2):
                res = subprocess.run(
                    [
                        sys.executable,
                        str(INSTALL_SCRIPT),
                        "--config-dir",
                        str(cfg),
                        "--backup-root",
                        str(bkp),
                        "--apply",
                    ],
                    capture_output=True,
                    text=True,
                    encoding="utf-8",
                )
                self.assertEqual(res.returncode, 0, msg=res.stdout + res.stderr)

            self.assertTrue((cfg / "plugins" / "firebase" / "plugin.json").is_file())
            self.assertTrue((cfg / "skills" / "custom-user-skill" / "SKILL.md").is_file())
            self.assertFalse((cfg / "skills" / "invariables").exists())
            self.assertEqual((cfg / "config.json").read_text(encoding="utf-8"), '{"secret":true}')
            self.assertEqual(len(list(bkp.glob("backup_*"))), 2)

    def test_build_web_gems_within_budget(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "web"
            res = subprocess.run(
                [
                    sys.executable,
                    str(BUILD_GEMS_SCRIPT),
                    "--plugins-dir",
                    str(REPO_ROOT / "plugins"),
                    "--out-dir",
                    str(out),
                ],
                capture_output=True,
                text=True,
                encoding="utf-8",
            )
            self.assertEqual(res.returncode, 0, msg=res.stdout + res.stderr)
            self.assertEqual(len(list(out.glob("*/INSTRUCCIONES_SISTEMA.md"))), 6)


if __name__ == "__main__":
    unittest.main()
