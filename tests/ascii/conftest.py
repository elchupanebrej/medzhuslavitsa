import re

from pytest_bdd import given, then, when

from interslavic.ascii_unicode_medzhuslavica import MedzhuslavicaASCIIToUnicodeTransliterator


@given(re.compile('I have a word (?P<ascii_transliterated>.*)'))
def _(ascii_transliterated):
    ...


@when('I transliterate it to Unicode', target_fixture='unicode_transliterated')
def _(ascii_transliterated):
    return MedzhuslavicaASCIIToUnicodeTransliterator().transliterate(ascii_transliterated)


@then(re.compile('I must get word (?P<oracle>.*)'))
def _(oracle, unicode_transliterated):
    assert unicode_transliterated == oracle
