from pytest import fixture

from interslavic.cyrillic_to_ascii.church_slavonic import ChurchSlavonicToMedzhuslavicaASCIITransliterator


@fixture
def ascii_transliterator():
    return ChurchSlavonicToMedzhuslavicaASCIITransliterator()
