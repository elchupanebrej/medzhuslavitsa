from pytest import fixture

from interslavic.cyrillic_to_ascii.montenegrian import MontenegrianToMedzhuslavicaASCIITransliterator


@fixture
def ascii_transliterator():
    return MontenegrianToMedzhuslavicaASCIITransliterator()
