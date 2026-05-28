from pytest import fixture

from interslavic.cyrillic_to_ascii.russian import RussianToMedzhuslavicaASCIITransliterator


@fixture
def ascii_transliterator():
    return RussianToMedzhuslavicaASCIITransliterator()
