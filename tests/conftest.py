import re

from pytest_bdd import given, then, when

from interslavic.ascii_compactified import MedzhuslavicaASCIIToCompactifiedMedzhuslavicaASCII
from interslavic.ascii_unicode_medzhuslavica import MedzhuslavicaASCIIToUnicodeTransliterator


@given(re.compile('I have a word (?P<transliterable>.*)'))
def _(transliterable):
    ...


@when(re.compile('I transliterate word to ASCII'), target_fixture='ascii_transliterated')
def _(transliterable, ascii_transliterator):
    return ascii_transliterator.transliterate(transliterable)


@then(re.compile('I must get ASCII transliterated word (?P<oracle>.*)'))
def _(oracle, ascii_transliterated):
    assert ascii_transliterated == oracle

@then(re.compile('I must get dz-ASCII transliterated word (?P<oracle>.*)'))
def _(oracle, dz_ascii_transliterated):
    assert dz_ascii_transliterated == oracle

@then(re.compile('I must get compact-ASCII transliterated word (?P<oracle>.*)'))
def _(oracle, compact_ascii_transliterated):
    assert compact_ascii_transliterated == oracle

@then(re.compile('I must get Unicode transliterated word (?P<oracle>.*)'))
def _(oracle, unicode_transliterated):
    assert unicode_transliterated == oracle

@when(re.compile('I transliterate ASCII word to Unicode'), target_fixture = 'unicode_transliterated')
def _(ascii_transliterated):
    return MedzhuslavicaASCIIToUnicodeTransliterator().transliterate(ascii_transliterated)

@when(re.compile('I transliterate compact-ASCII word to Unicode'), target_fixture = 'unicode_transliterated')
def _(compact_ascii_transliterated):
    deconstruct_affricates_compact_transliterated = MedzhuslavicaASCIIToCompactifiedMedzhuslavicaASCII().deconstruct_affricates(compact_ascii_transliterated)
    transliterated = MedzhuslavicaASCIIToUnicodeTransliterator().transliterate(deconstruct_affricates_compact_transliterated)
    compact_transliterated = MedzhuslavicaASCIIToUnicodeTransliterator().compact(transliterated)
    return compact_transliterated

@when(re.compile('I transliterate ASCII word to dz-ASCII'), target_fixture = 'dz_ascii_transliterated')
def _(ascii_transliterated):
    return MedzhuslavicaASCIIToCompactifiedMedzhuslavicaASCII().dz_transliterate(ascii_transliterated)

@when(re.compile('I transliterate ASCII word to compact-ASCII'), target_fixture = 'compact_ascii_transliterated')
def _(ascii_transliterated):
    transliterator = MedzhuslavicaASCIIToCompactifiedMedzhuslavicaASCII()
    return transliterator.compact(transliterator.dz_transliterate(ascii_transliterated))
