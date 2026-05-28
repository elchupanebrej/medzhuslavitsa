from pytest import fixture

from interslavic.latin_to_ascii.slovak import SlovakToMedzhuslavicaASCIITransliterator


@fixture
def ascii_transliterator():
    return SlovakToMedzhuslavicaASCIITransliterator()
