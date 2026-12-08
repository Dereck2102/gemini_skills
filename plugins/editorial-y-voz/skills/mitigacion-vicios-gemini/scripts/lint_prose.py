#!/usr/bin/env python3
"""Linter determinista de prosa bilingüe (ES/EN) contra muletillas y patrones artificiales de IA.

Uso:
    python lint_prose.py RUTA_ARCHIVO [--json reporte.json]

Ignora automáticamente bloques de código cercados (```...```), frontmatter YAML inicial
y líneas de cita Markdown (`> ...`), además de enmascarar citas textuales entrecomilladas
(`"..."`, `«...»`, `“...”`, `'...'`) para no penalizar palabras literales citadas de terceros.

Detecta:
1. Aperturas y cierres rituales serviles (ES/EN).
2. Muletillas de relleno y transiciones huecas.
3. Énfasis vacío sin evidencia y léxico cliché ("slop words" ES/EN).
4. Falsos contrastes teatrales ("No es solo X, es Y" / "It's not just X, it's Y").
5. Sobrecarga de formato ornamental (exceso de emojis, rayas largas repetidas o listas clónicas).
6. Uniformidad metronómica de longitud oracional (coeficiente de variación muy bajo en párrafos largos).
"""
from __future__ import annotations

import argparse
import json
import math
import re
import sys
from pathlib import Path

QUOTED_SPAN_RE = re.compile(
    r'("[^"\n]{2,600}"|«[^»]{2,600}»|“[^”]{2,600}”|‘[^’\n]{2,600}’|(?:^|(?<=[\s(]))\'[^\'\n]{2,600}\'(?=[.,;:!?\s)]|$))'
)
EMOJI_RE = re.compile(
    r"[\U0001F300-\U0001FAFF\u2600-\u26FF\u2700-\u27BF]"
)
CLONE_BULLET_RE = re.compile(r"^\s*[-*]\s+\*\*[^*]{2,45}:\*\*\s+")

PATTERNS: list[tuple[str, str, re.Pattern[str]]] = [
    (
        "apertura_ritual",
        "Apertura servil o ritual innecesaria",
        re.compile(
            r"^\s*(?:¡?claro(?:\s+que\s+s[íi])?!|¡?por\s+supuesto!|¡?excelente\s+(?:pregunta|punto)!|"
            r"aqu[íi]\s+tienes\b|a\s+continuaci[óo]n\s+te\s+(?:presento|muestro)|"
            r"certainly!|great\s+question!|let'?s\s+dive\s+(?:right\s+)?in\b|here'?s\s+a\s+breakdown\b)",
            re.IGNORECASE,
        ),
    ),
    (
        "cierre_ritual",
        "Cierre genérico o resumen redundante",
        re.compile(
            r"(?:¿\s*|\b)(?:quieres\s+que\s+profundice|te\s+gustar[íi]a\s+que\s+profundice|"
            r"hay\s+algo\s+m[áa]s\s+en\s+lo\s+que\s+pueda\s+ayudarte)\b|"
            r"\b(?:espero\s+que\s+(?:esto\s+)?te\s+sea\s+de\s+utilidad|"
            r"no\s+dudes\s+en\s+preguntar|i\s+hope\s+this\s+helps|"
            r"let\s+me\s+know\s+if\s+you'?d\s+like\s+me\s+to\s+elaborate)\b",
            re.IGNORECASE,
        ),
    ),
    (
        "relleno_transicion",
        "Muletilla de relleno o cliché temporal",
        re.compile(
            r"\b(?:cabe\s+(?:mencionar|destacar|señalar|resaltar)|es\s+importante\s+(?:destacar|mencionar|señalar|recordar)\s+que|"
            r"en\s+el\s+(?:vertiginoso\s+)?(?:mundo|panorama|entorno)\s+(?:tecnol[óo]gico\s+)?actual|en\s+la\s+era\s+digital|"
            r"it\s+is\s+(?:worth\s+noting|important\s+to\s+note)\s+that|in\s+today'?s\s+fast-paced\s+(?:world|landscape))\b",
            re.IGNORECASE,
        ),
    ),
    (
        "enfasis_vacio",
        "Énfasis vacío (sustituir por consecuencia concreta, salvo término técnico real)",
        re.compile(
            r"\b(?:es\s+(?:crucial|vital|imprescindible|imperativo)\b|sin\s+lugar\s+a\s+dudas|indudablemente|"
            r"it\s+is\s+(?:crucial|paramount|pivotal)\b|undoubtedly)\b",
            re.IGNORECASE,
        ),
    ),
    (
        "lexico_cliche_ia",
        "Léxico o metáfora desgastada frecuente en prosa generativa",
        re.compile(
            r"\b(?:sumergir(?:nos|se|te)\s+en|tapiz\s+de|un\s+testamento\s+de|"
            r"delve\s+into|rich\s+tapestry|serves?\s+as\s+a\s+testament\s+to|unlock\s+the\s+full\s+potential)\b",
            re.IGNORECASE,
        ),
    ),
    (
        "contraste_teatral",
        "Contraste binario teatral ('No es solo X, es Y')",
        re.compile(
            r"\b(?:no\s+es\s+solo\s+[^,.;]{3,60},\s*(?:sino\s+(?:también\s+)?|es\s+)|"
            r"no\s+se\s+trata\s+solo\s+de\s+[^,.;]{3,60},\s*sino\s+de|"
            r"it'?s\s+not\s+just\s+[^,.;—-]{3,60}(?:,|—|--)\s*it'?s)\b",
            re.IGNORECASE,
        ),
    ),
]


def strip_protected_zones(raw: str) -> list[tuple[int, str]]:
    """Devuelve lista (num_linea_1based, texto_sin_citas) excluyendo frontmatter, código y blockquotes."""
    lines = raw.splitlines()
    start_idx = 0
    if lines and lines[0].strip() == "---":
        for i in range(1, len(lines)):
            if lines[i].strip() == "---":
                start_idx = i + 1
                break

    in_fence = False
    cleaned: list[tuple[int, str]] = []
    for idx in range(start_idx, len(lines)):
        ln = lines[idx]
        if ln.strip().startswith("```"):
            in_fence = not in_fence
            continue
        if in_fence or ln.lstrip().startswith(">"):
            continue
        # Enmascara código inline y citas entrecomilladas
        masked = re.sub(r"`[^`]+`", " [CODE] ", ln)
        masked = QUOTED_SPAN_RE.sub(" [QUOTE] ", masked)
        cleaned.append((idx + 1, masked))
    return cleaned


def analyze_rhythm(prose_lines: list[str]) -> dict[str, float | int | bool]:
    joined = " ".join(
        ln for ln in prose_lines if ln.strip() and not ln.lstrip().startswith(("#", "-", "*", "|", "1."))
    )
    sentences = [s.strip() for s in re.split(r"[.!?]+(?:\s+|$)", joined) if len(s.split()) >= 4]
    if len(sentences) < 6:
        return {"sentence_count": len(sentences), "mean_words": 0.0, "cv": 0.0, "metronomic_warning": False}
    lengths = [len(s.split()) for s in sentences]
    mean = sum(lengths) / len(lengths)
    variance = sum((x - mean) ** 2 for x in lengths) / len(lengths)
    cv = math.sqrt(variance) / mean if mean > 0 else 0.0
    return {
        "sentence_count": len(sentences),
        "mean_words": round(mean, 1),
        "cv": round(cv, 2),
        "metronomic_warning": cv < 0.22,
    }


def main() -> int:
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8", errors="replace")

    ap = argparse.ArgumentParser(description="Audita vicios retóricos y patrones IA en archivos de texto/Markdown.")
    ap.add_argument("target_file", help="Ruta al archivo .md o .txt a revisar")
    ap.add_argument("--json", dest="json_out", help="Guardar reporte JSON detallado")
    args = ap.parse_args()

    path = Path(args.target_file)
    if not path.is_file():
        print(f"Error: no existe {path}", file=sys.stderr)
        return 2

    raw = path.read_text(encoding="utf-8")
    lines = strip_protected_zones(raw)

    findings: list[dict[str, object]] = []
    em_dash_count = 0
    emoji_count = 0
    clone_bullet_streak = 0
    max_clone_streak = 0

    for line_no, text in lines:
        em_dash_count += text.count("—")
        emoji_count += len(EMOJI_RE.findall(text))

        if CLONE_BULLET_RE.match(text):
            clone_bullet_streak += 1
            max_clone_streak = max(max_clone_streak, clone_bullet_streak)
        elif text.strip():
            clone_bullet_streak = 0

        for code, desc, regex in PATTERNS:
            for m in regex.finditer(text):
                findings.append(
                    {
                        "line": line_no,
                        "category": code,
                        "description": desc,
                        "match": m.group(0).strip(),
                    }
                )

    prose_only = [t for _, t in lines]
    word_count = sum(len(t.split()) for t in prose_only)
    rhythm = analyze_rhythm(prose_only)

    style_warnings: list[str] = []
    if word_count > 100 and (em_dash_count / max(word_count, 1)) * 100 > 1.8:
        style_warnings.append(
            f"Densidad elevada de rayas largas '—' ({em_dash_count} en ~{word_count} palabras); revisa si actúan como muleta sintáctica."
        )
    if emoji_count > 3:
        style_warnings.append(f"Se detectaron {emoji_count} emojis fuera de código/citas; verifica si el formato los exige.")
    if max_clone_streak >= 5:
        style_warnings.append(
            f"Racha de {max_clone_streak} viñetas consecutivas con molde clónico '**Título:** explicación'."
        )
    if rhythm["metronomic_warning"]:
        style_warnings.append(
            f"Ritmo metronómico detectado ({rhythm['sentence_count']} oraciones, media {rhythm['mean_words']} palabras, CV={rhythm['cv']} < 0.22); varía longitud sintáctica."
        )

    print(f"=== AUDITORÍA ANTISLOP: {path.name} (~{word_count} palabras analizables) ===")
    print(f"Hallazgos léxicos/estructurales : {len(findings)}")
    for f in findings:
        print(f"  [L{f['line']}] ({f['category']}) '{f['match']}' -> {f['description']}")
    if style_warnings:
        print(f"Avisos de cadencia y formato ({len(style_warnings)}):")
        for w in style_warnings:
            print(f"  - {w}")
    if not findings and not style_warnings:
        print("[OK] Sin muletillas, aperturas rituales ni anomalías rítmicas detectadas.")

    if args.json_out:
        Path(args.json_out).write_text(
            json.dumps(
                {
                    "file": str(path),
                    "analyzable_words": word_count,
                    "findings": findings,
                    "style_warnings": style_warnings,
                    "rhythm": rhythm,
                },
                ensure_ascii=False,
                indent=2,
            ),
            encoding="utf-8",
        )

    return 1 if findings else 0


if __name__ == "__main__":
    sys.exit(main())
