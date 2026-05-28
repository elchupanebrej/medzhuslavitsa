#!/usr/bin/env python3
"""
CLI wrapper for Medžuslavica transliteration pipeline.

Supports all Slavic languages: Russian, Ukrainian, Belarusian, Bulgarian,
Serbian, Macedonian, Montenegrin, Church Slavonic, Polish, Czech, Slovak,
Croatian, Slovenian, Interslavic.

Usage:
    python skills/medzuslavica/scripts/transliterate.py -l russian "текст"
    python skills/medzuslavica/scripts/transliterate.py -l polish input.txt -o result.txt
    echo "текст" | python skills/medzuslavica/scripts/transliterate.py -l ukrainian

Or with PYTHONPATH set:
    PYTHONPATH=. python -m skills.medzuslavica.scripts.transliterate -l russian "текст"
"""

import argparse
import sys
from pathlib import Path


# Ensure src/ is on sys.path so interslavic package is importable
_try_paths = []
_try_paths.append((Path(__file__).resolve().parents[3] / "src") if "__file__" in dir() else None)
if not _try_paths[0]:
    _try_paths.append(Path.cwd() / "src")
    _try_paths.append(Path(sys.argv[0]).resolve().parent.parent.parent.parent / "src")

for p in _try_paths:
    if p and p.exists() and str(p) not in sys.path:
        sys.path.insert(0, str(p))


from interslavic.pipeline import TransliterationPipeline
from interslavic.transliterator_protocol import ASCIITransLiteratorProtocol


_cyrillic_langs: dict[str, type[ASCIITransLiteratorProtocol]] = {}
_latin_langs: dict[str, type[ASCIITransLiteratorProtocol]] = {}


def _load_registry():
    if _cyrillic_langs or _latin_langs:
        return
    from interslavic.cyrillic_to_ascii import (
        russian,
        ukrainian,
        belorussian,
        bolgarian,
        serbian,
        makedonian,
        montenegrian,
        church_slavonic,
    )
    from interslavic.latin_to_ascii import (
        polish,
        czech,
        slovak,
        croatian,
        slovenian,
        interslavic,
    )

    _cyrillic_langs.update({
        "russian": russian.RussianToMedzhuslavicaASCIITransliterator,
        "ukrainian": ukrainian.UkrainianToMedzhuslavicaASCIITransliterator,
        "belorussian": belorussian.BelorussianToMedzhuslavicaASCIITransliterator,
        "bolgarian": bolgarian.BolgarianToMedzhuslavicaASCIITransliterator,
        "serbian": serbian.SerbianToMedzhuslavicaASCIITransliterator,
        "makedonian": makedonian.MakedonianToMedzhuslavicaASCIITransliterator,
        "montenegrian": montenegrian.MontenegrianToMedzhuslavicaASCIITransliterator,
        "church_slavonic": church_slavonic.ChurchSlavonicToMedzhuslavicaASCIITransliterator,
    })
    _latin_langs.update({
        "polish": polish.PolishToMedzhuslavicaASCIITransliterator,
        "czech": czech.CzechToMedzhuslavicaASCIITransliterator,
        "slovak": slovak.SlovakToMedzhuslavicaASCIITransliterator,
        "croatian": croatian.CroatianToMedzhuslavicaASCIITransliterator,
        "slovenian": slovenian.SlovenianToMedzhuslavicaASCIITransliterator,
        "interslavic": interslavic.InterslavicToMedzhuslavicaASCIITransliterator,
    })


def _get_transliterator(lang: str) -> ASCIITransLiteratorProtocol:
    _load_registry()
    cls = _cyrillic_langs.get(lang) or _latin_langs.get(lang)
    if cls is None:
        msg = f"Unknown language '{lang}'. Supported: {', '.join(list(_cyrillic_langs) + list(_latin_langs))}"
        raise ValueError(msg)
    return cls()


def transliterate(text: str, lang: str, fmt: str = "unicode") -> str:
    pipeline = TransliterationPipeline(_get_transliterator(lang))
    result = pipeline.transliterate(text)
    return {
        "ascii": result.ascii,
        "ascii_compat": result.ascii_compact,
        "unicode": result.unicode,
    }.get(fmt, result.unicode)


def main():
    ap = argparse.ArgumentParser(description="Transliterate Slavic text to Medžuslavica")
    ap.add_argument("-l", "--language", required=True, help="Source language code")
    ap.add_argument(
        "-f", "--format",
        default="unicode",
        choices=["ascii", "ascii_compat", "unicode"],
        help="Output format",
    )
    ap.add_argument("-o", "--output", help="Output file (default: stdout)")
    ap.add_argument("text", nargs="*", help="Text to transliterate")

    args = ap.parse_args()

    if args.text:
        text = " ".join(args.text)
    elif not sys.stdin.isatty():
        text = sys.stdin.read()
    else:
        ap.print_help()
        sys.exit(1)

    try:
        result = transliterate(text.strip(), args.language, args.format)
    except ValueError as e:
        print(e, file=sys.stderr)
        sys.exit(1)

    if args.output:
        Path(args.output).write_text(result, encoding="utf-8")
    else:
        print(result)


if __name__ == "__main__":
    main()
