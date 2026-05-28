#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Ukrainian to Medzhuslavica transliteration script using ICU
Переклад української мови в алфавіт Меджуславица
"""
import re
import unicodedata
from abc import ABC, abstractmethod
from attrs import define, field
from functools import reduce, partial
from itertools import takewhile
from regex import regex
from typing import Callable, Protocol, Optional, Iterable, Self

from interslavic.enums import MedzhuslavicaDiacritics as _Diacritics, MedzhuslavicaASCIISymbols as _ASCIIS


def compose[T](transformations: Iterable[Callable[[T], T]]) -> Callable[[T], T]:
    def composed(x: T) -> T:
        return reduce(lambda acc, f: f(acc), transformations, x)
    return composed

def compose_transformations(transformations_func: Callable[[type[Self]], Iterable[Callable[[str], str]]]) -> Callable[[type[Self], str], str]:
    def wrapped(cls: type[Self], word: str) -> str:
        return compose(transformations_func(cls))(word)
    return wrapped


class AffricateEmptyMatchProtocol(Protocol):
    @property
    def is_empty(self) -> bool:
        ...


class AffricateDataMatchProtocol(Protocol):
    @property
    def replacement(self) -> str:
        ...
    
    @property
    def start(self) -> int:
        ...
    
    @property
    def end(self) -> int:
        ...


@define
class WordHeadCompactResult:
    parts: list[str] = field()
    offset: int = field()


@define
class PatternMatchResult:
    match: regex.Match | None = field()
    start_pos: int = field()


class AffricateCompactMatchProtocol(Protocol):    
    @property
    def compact_head(self) -> WordHeadCompactResult:
        ...

    @property
    def parts(self) -> Iterable[str]:
        ...

    @property
    def compactified(self) -> str:
        ...

@define
class EmptyAffricateMatch(AffricateEmptyMatchProtocol, AffricateCompactMatchProtocol):
    word: str = field()
    
    @property
    def is_empty(self) -> bool:
        return True
    
    @property
    def compact_head(self) -> WordHeadCompactResult:
        return WordHeadCompactResult([self.word], len(self.word))
    
    @property
    def parts(self) -> Iterable[str]:
        yield from self.compact_head.parts

    @property
    def compactified(self) -> str:
        return ''.join(self.parts)
        

@define
class AbstractDentalMatch(ABC, AffricateEmptyMatchProtocol, AffricateDataMatchProtocol, AffricateCompactMatchProtocol):
    word: str = field()
    pattern_result: PatternMatchResult = field()
    
    @property
    @abstractmethod
    def replacement(self) -> str:
        ...
    
    @property
    def start(self) -> int:
        return self.pattern_result.start_pos
    
    @property
    def end(self) -> int:
        return self.pattern_result.match.end()

    @property
    def is_empty(self) -> bool:
        return False
    
    @property
    def compact_head(self) -> WordHeadCompactResult:
        return WordHeadCompactResult([self.word[:self.start], self.replacement], self.end)


    @property
    def parts(self) -> Iterable[str]:
        yield from self.compact_head.parts
        yield from AffricateDentalMatch(self.word[self.end:]).parts

    @property
    def compactified(self) -> str:
        return ''.join(self.parts)


@define
class AfterDentalMatch(AbstractDentalMatch):
    @staticmethod
    def build_pattern(dental: str, consonant: str) -> str:
        # Match grapheme starting with consonant (may have diacritics)
        # After NFD normalization, ś becomes s + combining acute (U+0301)
        # The pattern matches: dental + (optional retroflex grave + space) + consonant + (any combining marks)
        # \p{M} matches any combining mark (diacritics)
        return rf"{dental}(( {_Diacritics.RETROFLEX_GRAVE})?{consonant}\p{{M}}*)"
    
    @property
    def replacement(self) -> str:
        return self.pattern_result.match.group(1) + f"{_Diacritics.AFTER_DENTAL_CEDILLA}"


@define
class BeforeDentalMatch(AbstractDentalMatch):
    @staticmethod
    def build_pattern(dental: str, consonant: str) -> str:
        return fr'({consonant}([^\w{_Diacritics.AFTER_DENTAL_CEDILLA}]|{_Diacritics.FRICATIVE_CARON})*){dental}'
    
    @property
    def replacement(self) -> str:
        return self.pattern_result.match.group(1) + f"{_Diacritics.BEFORE_DENTAL_OGONEK}"


class AffricateDentalMatch(AffricateEmptyMatchProtocol, AffricateDataMatchProtocol, AffricateCompactMatchProtocol):
    @staticmethod
    def _find_best_pattern_match(
        word: str,
        build_pattern: Callable[[str, str], str]
    ) -> PatternMatchResult:
        affricate_pairs = [("t", "s"), ("d", "z")]
        best_match = None
        best_start = len(word)
        
        for dental, consonant in affricate_pairs:
            pattern = build_pattern(dental, consonant)
            match = regex.search(pattern, word)
            if match:
                start = match.start()
                if start < best_start:
                    best_match = match
                    best_start = start
        
        return PatternMatchResult(best_match, best_start)
    
    def __new__(cls, word: str) -> AffricateEmptyMatchProtocol | Optional[AffricateDataMatchProtocol]:
        after_result = cls._find_best_pattern_match(word, AfterDentalMatch.build_pattern)
        before_result = cls._find_best_pattern_match(word, BeforeDentalMatch.build_pattern)
        
        word_len = len(word)
        has_after = after_result.start_pos < word_len
        has_before = before_result.start_pos < word_len
        
        if not has_after and not has_before:
            return EmptyAffricateMatch(word)
        
        if has_after and (not has_before or after_result.start_pos <= before_result.start_pos):
            return AfterDentalMatch(word, after_result)
        else:
            return BeforeDentalMatch(word, before_result)


class MedzhuslavicaASCIIToUnicodeTransliterator:
    i_y_desimplification = {
        f"ji": "jy",
        f"i": f"{_ASCIIS.PALATAL_ACUTE}y",
        f"y": "ı",  # Simplify i to y if not preceded by palatal acute
    }

    i_normalization = {
        "y": "ı",  # Normalize y to ı
    }

    j_vowels_construction_patterns = [r"[aeouı]"]
    j_normalization_replacement = f"ȷ{_Diacritics.PALATAL_ACUTE}"  # Normalize j to ȷ

    fricative_construction = {
        f"{_ASCIIS.FRICATIVE_SIGN}": f'{_Diacritics.FRICATIVE_CARON}',  # Voiceless glottal fricative
    }

    soft_consonants_construction_patterns = [r"[bdgvzptkfsrmln]"]
    softening_vowels_construction_patterns = ["[aeouı]"]
    retroflex_consonants_construction_patterns = [r"[bdgvzptkfsrmln]"]

    dental_pattern = r"[dt]"
    before_dental_affricate_construction_patterns = [fr"[bgvzpkfsrmln]"]
    after_dental_affricate_construction_patterns = [fr"( {_Diacritics.RETROFLEX_GRAVE})?[bgvzpkfsrmln]"]

    nasal_vowels_construction_patterns = [f"[aeouı@]{_Diacritics.IOTATED_CEDILLA}?"]
    softening_nasal_vowels_deconstruction_patterns = [f"([aeouı@]){_Diacritics.PALATAL_ACUTE}({_Diacritics.IOTATED_CEDILLA}?{_ASCIIS.NASAL_TILDE})"]

    semi_vowels_construction_patterns = [f"[aeouı@vrlnmȷ]{_Diacritics.IOTATED_CEDILLA}?[\\u0300-\\u036f]*"]
    softening_semi_vowels_deconstruction_patterns = [f"([aeouı@klmnpv]){_Diacritics.PALATAL_ACUTE}({_Diacritics.IOTATED_CEDILLA}?{_ASCIIS.GLIDE_SIGN})"]


    word_pattern = re.compile(r"[\w'`~]+|[^\w'`~]+", re.UNICODE)  # Matches words and non-word chunks

    @classmethod
    @compose_transformations
    def desimplify_i_y(cls):
        return (
            (lambda w, *, p=pattern, r=replacement: re.sub(p, r, w))
            for pattern, replacement in cls.i_y_desimplification.items()
        )

    @classmethod
    @compose_transformations
    def construct_fricatives(cls):
        return (
            (lambda w, *, f=fricative, r=replacement: w.replace(f, r))
            for fricative, replacement in cls.fricative_construction.items()
        )

    @classmethod
    @compose_transformations
    def deapply_i_normalization(cls):
        return (
            (lambda w, *, y=y, r=replacement: w.replace(r, y))
            for y, replacement in cls.i_normalization.items()
        )

    @classmethod
    @compose_transformations
    def construct_iotated_vowels(cls):
        return (
            *(
                (lambda w, *, p=pattern: re.sub(rf"{cls.j_normalization_replacement}({p})", r"\1" + f"{_Diacritics.IOTATED_CEDILLA}", w))
                for pattern in cls.j_vowels_construction_patterns
            ),
            *(
                (lambda w, *, p=pattern: re.sub(rf"{cls.j_normalization_replacement}{_ASCIIS.PALATAL_ACUTE}({p})", r"\1" + f"{_Diacritics.IOTATED_CEDILLA}", w))
                for pattern in cls.j_vowels_construction_patterns
            )
        )

    @classmethod
    @compose_transformations
    def normalize_j(cls):
        return (lambda word: word.replace("j", cls.j_normalization_replacement),)

    @classmethod
    @compose_transformations
    def denormalize_j(cls):
        return (lambda word: word.replace(cls.j_normalization_replacement, "j"),)

    @classmethod
    @compose_transformations
    def construct_soft_consonants(cls):
        return (
            (lambda w, *, p=pattern: re.sub(rf"({p})([\u0300-\u036f]*)'", r"\1\2" + f"{_Diacritics.PALATAL_ACUTE}", w))
            for pattern in cls.soft_consonants_construction_patterns
        )

    @classmethod
    @compose_transformations
    def construct_softening_vowels(cls):
        return (
            # Velar fricative (g/k from gh/kh) + combining marks + ' + ı → palatalize consonant instead of fronting ı
            lambda w: re.sub(rf"([gk])([\u0300-\u036f]*)'(\u0131)", r"\1\2" + f"{_Diacritics.PALATAL_ACUTE}" + r"\3", w),
            *(
                (lambda w, *, p=pattern: re.sub(rf"'({p})", r"\1" + f"{_Diacritics.PALATAL_ACUTE}", w))
                for pattern in cls.softening_vowels_construction_patterns
            ),
            lambda w: w.replace(f"{_ASCIIS.PALATAL_ACUTE}", f"{_Diacritics.PALATAL_ACUTE}")  # Replace remaining apostrophes with combining acute accent
        )

    @classmethod
    @compose_transformations
    def construct_retroflex_consonants(cls):
        return (
            # Backtick + consonant + combining caron → double grave (U+030F)
            *((
                lambda w, *, p=pattern: re.sub(
                    rf"`({p}){_Diacritics.FRICATIVE_CARON}",
                    r"\1" + f"{_Diacritics.DOUBLE_GRAVE}", w
                ))
                for pattern in cls.retroflex_consonants_construction_patterns
            ),
            # Backtick + consonant NOT followed by caron → combining grave (U+0300) over consonant
            *(
                (lambda w, *, p=pattern: re.sub(
                    rf"`({p}(?!{_Diacritics.FRICATIVE_CARON}))",
                    r"\1" + f"{_Diacritics.RETROFLEX_GRAVE}", w
                ))
                for pattern in cls.retroflex_consonants_construction_patterns
            ),
            # Replace remaining backticks with space + combining grave (dangling, handled later)
            lambda w: w.replace("`", " "+f"{_Diacritics.RETROFLEX_GRAVE}")
        )

    @classmethod
    @compose_transformations
    def construct_after_dental_affricates(cls):
        return (
            (lambda w, *, p=pattern: re.sub(rf"{cls.dental_pattern}\{_ASCIIS.COARTICULATION_BAR}({p})", r"\1" + f"{_Diacritics.AFTER_DENTAL_CEDILLA}", w))
            for pattern in cls.after_dental_affricate_construction_patterns
        )

    @classmethod
    @compose_transformations
    def construct_before_dental_affricates(cls):
        return (
            (lambda w, *, p=pattern: re.sub(rf"({p}[{_Diacritics.RETROFLEX_GRAVE}{_Diacritics.PALATAL_ACUTE}{_Diacritics.FRICATIVE_CARON}{_Diacritics.AFTER_DENTAL_CEDILLA}]?)\{_ASCIIS.COARTICULATION_BAR}{cls.dental_pattern}", r"\1" + f"{_Diacritics.BEFORE_DENTAL_OGONEK}", w))
            for pattern in cls.before_dental_affricate_construction_patterns
        )

    @classmethod
    def construct_coarticulation(cls, word: str):
        """
        Конструює коартикуляцію в рядку
        """
        parts = word.split(f'{_ASCIIS.COARTICULATION_BAR}')
        last_part_no = len(parts) - 1

        result = ''

        for part_no, part in enumerate(parts):
            graphemes = regex.findall(r'\X', part)
            if not graphemes:
                continue

            new_part = ''

            left_underline = part_no != 0
            right_underline = part_no != last_part_no

            last_grapheme_no = len(graphemes) - 1

            if left_underline:
                left_underlines_count = len(list(takewhile(lambda grapheme: not re.match(r'\w', grapheme[0], re.UNICODE) , graphemes))) + 1
            else:
                left_underlines_count = 0
            if right_underline:
                right_underlines_count = len(list(takewhile(lambda grapheme: not re.match(r'\w', grapheme[0], re.UNICODE), reversed(graphemes)))) + 1
            else:
                right_underlines_count = 0

            for grapheme_no, grapheme in enumerate(graphemes):

                new_part += grapheme

                if (left_underline and grapheme_no < left_underlines_count) or (right_underline and grapheme_no > last_grapheme_no - right_underlines_count):
                    new_part += _Diacritics.COARTICULATION_UNDERLINE

            result += new_part

        return result


    @classmethod
    @compose_transformations
    def construct_nasal_vowels(cls):
        return (
            *(
                (lambda w, *, p=pattern: re.sub(rf"{p}", rf"{_Diacritics.PALATAL_ACUTE} \1\2", w))
                for pattern in cls.softening_nasal_vowels_deconstruction_patterns
            ),
            *(
                (lambda w, *, p=pattern: re.sub(rf"({p}){_ASCIIS.NASAL_TILDE}", r"\1" + f"{_Diacritics.NASAL_TILDE}", w))
                for pattern in cls.nasal_vowels_construction_patterns
            )
        )



    @classmethod
    @compose_transformations
    def construct_semi_vowels(cls):
        return (
            *(
                (lambda w, *, p=pattern: re.sub(rf"{p}", rf"{_Diacritics.PALATAL_ACUTE} \1\2", w))
                for pattern in cls.softening_semi_vowels_deconstruction_patterns
            ),
            *(
                (lambda w, *, p=pattern: re.sub(rf"({p}){_ASCIIS.GLIDE_SIGN}", r"\1" + f"{_Diacritics.GLIDE_BREVE}", w))
                for pattern in cls.semi_vowels_construction_patterns
            )
        )

    @classmethod
    @compose_transformations
    def compact_dangling_retroflexity_and_palatality(cls):
        return (
            lambda w: w.replace(f" {_Diacritics.PALATAL_ACUTE}", f"{_ASCIIS.PALATAL_ACUTE}"),
            lambda w: w.replace(" "+f"{_Diacritics.RETROFLEX_GRAVE}", "`"),
            lambda w: w.replace("\u02CB", "`"),
        )

    @classmethod
    def normalize_diacritic_conflicts(cls, word: str):
        result = []
        graphemes = regex.findall(r'\X', word)
        for g in graphemes:
            has_cedilla = _Diacritics.IOTATED_CEDILLA in g
            has_ogonek = _Diacritics.BEFORE_DENTAL_OGONEK in g

            # Cedilla + ogonek → circumflex below (U+032D)
            if has_cedilla and has_ogonek:
                g = g.replace(_Diacritics.IOTATED_CEDILLA, '').replace(_Diacritics.BEFORE_DENTAL_OGONEK, '')
                g += _Diacritics.CIRCUMFLEX_BELOW
            else:
                # Caron + acute → double acute (U+030B)
                if _Diacritics.FRICATIVE_CARON in g and _Diacritics.PALATAL_ACUTE in g:
                    g = g.replace(_Diacritics.FRICATIVE_CARON, '').replace(_Diacritics.PALATAL_ACUTE, '')
                    g += _Diacritics.DOUBLE_ACUTE

                # Grave + caron or breve → double grave (U+030F)
                if _Diacritics.RETROFLEX_GRAVE in g and (_Diacritics.FRICATIVE_CARON in g or _Diacritics.GLIDE_BREVE in g):
                    g = g.replace(_Diacritics.RETROFLEX_GRAVE, '').replace(_Diacritics.FRICATIVE_CARON, '').replace(_Diacritics.GLIDE_BREVE, '')
                    g += _Diacritics.DOUBLE_GRAVE

                # Grave + other upper → pre-letter grave (U+02CB)
                has_grave = _Diacritics.RETROFLEX_GRAVE in g
                other_upper = {_Diacritics.PALATAL_ACUTE, _Diacritics.FRICATIVE_CARON, _Diacritics.GLIDE_BREVE, _Diacritics.NASAL_TILDE}
                has_other_upper = any(d in g for d in other_upper)
                if has_grave and has_other_upper:
                    g = g.replace(_Diacritics.RETROFLEX_GRAVE, '')
                    result.append('\u02CB')
            result.append(g)
        return ''.join(result)

    @classmethod
    @compose_transformations
    def transliterate(cls):
        return (
            cls.desimplify_i_y,
            cls.normalize_j,
            cls.construct_iotated_vowels,
            cls.construct_fricatives,
            cls.construct_soft_consonants,
            cls.construct_softening_vowels,
            cls.construct_retroflex_consonants,
            cls.construct_after_dental_affricates,
            cls.construct_before_dental_affricates,
            cls.construct_coarticulation,
            cls.construct_nasal_vowels,
            cls.construct_semi_vowels,
            cls.normalize_diacritic_conflicts,
            partial[str](unicodedata.normalize, 'NFD'),  # rearrange combining characters to their canonical order
            partial[str](unicodedata.normalize, 'NFC'),  # compose characters to their canonical form
        )

    @classmethod
    @compose_transformations
    def compact(cls):
        return (
            partial[str](unicodedata.normalize, 'NFD'),
            cls.compact_dangling_retroflexity_and_palatality,
            lambda w: AffricateDentalMatch(w).compactified,
            partial[str](unicodedata.normalize, 'NFD'),  # rearrange combining characters to their canonical order
            partial[str](unicodedata.normalize, 'NFC'),  # compose characters to their canonical form
        )
