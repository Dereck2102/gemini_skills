#!/usr/bin/env python3
"""Auditor estructural determinista de citas, entradas bibliográficas y sintaxis DOI en manuscritos.

Uso:
    python check_citations.py RUTA_MANUSCRITO [--json reporte.json]

Analiza archivos .md, .txt o .tex para:
1. Extraer y validar sintaxis de todos los DOIs (estándar ISO 26324: `10.<4+ dígitos>/<sufijo>`),
   alertando DOIs truncados, con caracteres inválidos o sospechosos de relleno (`10.1234/...`, `10.xxxx/...`).
2. Detectar el estilo predominante de citas en el cuerpo:
   - Autor-año tipo APA/Harvard: `(Apellido, 2021)`, `(Apellido et al., 2020a)`, `Apellido (2019)`
   - Numérico tipo IEEE/Vancouver: `[1]`, `[2, 5]`, `[3-6]`
   - Claves LaTeX: `\\cite{clave1,clave2}`
3. Separar la sección de Referencias / Bibliografía (si existe en el archivo) y cruzar:
   - Citas en el cuerpo que parecen no tener entrada correspondiente en la bibliografía (posibles huérfanas).
   - Números de cita IEEE salteados o fuera de rango.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

DOI_CANDIDATE_RE = re.compile(
    r"(?:https?://(?:dx\.)?doi\.org/|doi:\s*)(10\.[^\s\]>\"']+)|\b(10\.\d{4,9}/[^\s\]>\"']+)",
    re.IGNORECASE,
)
VALID_DOI_RE = re.compile(r"^10\.\d{4,9}/[-._;()/:A-Za-z0-9]+$")
PLACEHOLDER_DOI_RE = re.compile(r"^10\.(?:0000|1111|1234|9999|xxxx)/|example|placeholder", re.IGNORECASE)

BIB_HEADER_RE = re.compile(
    r"^\s*(?:#{1,3}\s*|\\section\*?\{)?(?:referencias|referencias bibliogr[áa]ficas|bibliograf[íi]a|references|bibliography|works cited)\b",
    re.IGNORECASE | re.MULTILINE,
)

PAREN_AUTHOR_YEAR_RE = re.compile(
    r"\(([A-ZÁÉÍÓÚÑ][A-Za-zÁÉÍÓÚáéíóúñÑ'-]+(?:\s+(?:et\s+al\.|(?:&|y|and)\s+[A-ZÁÉÍÓÚÑ][A-Za-zÁÉÍÓÚáéíóúñÑ'-]+))?),\s*(\d{4}[a-z]?)\)"
)
PAREN_BLOCK_RE = re.compile(r"\(([^()\n]{4,240})\)")
SEGMENT_AUTHOR_YEAR_RE = re.compile(
    r"(?:^(?:véase|ver|see|cf\.|e\.g\.,?)\s+)?([A-ZÁÉÍÓÚÑ][A-Za-zÁÉÍÓÚáéíóúñÑ'-]+(?:\s+(?:de\s+la|de|del|van|von)\s+[A-ZÁÉÍÓÚÑ][A-Za-zÁÉÍÓÚáéíóúñÑ'-]+)?)"
    r"(?:\s+et\s+al\.?|\s*(?:&|y|and)\s*[A-ZÁÉÍÓÚÑ][A-Za-zÁÉÍÓÚáéíóúñÑ'-]+)?,\s*(\d{4}[a-z]?)\b",
    re.IGNORECASE,
)
NARRATIVE_AUTHOR_YEAR_RE = re.compile(
    r"\b([A-ZÁÉÍÓÚÑ][A-Za-zÁÉÍÓÚáéíóúñÑ'-]+)(?:\s+et\s+al\.|\s+(?:y|and|&)\s+[A-ZÁÉÍÓÚÑ][A-Za-zÁÉÍÓÚáéíóúñÑ'-]+)?\s+\((\d{4}[a-z]?)\)"
)
IEEE_BRACKET_RE = re.compile(r"\[(\d+(?:\s*[-–,]\s*\d+)*)\]")
LATEX_CITE_RE = re.compile(r"\\cite[a-zA-Z]*\*?\{([^}]+)\}")


def clean_doi(raw: str) -> str:
    raw = raw.rstrip(".,;:]>\"'")
    while raw.endswith(")") and raw.count(")") > raw.count("("):
        raw = raw[:-1].rstrip(".,;:]>\"'")
    return raw


def parse_bib_entries(bib_text: str) -> list[str]:
    entries: list[str] = []
    current: list[str] = []
    entry_start_re = re.compile(r"^(?:[-*•]\s+|(?:\[\d+\]|\d+\.)\s+)")

    def flush() -> None:
        if current:
            entries.append(" ".join(current))
            current.clear()

    for raw_ln in bib_text.splitlines():
        ln = raw_ln.strip()
        if not ln or ln.startswith("#"):
            flush()
            continue
        if entry_start_re.match(ln):
            flush()
            current.append(ln)
        elif current:
            current.append(ln)
        else:
            current.append(ln)
    flush()
    return entries


def expand_ieee(expr: str) -> list[int]:
    nums: list[int] = []
    for part in expr.split(","):
        part = part.strip()
        if "-" in part or "–" in part:
            bounds = re.split(r"[-–]", part)
            if len(bounds) == 2 and bounds[0].strip().isdigit() and bounds[1].strip().isdigit():
                lo, hi = int(bounds[0]), int(bounds[1])
                if lo <= hi and (hi - lo) <= 200:
                    nums.extend(range(lo, hi + 1))
        elif part.isdigit():
            nums.append(int(part))
    return nums


def extract_first_surname(author_chunk: str) -> str:
    first = re.split(r"\s+(?:et\s+al\.?|&|(?:y|and)\b)", author_chunk.strip(), flags=re.IGNORECASE)[0].strip()
    return first.lower()


def main() -> int:
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8", errors="replace")

    ap = argparse.ArgumentParser(description="Verifica consistencia estructural de citas, bibliografía y DOIs.")
    ap.add_argument("manuscript", help="Ruta al documento (.md, .txt, .tex)")
    ap.add_argument("--json", dest="json_out", help="Guardar salida JSON en esta ruta")
    args = ap.parse_args()

    path = Path(args.manuscript)
    if not path.is_file():
        print(f"Error: no existe el archivo {path}", file=sys.stderr)
        return 2

    full_text = path.read_text(encoding="utf-8")
    bib_match = BIB_HEADER_RE.search(full_text)
    if bib_match:
        body_text = full_text[: bib_match.start()]
        bib_text = full_text[bib_match.end() :].strip()
    else:
        body_text = full_text
        bib_text = ""

    # 1. Extraer y auditar DOIs en todo el documento
    valid_dois: list[str] = []
    suspicious_dois: list[dict[str, str]] = []
    seen_dois: set[str] = set()
    for m in DOI_CANDIDATE_RE.finditer(full_text):
        raw = clean_doi(m.group(1) or m.group(2))
        key = raw.lower()
        if key in seen_dois:
            continue
        seen_dois.add(key)
        if PLACEHOLDER_DOI_RE.search(raw):
            suspicious_dois.append({"doi": raw, "reason": "DOI de ejemplo/placeholder sospechoso"})
        elif not VALID_DOI_RE.match(raw):
            suspicious_dois.append({"doi": raw, "reason": "sintaxis DOI malformada (ISO 26324)"})
        else:
            valid_dois.append(raw)

    # 2. Extraer citas en el cuerpo
    author_year_cites: set[tuple[str, str]] = set()
    for m in PAREN_AUTHOR_YEAR_RE.finditer(body_text):
        author_year_cites.add((extract_first_surname(m.group(1)), m.group(2)[:4]))
    for block in PAREN_BLOCK_RE.finditer(body_text):
        for seg in block.group(1).split(";"):
            m_seg = SEGMENT_AUTHOR_YEAR_RE.search(seg.strip())
            if m_seg and m_seg.group(1)[0].isupper():
                author_year_cites.add((extract_first_surname(m_seg.group(1)), m_seg.group(2)[:4]))
    for m in NARRATIVE_AUTHOR_YEAR_RE.finditer(body_text):
        author_year_cites.add((m.group(1).lower(), m.group(2)[:4]))

    ieee_nums: set[int] = set()
    for m in IEEE_BRACKET_RE.finditer(body_text):
        ieee_nums.update(expand_ieee(m.group(1)))

    latex_keys: set[str] = set()
    for m in LATEX_CITE_RE.finditer(body_text):
        for k in m.group(1).split(","):
            if k.strip():
                latex_keys.add(k.strip())

    # 3. Cruzar contra sección de bibliografía si está presente
    orphan_author_year: list[str] = []
    bib_lines: list[str] = []
    bib_entries: list[str] = []
    missing_ieee_entries: list[int] = []

    if bib_text:
        bib_lines = [ln.strip() for ln in bib_text.splitlines() if ln.strip() and not ln.strip().startswith("#")]
        bib_entries = parse_bib_entries(bib_text)
        for surname, year in sorted(author_year_cites):
            # Comprueba que apellido y año coexistan en la MISMA entrada bibliográfica
            surname_re = re.compile(rf"\b{re.escape(surname)}\b", re.IGNORECASE)
            matched = any(surname_re.search(entry) and year in entry for entry in bib_entries)
            if not matched:
                orphan_author_year.append(f"{surname.title()} ({year})")

        if ieee_nums:
            bib_numbered = {
                int(m.group(1) or m.group(2))
                for entry in bib_entries
                for m in [re.match(r"^(?:\[(\d+)\]|(\d+)\.)\s+", entry)]
                if m
            }
            if bib_numbered:
                missing_ieee_entries = sorted(n for n in ieee_nums if n not in bib_numbered)

    report = {
        "file": str(path),
        "bibliography_section_found": bool(bib_match),
        "bibliography_nonempty_lines": len(bib_lines),
        "bibliography_entries_count": len(bib_entries),
        "author_year_citations_count": len(author_year_cites),
        "numeric_citations_count": len(ieee_nums),
        "latex_cite_keys_count": len(latex_keys),
        "valid_syntax_dois": valid_dois,
        "suspicious_or_malformed_dois": suspicious_dois,
        "potential_orphan_author_year_citations": orphan_author_year,
        "missing_numeric_bibliography_entries": missing_ieee_entries,
    }

    print(f"=== AUDITORÍA ESTRUCTURAL DE CITAS: {path.name} ===")
    print(f"Sección de bibliografía detectada : {'Sí' if bib_match else 'No'} ({len(bib_lines)} líneas con contenido)")
    print(
        f"Citas detectadas en cuerpo        : {len(author_year_cites)} autor-año · "
        f"{len(ieee_nums)} numéricas · {len(latex_keys)} claves LaTeX"
    )
    print(f"DOIs con sintaxis válida          : {len(valid_dois)}")
    if suspicious_dois:
        print(f"[ALERTA] DOIs malformados o placeholder ({len(suspicious_dois)}):")
        for d in suspicious_dois:
            print(f"  - {d['doi']} -> {d['reason']}")
    if orphan_author_year:
        print(f"[ALERTA] Citas autor-año sin entrada clara en bibliografía ({len(orphan_author_year)}):")
        for c in orphan_author_year:
            print(f"  - {c}")
    if missing_ieee_entries:
        print(f"[ALERTA] Citas numéricas sin entrada [N] en bibliografía: {missing_ieee_entries}")

    if args.json_out:
        Path(args.json_out).write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")

    has_alerts = bool(suspicious_dois or orphan_author_year or missing_ieee_entries)
    return 1 if has_alerts else 0


if __name__ == "__main__":
    sys.exit(main())
