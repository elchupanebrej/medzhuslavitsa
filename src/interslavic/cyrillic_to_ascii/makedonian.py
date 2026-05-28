from interslavic.cyrillic_to_ascii.cyrillic import CyrillicToMedzhuslavicaASCIITransliterator
from interslavic.deconstruction import deconstruct_dict
from interslavic.transliterator_protocol import ASCIITransLiteratorProtocol


class MakedonianToMedzhuslavicaASCIITransliterator(ASCIITransLiteratorProtocol):
    """
        Клас для перекладу македонської абетки в абетку Меджуславица
    """
    def __init__(self):
        self.cyrillic_transliterator = CyrillicToMedzhuslavicaASCIITransliterator()


    direct_deconstruction = {
        "и": 'і',
        "ѓ": "гь",
        "ќ": "кь",
        "љ": f"ль",
        "њ": f"нь",
        "е": "э",
        "ј": "й",
    }

    word_pattern = "[А-Яa-яъЪ][a-яъ]*"  # Pattern for Makedonian words

    def transliterate(self, word: str):
        word = deconstruct_dict(word, self.direct_deconstruction)
        word = self.cyrillic_transliterator.transliterate(word)
        return word
