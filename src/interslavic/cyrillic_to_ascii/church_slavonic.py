import re

from interslavic.cyrillic_to_ascii.cyrillic import CyrillicToMedzhuslavicaASCIITransliterator
from interslavic.deconstruction import deconstruct_dict
from interslavic.transliterator_protocol import ASCIITransLiteratorProtocol


class ChurchSlavonicToMedzhuslavicaASCIITransliterator(ASCIITransLiteratorProtocol):
    """
    Клас для перекладу церковнослов'янської мови в алфавіт Меджуславица.

    Цей транслітератор обробляє специфічні старі кириличні букви церковнослов'янської мови:
    - ѡ / Ѻ (омега), ѳ (фита), ѵ (ижица), ѷ (ижица з подвійним гравісом), ѱ (пси)
    - ѻ (широке о), ꙋ (ук), ѹ (ук-лігатура)
    - ѧ (малий юс), ѫ (великий юс), ѩ (йотований малий юс), ѭ (йотований великий юс)
    - є (широке є), ѿ (от), ѣ (ять)
    - щ → с~т (шт, церковнослов'янське читання)
    - і҆ (і з дієрезисом), ѝ (і з гравісом), ѐ (є з гравісом)
    - ѹ (ук → у), ᲂ (вузьке о, частина диграфа оу → ∅)
    - ҆ (псилі), ⷭ (комбінований єс) — надрядкові знаки видаляються
    - Титла (надрядкові знаки, U+0300–U+036F, U+0483–U+0489, U+0486, U+1AB0–U+1AFF,
      U+20D0–U+20FF, U+2DE0–U+2DFF, U+FE20–U+FE2F) видаляються
    """
    def __init__(self):
        self.cyrillic_transliterator = CyrillicToMedzhuslavicaASCIITransliterator()

    titla_pattern = re.compile(r'[\u0300-\u036F\u0483-\u0489\u0486\u1AB0-\u1AFF\u20D0-\u20FF\u2DE0-\u2DFF\uFE20-\uFE2F]')

    direct_deconstruction = {
        "и": "і",
    }

    old_letters_deconstruction = {
        "ѡ": "о",
        "ѻ": "о",
        "ꙋ": "у",
        "ѹ": "у",
        "ᲂ": "",

        "ѳ": "ф",
        "ѷ": "ѵ",
        "ѵ": "і",
        "ѱ": "пс",

        "ѣ": "е",
        "ѐ": "е",

        "ѿ": "от",

        "і҆": "і",
        "ѵ҆": "і",

        "є": "е",

        "ꙗ": "я",
        "ѝ": "і",

        "щ": "с~т",
    }

    word_pattern = "[А-Яa-яѡѻꙋѳѵѱѣѿєі҆ѧѫѩѭѹщѝѐѷ][a-яѡѻꙋѳѵѱѣѿєі҆ѧѫѩѭѹщѝѐѷ]*"

    def transliterate(self, word: str):
        word = self.remove_titla(word)
        word = self.deconstruct_old_letters(word)
        word = deconstruct_dict(word, self.direct_deconstruction)
        word = self.cyrillic_transliterator.transliterate(word)
        return word

    def remove_titla(self, word: str):
        return self.titla_pattern.sub('', word)

    def deconstruct_old_letters(self, word: str):
        for old_letter, replacement in self.old_letters_deconstruction.items():
            word = word.replace(old_letter, replacement)
        return word
