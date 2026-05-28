import re

from interslavic.deconstruction import deconstruct_dict
from interslavic.latin_to_ascii.latin import LatinToMedzhuslavicaASCIITransliterator
from interslavic.transliterator_protocol import ASCIITransLiteratorProtocol
from interslavic.enums import MedzhuslavicaASCIISymbols as _ASCIIS


class InterslavicToMedzhuslavicaASCIITransliterator(ASCIITransLiteratorProtocol):
    """
    Класс для транслитерации межславянского латинского алфавита в ASCII-алфавит Меджуславица
    """
    def __init__(self):
        self.latin_transliterator = LatinToMedzhuslavicaASCIITransliterator()

    fricative_safety = {
        "h": "kh"
    }

    vowels_deconstruction = {
        "ę": "e~",
        "ų": "o~",
        "ė": "ew",
        "ȯ": "uw",
        "å": "waw",
    }

    consonant_deconstruction = {
        "č": "ch",
        "dž": "d|zh",
        "lj": "l'",
        "nj": "n'",
        "š": "sh",
        "ž": "zh",
        "đ": "d|z'",
        "ć": "c'",
        "ĺ": "l'",
        "ń": "n'",
        "ŕ": "r'",
        "t́": "t'",
        "d́": "d'",
        "ś": "s'",
        "ź": "z'",
    }

    open_position_patterns = [
        r'\b',
        r"[aeoiuyě]",
    ]
    open_position_iotated_vowels_deconstruction = {
        "ě": "je",
    }

    post_palatal_position_patterns = [r"[zsgkbpdtvfrnlmjc]", f"{_ASCIIS.FRICATIVE_SIGN}"]
    post_palatal_vowels_deconstruction = {
        "ě": "'e",
    }

    def transliterate(self, word: str):
        word = self.latin_transliterator.deconstruct_latin(word)
        word = deconstruct_dict(word, self.fricative_safety)
        word = self.deconstruct_open_position_iotated_vowels(word)
        word = self.deconstruct_post_palatal_vowels(word)
        word = deconstruct_dict(word, self.consonant_deconstruction)
        word = deconstruct_dict(word, self.vowels_deconstruction)
        word = self.latin_transliterator.transliterate(word)
        return word

    def deconstruct_open_position_iotated_vowels(self, word: str):
        for vowel, replacement in self.open_position_iotated_vowels_deconstruction.items():
            for pattern in self.open_position_patterns:
                word = re.sub(f"(?<={pattern}){vowel}", replacement, word)
        return word

    def deconstruct_post_palatal_vowels(self, word: str):
        for vowel, replacement in self.post_palatal_vowels_deconstruction.items():
            for pattern in self.post_palatal_position_patterns:
                word = re.sub(f"(?<={pattern}){vowel}", replacement, word)
        return word
