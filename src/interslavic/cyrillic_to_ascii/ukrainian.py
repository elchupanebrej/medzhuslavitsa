from interslavic.cyrillic_to_ascii.cyrillic import CyrillicToMedzhuslavicaASCIITransliterator
from interslavic.deconstruction import deconstruct_dict
from interslavic.transliterator_protocol import ASCIITransLiteratorProtocol
from interslavic.enums import MedzhuslavicaASCIISymbols as _ASCIIS


class UkrainianToMedzhuslavicaASCIITransliterator(ASCIITransLiteratorProtocol):
    """
    Клас для перекладу української мови в алфавіт Меджуславица
    """
    def __init__(self):
        self.cyrillic_transliterator = CyrillicToMedzhuslavicaASCIITransliterator()

    affricate_deconstruction = {
        "щ": f"ш|ч",
        "г": f"ґ{_ASCIIS.FRICATIVE_SIGN}",
        "ґ": "г",
        "ч": f"чь",
    }

    direct_deconstruction = {
        "'": 'ъ',
        "е": "э",
        "є": "е",
        "и": "ы",
    }

    word_pattern = "[А-Яa-яҐґЄєІіЇї][a-яґєії']*"  # Pattern for Ukrainian words

    def transliterate(self, word: str):
        word = deconstruct_dict(word, self.affricate_deconstruction)
        word = deconstruct_dict(word, self.direct_deconstruction)
        word = self.cyrillic_transliterator.transliterate(word)
        return word