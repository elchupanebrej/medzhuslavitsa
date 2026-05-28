import re

from interslavic.deconstruction import deconstruct_dict
from interslavic.transliterator_protocol import ASCIITransLiteratorProtocol
from interslavic.enums import MedzhuslavicaASCIISymbols as _ASCIIS


class LatinToMedzhuslavicaASCIITransliterator(ASCIITransLiteratorProtocol):
    """
    Клас для перекладу латинського алфавіту в алфавіт Меджуславица
    """

    affricate_deconstruction = {
        r"c": "t|s",
    }

    i_y_simplification = {
        f"jy": "ji",
    }

    latin_deconstruction = {
        "x": "k|s",
        "q": "kw",
        "w": "uw",
    }

    word_pattern = "[А-Яa-я][a-я]*"

    def transliterate(self, word: str):
        word = deconstruct_dict(word, self.affricate_deconstruction)
        word = deconstruct_dict(word, self.i_y_simplification)
        word = deconstruct_dict(word, self.latin_deconstruction)
        word = self.reduce_multiple_accents(word)
        return word

    def deconstruct_latin(self, word: str):
        return deconstruct_dict(word, self.latin_deconstruction)

    def reduce_multiple_accents(self, word: str):
        return re.sub(f"({re.escape(_ASCIIS.PALATAL_ACUTE)})+", _ASCIIS.PALATAL_ACUTE, word)
