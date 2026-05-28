from pytest import fixture

from interslavic.cyrillic_to_ascii.ukrainian import UkrainianToMedzhuslavicaASCIITransliterator


@fixture
def ascii_transliterator():
    return UkrainianToMedzhuslavicaASCIITransliterator()
