from pytest import fixture

from interslavic.latin_to_ascii.slovenian import SlovenianToMedzhuslavicaASCIITransliterator


@fixture
def ascii_transliterator():
    return SlovenianToMedzhuslavicaASCIITransliterator()
