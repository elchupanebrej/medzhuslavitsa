import re

from interslavic.deconstruction import deconstruct_dict
from interslavic.latin_to_ascii.latin import LatinToMedzhuslavicaASCIITransliterator
from interslavic.transliterator_protocol import ASCIITransLiteratorProtocol


class SlovakToMedzhuslavicaASCIITransliterator(ASCIITransLiteratorProtocol):
    """
        Клас для перекладу словацької абетки в алфавіт Меджуславица
    """
    def __init__(self):
        self.latin_transliterator = LatinToMedzhuslavicaASCIITransliterator()

    fricative_safety = {
        "ch": "х",
        "h": "гх",
        "dz": "d|z",
        "dž": "d|zh",
    }

    affricate_deconstruction = {
        "гх": "gh",
        "х": "kh",
        "č": "ch",
        "ď": "d|z'",
        "ĺ": "lw':",
        "ľ": "l'",
        "ň": "n'",
        "ŕ": "rw:",
        "ř": "`rzh",
        "š": "sh",
        "ť": "c'",
        "w": "uw",
        "ž": "zh",
    }

    vowel_deconstruction = {
        "ä": "e",
        "á": "a:",
        "é": "e:",
        "í": "i:",
        "ó": "o:",
        "ô": "ow",
        "ú": "u:",
        "ů": "u:",
        "ý": "y:",
    }

    je_soften_deconstruction_patterns = ["[dtrn]"]
    je_iotating_deconstruction_patterns = ["[bpvf]"]
    je_nasal_deconstruction_patterns = ["[m]"]

    non_soften_before_i_consonants_deconstruction_patterns = ["[bpfkgvzsxrmcj]"]

    word_pattern = "[А-Яa-я][a-яґі]*"

    def transliterate(self, word: str):
        word = self.latin_transliterator.deconstruct_latin(word)
        word = deconstruct_dict(word, self.fricative_safety)
        word = deconstruct_dict(word, self.affricate_deconstruction)
        word = deconstruct_dict(word, self.vowel_deconstruction)
        word = self.deconstruct_je(word)
        word = self.deconstruct_non_soften_before_i_consonants(word)
        word = self.latin_transliterator.transliterate(word)
        return word

    def deconstruct_je(self, word: str):
        for pattern in self.je_soften_deconstruction_patterns:
            word = re.sub(f"({pattern})ě", r"\1'e", word)
        for pattern in self.je_iotating_deconstruction_patterns:
            word = re.sub(f"({pattern})ě", r"\1je", word)
        for pattern in self.je_nasal_deconstruction_patterns:
            word = re.sub(f"({pattern})ě", r"\1n'e", word)
        return word

    def deconstruct_non_soften_before_i_consonants(self, word: str):
        for pattern in self.non_soften_before_i_consonants_deconstruction_patterns:
            word = re.sub(f"({pattern})i", r"\1y", word)
        return word
