from pytest import fixture

from interslavic.latin_to_ascii.czech import CzechToMedzhuslavicaASCIITransliterator


@fixture
def ascii_transliterator():
    return CzechToMedzhuslavicaASCIITransliterator()
