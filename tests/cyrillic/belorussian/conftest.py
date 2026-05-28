from pytest import fixture

from interslavic.cyrillic_to_ascii.belorussian import BelorussianToMedzhuslavicaASCIITransliterator


@fixture
def ascii_transliterator():
    return BelorussianToMedzhuslavicaASCIITransliterator()
