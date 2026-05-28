from pytest import fixture

from interslavic.latin_to_ascii.polish import PolishToMedzhuslavicaASCIITransliterator


@fixture
def ascii_transliterator():
    return PolishToMedzhuslavicaASCIITransliterator()
