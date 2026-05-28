import re

from interslavic.deconstruction import deconstruct_dict, deconstruct_dict_with_lookahead, deconstruct_dict_with_multi_lookahead
from interslavic.latin_to_ascii.latin import LatinToMedzhuslavicaASCIITransliterator
from interslavic.transliterator_protocol import ASCIITransLiteratorProtocol


class PolishToMedzhuslavicaASCIITransliterator(ASCIITransLiteratorProtocol):
    """
        Клас для перекладу польської абетки в алфавіт Меджуславица
    """
    def __init__(self):
        self.latin_transliterator = LatinToMedzhuslavicaASCIITransliterator()

    glottal_fricative_safety = {
        "ch": "х",
        "h": "гх",
        "w": "v",
    }

    pre_vowel_pattern = "[aeouiyąęó]"
    pre_vowel_digraphs = {
        "zi": "zh'",
        "si": "sh'",
        "ci": "ch'",
        "ni": "n'",
        "mi": "m'",
        "li": "m'",
    }

    pre_consonant_patterns = ["[bcdfghjklmnpqrstvwxyzł]", r"\b"]
    pre_consosnat_digraphs = {
        "zi": "zhi",
        "si": "shi",
    }

    digraph_deconstruction = {
        "cz": "t|`sh",
        "dź": "d|zh'",
        "dż": "d|`zh",
        "nj": "n'",
        "mj": "m'",
        "lj": "l'",
        "rz": "`zh",

        "ch": "kh",
        "dz": "d|z",
        "sz": "`sh",
    }

    affricate_deconstruction = {
        "ć": "ch'",
        "ś": "sh'",
        "ź": "zh'",
        "ż": "`zh",
    }

    j_reconstruct_pattern = "[aeouiyąęó]"

    direct_deconstruction = {
        "oło": "`lw",
        "ą": 'a~',
        "ę": "e~",
        "гх": "gh",
        "х": "kh",
        "ł": "`l",
        "ń": "n'",
        "ó": "u",
    }

    word_pattern = "[А-Яa-я][a-яґі]*"

    def transliterate(self, word: str):
        word = deconstruct_dict(word, self.glottal_fricative_safety)
        word = self.latin_transliterator.deconstruct_latin(word)
        word = deconstruct_dict_with_lookahead(word, self.pre_vowel_digraphs, self.pre_vowel_pattern)
        word = deconstruct_dict_with_multi_lookahead(word, self.pre_consosnat_digraphs, self.pre_consonant_patterns)
        word = deconstruct_dict(word, self.digraph_deconstruction)
        word = deconstruct_dict(word, self.affricate_deconstruction)
        word = self.reconstruct_j(word)
        word = self.latin_transliterator.transliterate(word)
        word = deconstruct_dict(word, self.direct_deconstruction)
        return word

    def reconstruct_j(self, word: str):
        word = re.sub(rf"i({self.j_reconstruct_pattern})", r"j\1", word)
        word = re.sub(rf"({self.j_reconstruct_pattern})i", r"\1j", word)
        return word