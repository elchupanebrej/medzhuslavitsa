from interslavic.deconstruction import deconstruct_dict
from interslavic.latin_to_ascii.latin import LatinToMedzhuslavicaASCIITransliterator
from interslavic.transliterator_protocol import ASCIITransLiteratorProtocol


class CroatianToMedzhuslavicaASCIITransliterator(ASCIITransLiteratorProtocol):
    """
        Клас для перекладу чеської абетки в алфавіт Меджуславица
    """
    def __init__(self):
        self.latin_transliterator = LatinToMedzhuslavicaASCIITransliterator()

    fricative_safety = {
        "h": "kh"
    }

    consonant_deconstruction = {
        "č": "`ch",
        "ć": "ch'",
        "đ": "d|zh'",
        "dž": "d|`zh",
        "lj": "l'",
        "nj": "n'",
        "š": "`sh",
        "ž": "`zh",
    }

    word_pattern = "[А-Яa-я][a-яґі]*"

    def transliterate(self, word: str):
        word = self.latin_transliterator.deconstruct_latin(word)
        word = deconstruct_dict(word, self.fricative_safety)
        word = deconstruct_dict(word, self.consonant_deconstruction)
        word = self.latin_transliterator.transliterate(word)
        return word
