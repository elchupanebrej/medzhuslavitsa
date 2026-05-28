from attrs import define, field

from interslavic.ascii_compactified import MedzhuslavicaASCIIToCompactifiedMedzhuslavicaASCII
from interslavic.ascii_unicode_medzhuslavica import MedzhuslavicaASCIIToUnicodeTransliterator
from interslavic.text_transliterator import TextTransliterator
from interslavic.transliterator_protocol import ASCIITransLiteratorProtocol


class Transliterator:
    def __init__(self, *transliterators):
        self.transliterators = transliterators

    def __call__(self, text: str) -> str:
        for transliterator in self.transliterators:
            text = transliterator(text)
        return text


@define
class PipelineResult:
    ascii: str = field()
    ascii_compact: str = field()
    unicode: str = field()


class TransliterationPipeline:
    def __init__(self, ascii_transliterator: ASCIITransLiteratorProtocol):
        self.ascii_transliterator = ascii_transliterator
        self.compactifier = MedzhuslavicaASCIIToCompactifiedMedzhuslavicaASCII()
        self.unicode_transliterator = MedzhuslavicaASCIIToUnicodeTransliterator()

    def transliterate(self, text: str) -> PipelineResult:
        ascii_text = self._transliterate_ascii(text)
        ascii_compact_text = self._transliterate_ascii_compact(text)
        unicode_text = self._transliterate_unicode(text)
        return PipelineResult(
            ascii=ascii_text,
            ascii_compact=ascii_compact_text,
            unicode=unicode_text,
        )

    def _transliterate_ascii(self, text: str) -> str:
        return TextTransliterator(self.ascii_transliterator.transliterate).transliterate(text)

    def _transliterate_ascii_compact(self, text: str) -> str:
        return TextTransliterator(
            Transliterator(
                self.ascii_transliterator.transliterate,
                self.compactifier.dz_transliterate,
                self.compactifier.compact,
            )
        ).transliterate(text)

    def _transliterate_unicode(self, text: str) -> str:
        return TextTransliterator(
            Transliterator(
                self.ascii_transliterator.transliterate,
                self.compactifier.dz_transliterate,
                self.compactifier.compact,
                self.compactifier.de_dz_transliterate,
                self.unicode_transliterator.transliterate,
                self.unicode_transliterator.compact,
            )
        ).transliterate(text)
