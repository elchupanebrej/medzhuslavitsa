from interslavic.cyrillic_to_ascii.cyrillic import CyrillicToMedzhuslavicaASCIITransliterator
from interslavic.deconstruction import deconstruct_dict
from interslavic.transliterator_protocol import ASCIITransLiteratorProtocol
from interslavic.enums import MedzhuslavicaASCIISymbols as _ASCIIS


class BelorussianToMedzhuslavicaASCIITransliterator(ASCIITransLiteratorProtocol):
    """
    Klas za prevod beloruskogo tekstu v ASCII-alfabet Medžuslavice.

    Tuta implementacija ispolzova osobne pravila dlja beloruskogo jazyka:
    - Specifične afrikaty i retrofleksne soglasne razkladajut se na osnovne bukvy s ASCII znakami, da byv jasno fonetično.
    - Prjamy znaky (na primer, apostrof) zaměnjajut se na tverdy znak, po pravilu beloruskogo pravopisa.
    - Dalsze prevod delaet se čerez osnovny transliterator Medžuslavice, da byv jedinoznačna i univerzalna transliteracija.
    Taka sistema dajuc pravilny perevod fonem beloruskogo jazyka v ASCII Medžuslavice.
    """
    def __init__(self):
        self.cyrillic_transliterator = CyrillicToMedzhuslavicaASCIITransliterator()

    affricate_deconstruction = {
        "ч": f"т{_ASCIIS.COARTICULATION_BAR}ш",
        "ш": f"{_ASCIIS.RETROFLEX_GRAVE}ш",
        "ж": f"{_ASCIIS.RETROFLEX_GRAVE}ж",
        "ґ": f"г{_ASCIIS.FRICATIVE_SIGN}",
    }

    direct_deconstruction = {
        "'": 'ъ',
    }

    word_pattern = "[А-Яa-яҐґІі`][a-яґі']*"  # Pattern for Belorussian words

    def transliterate(self, word: str):
        word = deconstruct_dict(word, self.affricate_deconstruction)
        word = deconstruct_dict(word, self.direct_deconstruction)
        word = self.cyrillic_transliterator.transliterate(word)
        return word