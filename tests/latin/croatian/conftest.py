from pytest import fixture

from interslavic.latin_to_ascii.croatian import CroatianToMedzhuslavicaASCIITransliterator


@fixture
def ascii_transliterator():
    return CroatianToMedzhuslavicaASCIITransliterator()
