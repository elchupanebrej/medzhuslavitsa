from pytest import fixture

from interslavic.cyrillic_to_ascii.makedonian import MakedonianToMedzhuslavicaASCIITransliterator


@fixture
def ascii_transliterator():
    return MakedonianToMedzhuslavicaASCIITransliterator()
