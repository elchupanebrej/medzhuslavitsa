import re

from interslavic.deconstruction import deconstruct_dict
from interslavic.transliterator_protocol import ASCIITransLiteratorProtocol
from interslavic.enums import MedzhuslavicaASCIISymbols as _ASCIIS


class CyrillicToMedzhuslavicaASCIITransliterator(ASCIITransLiteratorProtocol):
    """
    Klas za prevod kirilskogo tekstu v ASCII-alfabet Medžuslavice.

    Tuta implementacija ispolzova osnovne pravila Medžuslavice:
    - Vsaky fonem v slavjanskyh jazykah imaje jedinstven zapis v ASCII, bez zavisimosti od konteksta.
    - Digrafy i složene zvuki razkladajut se na osnovne bukvy s osobnymi ASCII znakami (diakritikami ili črtoj), da byv jasno fonetično.
    - Jotovane glase i palatalizacija vsegda javno pokazujut se v ASCII, da ne byv dvojsmysl.
    - Tverdy i miagky znak zaměnjajut se ili isključajut se po fonemskoj funkciji.
    - Prevod je odin k odinu meždu kirilskimi bukvami i ASCII simbolami, po tablici Medžuslavice.
    Taka sistema dajuc jedinoznačnu, jasnu i univerzalnu transliteraciju dlja vsech slavjanskyh jazykov.
    """

    affricate_deconstruction = {
        "ч": f"т{_ASCIIS.COARTICULATION_BAR}ш",
        "џ": f"д{_ASCIIS.COARTICULATION_BAR}ж",
        "ж": f"з{_ASCIIS.FRICATIVE_SIGN}",
        "ш": f"с{_ASCIIS.FRICATIVE_SIGN}",
        "ѕ": f"д{_ASCIIS.COARTICULATION_BAR}з",
        "ц": f"т{_ASCIIS.COARTICULATION_BAR}с",
        "х": f"к{_ASCIIS.FRICATIVE_SIGN}",
    }

    open_position_patterns = [
        r'\b',
        r"ъ",
        r"ь",
        r"[аоіуэыяёїюе]",
    ]
    open_position_iotated_vowels_deconstruction = {
        "я": "йа",
        "ё": "йо",
        "ї": "йі",
        "ю": "йу",
        "е": "йэ",
        "ѩ": "йэ~",
        "ѭ": "йо~",
    }

    post_palatal_position_patterns = [r"[бдгвзпткфсрмнл]", f"{_ASCIIS.FRICATIVE_SIGN}"]
    post_palatal_vowels_deconstruction = {
        "я": f"ьa",
        "ё": f"ьo",
        "ї": f"ьы",
        "ю": f"ьу",
        "е": f"ьэ",
        "ѩ": "ьэ~",
        "ѭ": "ьо~",
    }

    sign_deconstruction = {
        "ъ": '',
        "ь": f"{_ASCIIS.PALATAL_ACUTE}",
    }

    non_iotated_vowels_transliteration = {
        "а": "a",
        "э": "e",
        "ы": "y",
        "о": "o",
        "у": "u",
        "і": f"{_ASCIIS.PALATAL_ACUTE}y",
        "ѧ": f"e~",
        "ѫ": f"o~",
    }

    consonants_transliteration = {
        "б": "b",
        "д": "d",
        "г": "g",
        "в": "v",
        "з": "z",
        "п": "p",
        "т": "t",
        "к": "k",
        "ф": "f",
        "с": "s",
        "р": "r",
        "м": "m",
        "н": "n",
        "л": "l",
        "й": "j",
        "ў": "uw",
    }

    word_pattern = "[А-Яa-я`][a-я']*"

    def transliterate(self, word: str):
        word = deconstruct_dict(word, self.affricate_deconstruction)
        word = self.deconstruct_open_position_iotated_vowels(word)
        word = self.deconstruct_post_palatal_vowels(word)
        word = deconstruct_dict(word, self.sign_deconstruction)
        word = deconstruct_dict(word, self.non_iotated_vowels_transliteration)
        word = deconstruct_dict(word, self.consonants_transliteration)
        word = self.reduce_multiple_accents(word)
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

    def reduce_multiple_accents(self, word: str):
        return re.sub(f"({re.escape(_ASCIIS.PALATAL_ACUTE)})+", _ASCIIS.PALATAL_ACUTE, word)