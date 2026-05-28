from pathlib import Path

from interslavic.cyrillic_to_ascii.ukrainian import UkrainianToMedzhuslavicaASCIITransliterator
from interslavic.latin_to_ascii.czech import CzechToMedzhuslavicaASCIITransliterator
from interslavic.latin_to_ascii.polish import PolishToMedzhuslavicaASCIITransliterator
from interslavic.pipeline import TransliterationPipeline


def main():
    for transliterator_class, lang in [
        (PolishToMedzhuslavicaASCIITransliterator, "polish"),
        (UkrainianToMedzhuslavicaASCIITransliterator, "ukrainian"),
        (CzechToMedzhuslavicaASCIITransliterator, "czech"),
    ]:
        pipeline = TransliterationPipeline(transliterator_class())
        text = (Path("in") / f"{lang}.in.txt").read_text()
        result = pipeline.transliterate(text)

        (Path("out") / f"{lang}.out.unicode.txt").write_text(result.unicode)
        (Path("out") / f"{lang}.out.ascii.txt").write_text(result.ascii)
        (Path("out") / f"{lang}.out.ascii_compact.txt").write_text(result.ascii_compact)


if __name__ == '__main__':
    main()