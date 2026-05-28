#!/usr/bin/env python3
"""Batch transliterate UDHR files to Medžuslavica, preserving markdown structure."""

import re
import sys
from pathlib import Path

_src = (Path(__file__).resolve().parents[3] / "src")
if _src.exists() and str(_src) not in sys.path:
    sys.path.insert(0, str(_src))

from interslavic.pipeline import TransliterationPipeline


LANG_MAP = {
    "bel_cyrl.md": "belorussian",
    "bos_latn.md": "croatian",
    "bul_cyrl.md": "bolgarian",
    "ces_latn.md": "czech",
    "chu_cyrl.md": "church_slavonic",
    "cnr_latn.md": "croatian",  # Montenegrin Latin source; Cyrillic transliterator can't handle Latin
    "hrv_latn.md": "croatian",
    "isl_latn.md": "interslavic",
    "mkd_cyrl.md": "makedonian",
    "pol_latn.md": "polish",
    "rus_cyrl.md": "russian",
    "slk_latn.md": "slovak",
    "slv_latn.md": "slovenian",
    "srp_cyrl.md": "serbian",
    "srp_latn.md": "croatian",
    "ukr_cyrl.md": "ukrainian",
}


def _get_pipeline(lang: str):
    from interslavic.cyrillic_to_ascii import (
        russian, ukrainian, belorussian, bolgarian, serbian,
        makedonian, montenegrian, church_slavonic,
    )
    from interslavic.latin_to_ascii import (
        polish, czech, slovak, croatian, slovenian, interslavic,
    )
    registry = {
        "russian": russian.RussianToMedzhuslavicaASCIITransliterator,
        "ukrainian": ukrainian.UkrainianToMedzhuslavicaASCIITransliterator,
        "belorussian": belorussian.BelorussianToMedzhuslavicaASCIITransliterator,
        "bolgarian": bolgarian.BolgarianToMedzhuslavicaASCIITransliterator,
        "serbian": serbian.SerbianToMedzhuslavicaASCIITransliterator,
        "makedonian": makedonian.MakedonianToMedzhuslavicaASCIITransliterator,
        "montenegrian": montenegrian.MontenegrianToMedzhuslavicaASCIITransliterator,
        "church_slavonic": church_slavonic.ChurchSlavonicToMedzhuslavicaASCIITransliterator,
        "polish": polish.PolishToMedzhuslavicaASCIITransliterator,
        "czech": czech.CzechToMedzhuslavicaASCIITransliterator,
        "slovak": slovak.SlovakToMedzhuslavicaASCIITransliterator,
        "croatian": croatian.CroatianToMedzhuslavicaASCIITransliterator,
        "slovenian": slovenian.SlovenianToMedzhuslavicaASCIITransliterator,
        "interslavic": interslavic.InterslavicToMedzhuslavicaASCIITransliterator,
    }
    cls = registry.get(lang)
    if cls is None:
        raise ValueError(f"Unknown language: {lang}")
    return TransliterationPipeline(cls())


def protect_urls(text: str) -> tuple[str, dict[str, str]]:
    """Replace URLs with _N_ placeholders (digits+underscore survive pipeline)."""
    url_re = re.compile(r"[a-zA-Z][\w.-]*\.[a-z]{2,}(?:/[^\s<>\"'\]\)]*)?")
    places: dict[str, str] = {}
    counter = 0
    def _rep(m):
        nonlocal counter
        tag = f"_{counter}_"
        places[tag] = m.group()
        counter += 1
        return tag
    return url_re.sub(_rep, text), places


def restore(text: str, places: dict[str, str]) -> str:
    for tag, orig in places.items():
        text = text.replace(tag, orig)
    return text


# Markdown line patterns
RE_HEADING = re.compile(r"^(#{1,6}\s)(.*)")
RE_BOLD = re.compile(r"^\*\*(.+)\*\*$")
RE_COMMENT = re.compile(r"^(<!--.*-->)$")
RE_HR = re.compile(r"^---+$")


def transliterate_line(line: str, pipeline: TransliterationPipeline, lang: str = "", mode: str = "unicode") -> str:
    """Transliterate text content in a markdown line, preserving structure."""
    # Strip BOM
    if line.startswith("\ufeff"):
        line = line[1:]
    # HTML comment — skip entirely
    if RE_COMMENT.match(line):
        return line
    # Horizontal rule — skip
    if RE_HR.match(line):
        return line
    # Empty line
    if not line.strip():
        return line

    # Heading: # text
    m = RE_HEADING.match(line)
    if m:
        prefix, content = m.group(1), m.group(2)
        return prefix + _trans(content, pipeline, lang, mode)

    # Bold: **text**
    m = RE_BOLD.match(line)
    if m:
        content = m.group(1)
        return "**" + _trans(content, pipeline, lang, mode) + "**"

    # Plain paragraph
    return _trans(line, pipeline, lang, mode)



def _trans(text: str, pipeline: TransliterationPipeline, lang: str = "", mode: str = "unicode") -> str:
    """Transliterate text, protecting URLs first. mode='unicode' or 'ascii'."""
    import unicodedata
    from interslavic.text_transliterator import TextTransliterator
    from interslavic.ascii_compactified import MedzhuslavicaASCIIToCompactifiedMedzhuslavicaASCII

    protected, places = protect_urls(text)

    if mode == "ascii":
        protected = re.sub(r"[\u0300-\u036F\u0483-\u0489\u0486\u1AB0-\u1AFF\u20D0-\u20FF\u2DE0-\u2DFF\uFE20-\uFE2F]", "", protected)
        # ASCII + compactifier stages. Latin-input transliterators may produce
        # Cyrillic intermediate chars (e.g. Croatian č→сh) — cleanup afterward.
        compactifier = MedzhuslavicaASCIIToCompactifiedMedzhuslavicaASCII()
        def _to_ascii(w):
            a = pipeline.ascii_transliterator.transliterate(w)
            a = compactifier.dz_transliterate(a)
            a = compactifier.compact(a)
            a = compactifier.de_dz_transliterate(a)
            return a
        result = TextTransliterator(_to_ascii).transliterate(protected)
        # Post-cleanup: decompose precomposed Latin chars (ě→e, ý→y, etc.),
        # strip combining marks, convert leaking Cyrillic to Latin
        result = unicodedata.normalize('NFD', result)
        result = re.sub(r"[\u0300-\u036F]", "", result)
        result = result.replace("\u0441", "c").replace("\u0421", "C")
        result = result.replace("\u2014", "--").replace("\u2013", "-")
        result = re.sub(r"[^\x00-\x7F]", "", result)
    else:
        # Unicode mode: full pipeline
        if lang == "church_slavonic":
            protected = protected.replace("\u0486", "").replace("\u2DED", "")
        piped = pipeline.transliterate(protected)
        result = piped.unicode
        result = result.replace("\x60", "\u02CB")

    return restore(result, places)


def main():
    src_dir = Path("doc/udhr/purified")
    modes = {
        "unicode": Path("doc/udhr/medzhuslavica"),
        "ascii": Path("doc/udhr/medzhuslavica_ascii"),
    }

    for dst_dir in modes.values():
        dst_dir.mkdir(parents=True, exist_ok=True)

    for fname, lang in sorted(LANG_MAP.items()):
        src = src_dir / fname
        if not src.exists():
            print(f"  SKIP {fname}")
            continue
        pipeline = _get_pipeline(lang)
        lines = src.read_text(encoding="utf-8").splitlines(keepends=True)

        for mode, dst_dir in modes.items():
            result = []
            for line in lines:
                result.append(transliterate_line(line.rstrip("\n\r"), pipeline, lang, mode))
            dst = dst_dir / fname
            dst.write_text("\n".join(result) + "\n", encoding="utf-8")

        print(f"  {fname} ({lang})")

    print(f"\nDone — {len(LANG_MAP)} files, 2 modes each")


if __name__ == "__main__":
    main()
