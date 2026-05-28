from pytest import fixture

from interslavic.cyrillic_to_ascii.serbian import SerbianToMedzhuslavicaASCIITransliterator


@fixture
def ascii_transliterator():
    return SerbianToMedzhuslavicaASCIITransliterator()
