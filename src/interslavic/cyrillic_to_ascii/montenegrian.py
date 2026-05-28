from interslavic.cyrillic_to_ascii.cyrillic import CyrillicToMedzhuslavicaASCIITransliterator
from interslavic.deconstruction import deconstruct_dict
from interslavic.transliterator_protocol import ASCIITransLiteratorProtocol
from interslavic.enums import MedzhuslavicaASCIISymbols as _ASCIIS


class MontenegrianToMedzhuslavicaASCIITransliterator(ASCIITransLiteratorProtocol):
    """
        Клас для перекладу сербської мови в алфавіт Меджуславица
    """
    def __init__(self):
        self.cyrillic_transliterator = CyrillicToMedzhuslavicaASCIITransliterator()

    affricate_deconstruction = {
        "ч": f"т{_ASCIIS.COARTICULATION_BAR}ш",
        "џ": f"д{_ASCIIS.COARTICULATION_BAR}ж",
        "ш": f"{_ASCIIS.RETROFLEX_GRAVE}ш",
        "ж": f"{_ASCIIS.RETROFLEX_GRAVE}ж",
        "ђ": 'д|жь',
        "ћ": 'т|шь',
        "з́": 'жь',
        "с́": 'шь',
    }

    direct_deconstruction = {
        "и": 'і',
        "љ": f"ль",
        "њ": f"нь",
        "е": "э",
        "ј": "й",
    }

    word_pattern = "[А-Яa-я][a-яґі]*"  # Pattern for Serbian words

    def transliterate(self, word: str):
        word = deconstruct_dict(word, self.affricate_deconstruction)
        word = deconstruct_dict(word, self.direct_deconstruction)
        word = self.cyrillic_transliterator.transliterate(word)
        return word
