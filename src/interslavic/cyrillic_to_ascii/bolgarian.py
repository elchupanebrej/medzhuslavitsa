from interslavic.cyrillic_to_ascii.cyrillic import CyrillicToMedzhuslavicaASCIITransliterator
from interslavic.deconstruction import deconstruct_dict
from interslavic.transliterator_protocol import ASCIITransLiteratorProtocol


class BolgarianToMedzhuslavicaASCIITransliterator(ASCIITransLiteratorProtocol):
    """
    Klas za prevod bolgarskogo tekstu v ASCII-alfabet Medžuslavice.

    Tuta implementacija ispolzova osobne pravila dlja bolgarskogo jazyka:
    - Specifična afrikata 'щ' razklada se na osnovne bukvy s koartikulacijnym znakom, da byv jasno fonetično.
    - Prjamy znaky ('и', 'ъ', 'е') zaměnjajut se na ekvivalenty po pravilu bolgarskogo pravopisa i Medžuslavice.
    - Dalsze prevod delaet se čerez osnovny transliterator Medžuslavice, da byv jedinoznačna i univerzalna transliteracija.
    Taka sistema dajuc pravilny perevod fonem bolgarskogo jazyka v ASCII Medžuslavice.
    """
    def __init__(self):
        self.cyrillic_transliterator = CyrillicToMedzhuslavicaASCIITransliterator()

    affricate_deconstruction = {
        "щ": "ш|т",
    }

    direct_deconstruction = {
        "и": 'і',
        "ъ": "`y",
        "е": "э",
    }

    word_pattern = "[А-Яa-яъЪ][a-яъ]*"  # Pattern for Bolgarian words

    def transliterate(self, word: str):
        word = deconstruct_dict(word, self.affricate_deconstruction)
        word = deconstruct_dict(word, self.direct_deconstruction)
        word = self.cyrillic_transliterator.transliterate(word)
        return word
