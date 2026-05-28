from interslavic.deconstruction import deconstruct_dict
from interslavic.latin_to_ascii.latin import LatinToMedzhuslavicaASCIITransliterator
from interslavic.transliterator_protocol import ASCIITransLiteratorProtocol


class SlovenianToMedzhuslavicaASCIITransliterator(ASCIITransLiteratorProtocol):
    """
        Клас для перекладу словенської абетки в алфавіт Меджуславица
    """
    def __init__(self):
        self.latin_transliterator = LatinToMedzhuslavicaASCIITransliterator()

    fricative_safety = {
        "h": "kh"
    }

    consonant_deconstruction = {
        "č": "ch",
        "dž": "d|zh",
        "lj": "l'",
        "nj": "n'",
        "š": "sh",
        "ž": "zh",
    }

    def transliterate(self, word: str):
        word = self.latin_transliterator.deconstruct_latin(word)
        word = deconstruct_dict(word, self.fricative_safety)
        word = deconstruct_dict(word, self.consonant_deconstruction)
        word = self.latin_transliterator.transliterate(word)
        return word
