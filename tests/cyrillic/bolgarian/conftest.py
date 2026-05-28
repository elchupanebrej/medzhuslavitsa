from pytest import fixture

from interslavic.cyrillic_to_ascii.bolgarian import BolgarianToMedzhuslavicaASCIITransliterator


@fixture
def ascii_transliterator():
    return BolgarianToMedzhuslavicaASCIITransliterator()
