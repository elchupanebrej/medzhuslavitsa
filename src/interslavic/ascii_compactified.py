#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Ukrainian to Medzhuslavica transliteration script using ICU
Переклад української мови в алфавіт Меджуславица
"""
import re
import unicodedata
from itertools import chain, takewhile

from regex import regex

from interslavic.enums import MedzhuslavicaDiacritics as _Diacritics, MedzhuslavicaASCIISymbols as _ASCIIS


class MedzhuslavicaASCIIToCompactifiedMedzhuslavicaASCII:
    affricate_reconstruction_patterns = {
        r"t\|s": "c",
        r"d\|z": "x", # Note: x is used as dze in Makedonian language
        r"t\|`s": "`c",
        r"d\|`z": "`x",
    }

    i_y_simplification = {
        f"{_ASCIIS.PALATAL_ACUTE}y": "i",  # Simplify i to y if not preceded by palatal acute
        f"{_ASCIIS.PALATAL_ACUTE}i": "i",
        f"jy": "ji",
    }

    i_y_desimplification = {
        f"ji": "jy",
        f"i": "'y",
    }


    affricate_deconstruction_patterns = {
        "`c": r"t|`s",
        "`x": r"d|`z",
        "c" :r"t|s" ,
        "x" :r"d|z" , # Note: x is used as dze in Makedonian language
    }

    affricate_one_way_reconstruction_patterns = {
        "ts": "c",
        "dz": "x",
        "t's'": "c'",
        "d'z'": "x'",
        "t`s": "`c",
        "d`z": "`x",
        "oro" : "rw",
        "olo": "lw",
        "omo": "mw",
        "ono": "nw",
        r"\|": "",
    }

    def dz_transliterate(self, word):
        word = self.reconstruct_affricates(word)
        word = self.simplify_i_y(word)

        return word

    def compact(self, word):
        word = self.reconstruct_affricates_one_way(word)

        return word

    def de_dz_transliterate(self, word: str):
        """
        Де-конструює рядок з алфавіту Меджуславица в компактний варіант
        """
        word = self.deconstruct_affricates(word)
        word = self.desimplify_i_y(word)

        return word

    def reconstruct_affricates(self, word: str):
        """
        Реконструює африкатні звуки в рядку
        """
        for affricate, replacement in self.affricate_reconstruction_patterns.items():
            word = re.sub(affricate, replacement, word)

        return word
    
    def reconstruct_affricates_one_way(self, word: str):
        """
        Реконструює африкатні звуки в рядку
        """
        for affricate, replacement in self.affricate_one_way_reconstruction_patterns.items():
            word = re.sub(affricate, replacement, word)

        return word

    def deconstruct_affricates(self, word: str):
        """
        Реконструює африкатні звуки в рядку
        """
        for affricate, replacement  in self.affricate_deconstruction_patterns.items():
            word = re.sub(affricate, replacement, word)

        return word
    
    def simplify_i_y(self, word: str):
        """
        Ispolzuje pravila dlya 'i' i 'y' v ASCII.

        Po Medžuslavici, 'i' ispolzuet se tolko po palatalnom znaku; v drugih slučajach ispolzuet se 'y'.
        To pokazuje pravilny fonetičny kontekst v ASCII.
        """
        for pattern, replacement in self.i_y_simplification.items():
            word = re.sub(pattern, replacement, word)

        return word

    def desimplify_i_y(self, word:str):
        for pattern, replacement in self.i_y_desimplification.items():
            word = re.sub(pattern, replacement, word)

        return word
