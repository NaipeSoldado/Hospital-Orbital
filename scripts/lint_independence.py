#!/usr/bin/env python3
"""Falla si un archivo normativo o de datos nombra un software consumidor (AC-IND, ADR-0006).

Uso: python scripts/lint_independence.py
Se buscan palabras completas: «Orbital», del nombre del proyecto, no coincide.
docs/reviews/ y docs/coordination/ son históricos y no se revisan.
"""
import re
import sys
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FORBIDDEN = ("orbita",)  # sin tildes
TARGETS = ("*.md", "*.yaml", "docs/*.md", "docs/decisions/*.md", "schema/**/*", "sources/**/*",
           "data/**/*", "packages/**/*", "releases/**/*", "exports/**/*")
SUFFIXES = {".md", ".yaml", ".yml", ".json", ".csv", ".txt", ".sql"}


def fold(text):
    decomposed = unicodedata.normalize("NFD", text.lower())
    return "".join(c for c in decomposed if not unicodedata.combining(c))


def lint(root=ROOT):
    pattern = re.compile(r"\b(" + "|".join(FORBIDDEN) + r")\b")
    paths = sorted({p for target in TARGETS for p in root.glob(target)
                    if p.is_file() and p.suffix.lower() in SUFFIXES})
    errors = []
    for path in paths:
        lines = path.read_text(encoding="utf-8", errors="replace").splitlines()
        for number, line in enumerate(lines, 1):
            match = pattern.search(fold(line))
            if match:
                errors.append(f"{path.relative_to(root).as_posix()}:{number}: nombra un consumidor ({match.group(1)})")
    return errors


def main():
    errors = lint()
    for error in errors:
        print(error, file=sys.stderr)
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
