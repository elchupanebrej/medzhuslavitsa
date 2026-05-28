from enum import StrEnum


class MedzhuslavicaDiacritics(StrEnum):
    """
    Перелік діакритичних знаків, які використовуються в алфавіті Меджуславица
    """
    RETROFLEX_GRAVE = '\u0300'
    PALATAL_ACUTE = '\u0301'
    NASAL_TILDE = '\u0303'
    GLIDE_BREVE = '\u0306'
    FRICATIVE_CARON = '\u030C'
    IOTATED_CEDILLA = '\u0327'
    AFTER_DENTAL_CEDILLA = '\u0327'
    BEFORE_DENTAL_OGONEK = '\u0328'
    COARTICULATION_UNDERLINE = '\u0332'
    DOUBLE_ACUTE = '\u030B'
    DOUBLE_GRAVE = '\u030F'
    CIRCUMFLEX_BELOW = '\u032D'


class MedzhuslavicaASCIISymbols(StrEnum):
    COARTICULATION_BAR = '|'
    PALATAL_ACUTE = "'"
    RETROFLEX_GRAVE = '`'
    FRICATIVE_SIGN = 'h'
    NASAL_TILDE = '~'
    LONG_VOWEL = ':'
    GLIDE_SIGN = 'w'
