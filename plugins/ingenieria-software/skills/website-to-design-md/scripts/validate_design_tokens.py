#!/usr/bin/env python3
"""Valida tokens HEX y calcula relaciones de contraste WCAG 2.2 AA/AAA en un archivo DESIGN.md.

Uso:
    python validate_design_tokens.py RUTA_DESIGN.md [--json salida.json]

Analiza:
1. Todos los códigos de color hexadecimales (#RGB, #RRGGBB) presentes en el documento.
2. Pares explícitos de contraste con el patrón `#HEX1 sobre #HEX2` o `#HEX1 on #HEX2`
   (con o sin backticks), calculando luminancia relativa exacta según WCAG 2.x:
   - Texto normal AA >= 4.5:1 (AAA >= 7.0:1)
   - Texto grande / UI AA >= 3.0:1 (AAA >= 4.5:1)
3. Marcadores sin completar (`<nombre del sitio>`, `<ratio y nivel WCAG>`) pendientes en la plantilla.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

HEX_RE = re.compile(r"#(?:[0-9a-fA-F]{6}|[0-9a-fA-F]{3})\b")
PAIR_RE = re.compile(
    r"(?P<label>[-*\wÁÉÍÓÚáéíóúñÑ /()]+?):\s*`?(?P<fg>#(?:[0-9a-fA-F]{6}|[0-9a-fA-F]{3}))`?\s+"
    r"(?:sobre|on|vs)\s+`?(?P<bg>#(?:[0-9a-fA-F]{6}|[0-9a-fA-F]{3}))`?",
    re.IGNORECASE,
)
PLACEHOLDER_RE = re.compile(r"<(?:nombre del sitio|URL\(s\)|AAAA-MM-DD|ancho×alto|ratio y nivel WCAG)>")


def hex_to_rgb(h: str) -> tuple[int, int, int]:
    raw = h.lstrip("#")
    if len(raw) == 3:
        raw = "".join(c * 2 for c in raw)
    return int(raw[0:2], 16), int(raw[2:4], 16), int(raw[4:6], 16)


def relative_luminance(rgb: tuple[int, int, int]) -> float:
    channels = []
    for c in rgb:
        s = c / 255.0
        channels.append(s / 12.92 if s <= 0.04045 else ((s + 0.055) / 1.055) ** 2.4)
    return 0.2126 * channels[0] + 0.7152 * channels[1] + 0.0722 * channels[2]


def contrast_ratio(fg_hex: str, bg_hex: str) -> float:
    l1 = relative_luminance(hex_to_rgb(fg_hex))
    l2 = relative_luminance(hex_to_rgb(bg_hex))
    lighter, darker = max(l1, l2), min(l1, l2)
    return round((lighter + 0.05) / (darker + 0.05), 2)


def classify_wcag(ratio: float) -> dict[str, str]:
    normal = "AAA" if ratio >= 7.0 else ("AA" if ratio >= 4.5 else "FAIL (<4.5:1)")
    large_ui = "AAA" if ratio >= 4.5 else ("AA" if ratio >= 3.0 else "FAIL (<3.0:1)")
    return {"normal_text": normal, "large_or_ui": large_ui}


def main() -> int:
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8", errors="replace")

    ap = argparse.ArgumentParser(description="Audita tokens de color y contraste WCAG en DESIGN.md.")
    ap.add_argument("design_md", help="Ruta al archivo DESIGN.md")
    ap.add_argument("--json", dest="json_out", help="Guardar resultado estructurado en JSON")
    args = ap.parse_args()

    path = Path(args.design_md)
    if not path.is_file():
        print(f"Error: no existe {path}", file=sys.stderr)
        return 2

    text = path.read_text(encoding="utf-8")
    tokens = sorted({m.upper() for m in HEX_RE.findall(text)})
    placeholders = PLACEHOLDER_RE.findall(text)

    pairs = []
    for m in PAIR_RE.finditer(text):
        label = m.group("label").lstrip("-* ").strip()
        fg = m.group("fg").upper()
        bg = m.group("bg").upper()
        ratio = contrast_ratio(fg, bg)
        wcag = classify_wcag(ratio)
        pairs.append(
            {
                "label": label,
                "foreground": fg,
                "background": bg,
                "ratio": ratio,
                "normal_text": wcag["normal_text"],
                "large_or_ui": wcag["large_or_ui"],
            }
        )

    print(f"Archivo: {path}")
    print(f"Colores HEX únicos detectados: {len(tokens)} -> {', '.join(tokens) if tokens else '(ninguno)'}")
    if placeholders:
        print(f"AVISO: Marcadores de plantilla sin rellenar ({len(placeholders)}): {sorted(set(placeholders))}")

    if pairs:
        print("\n=== AUDITORÍA DE CONTRASTE WCAG 2.2 ===")
        for p in pairs:
            print(
                f"  - {p['label']}: {p['foreground']} sobre {p['background']} -> "
                f"{p['ratio']:.2f}:1 [Texto normal: {p['normal_text']} | UI/Texto grande: {p['large_or_ui']}]"
            )
    else:
        print("\nAVISO: No se encontraron pares con formato 'Rol: #HEX sobre #HEX' para calcular contraste.")

    if args.json_out:
        Path(args.json_out).write_text(
            json.dumps(
                {"file": str(path), "unique_hex_tokens": tokens, "unfilled_placeholders": placeholders, "contrast_pairs": pairs},
                ensure_ascii=False,
                indent=2,
            ),
            encoding="utf-8",
        )

    return 1 if placeholders else 0


if __name__ == "__main__":
    sys.exit(main())

