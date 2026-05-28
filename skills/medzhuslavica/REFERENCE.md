# Reference: Medžuslavica mapping tables and rules

## 1. ASCII → Unicode diacritic mapping

| Medžuslavica ASCII | Unicode cluster | Description |
|---|---|---|
| `zh` | ž (U+007A U+030C) | voiced postalveolar /ʒ/ |
| `sh` | š (U+0073 U+030C) | voiceless postalveolar /ʃ/ |
| `ch` | ş̌ (U+0073 U+0327 U+030C) | voiceless affricate /t͡ʃ/ |
| `kh` | ǩ (U+006B U+030C) | voiceless velar fricative /x/ |
| `gh` | ǧ (U+0067 U+030C) | voiced velar fricative /ɣ/ |
| `d\|z` | z̧ (U+007A U+0327) | voiced dental affricate /d͡z/ |
| `t\|s` | ş (U+0073 U+0327) | voiceless dental affricate /t͡s/ |
| `d\|zh` | ž̧ (U+007A U+0327 U+030C) | voiced postalveolar affricate /d͡ʒ/ |
| `t\|sh` | ş̌ (U+0073 U+0327 U+030C) | voiceless postalveolar affricate /t͡ʃ/ |
| `sh\|t` | š̨ (U+0073 U+030C U+0328) | Bulgarian št /ʃt/ |
| `sh\|t\|sh` | š̨̲ş̲ (two clusters) | Ukrainian šč /ʃt͡ʃ/ |
| `j` + V | V̧ (vowel + U+0327) | iotated vowel |
| `'` + V | V́ (vowel + U+0301) | fronted vowel |
| `` ` `` + C | ˋC (U+02CB + letter) | retroflex consonant |
| `` ` `` + V | V̀ (vowel + U+0300) | retracted vowel |
| `'y` | ı́ (U+0131 U+0301) | fronted /i/ |
| `` `y `` | ı̀ (U+0131 U+0300) | retracted /ɨ/ (Bulgarian ъ) |
| `uw` | ŭ (U+0075 U+0306) | glide /u̯/ |
| C + `w` | C̆ (letter + U+0306) | syllabic consonant (l̆, r̆, m̆, n̆) |
| V + `~` | Ṽ (vowel + U+0303) | nasal vowel |
| V + `:` | V: (vowel + U+02D0) | long vowel |

## 2. Diacritic stacking order (Unicode)

Per §8.1.3: **base letter → lower diacritics → upper diacritics → length**

Lower: cedilla (U+0327) > ogonek (U+0328) > low line (U+0332)
Upper: caron (U+030C) > acute (U+0301) > grave (U+0300) > breve (U+0306) > tilde (U+0303)

**Conflict rules** (§8.1.6):
- Grave + caron: caron stays on letter, grave → U+02CB before letter
- Caron + acute: caron stays, acute → next vowel (or U+02BC after letter)
- Acute + tilde: only tilde stays, acute → U+02BC before vowel

## 3. Cyrillic → Medžuslavica ASCII rules

| Cyrillic | Language(s) | Medžuslavica ASCII |
|---|---|---|
| ш | all | sh |
| ж | all | zh |
| ч | all | t|sh (or ch) |
| ц | all | t|s (or c) |
| щ | Russian | shtsh (or sh|t|sh) |
| щ | Bulgarian | sht (or sh|t) |
| щ | Ukrainian | shtsh (or sh|t|sh) |
| ъ | Bulgarian | `y |
| ь | all | ' |
| ы | Russian/Belarusian | y |
| і | Ukrainian/Belarusian | 'y |
| ї | Ukrainian | ji |
| є | Ukrainian | je |
| ё | Russian | jo |
| ў | Belarusian | uw |
| џ | Serbian/Macedonian | d|zh |
| ђ | Serbian | d|zh' |
| ћ | Serbian | t|sh' |
| ѓ | Macedonian | d|z' |
| ќ | Macedonian | t|s' |
| ѕ | Church Slavonic | d|z |
| ѯ (кси) | Church Slavonic | k|s |
| ѱ (пси) | Church Slavonic | ps |
| ѳ (фита) | Church Slavonic | f |
| ѵ (ижица) | Church Slavonic | i |
| ѷ (ижица со двойным грависом) | Church Slavonic | i (via ѵ) |
| ѡ (омега) | Church Slavonic | o |
| ѻ (широкое о) | Church Slavonic | o |
| ѹ (ук, лигатура) | Church Slavonic | u |
| ꙋ (ук, монограф) | Church Slavonic | u |
| ѿ (от) | Church Slavonic | ot |
| ѣ (ять) | Church Slavonic | e |
| ѧ (малый юс) | Church Slavonic | e~ (nasal e) |
| ѫ (большой юс) | Church Slavonic | o~ (nasal o) |
| ѩ (йот. малый юс) | Church Slavonic | je~ |
| ѭ (йот. большой юс) | Church Slavonic | jo~ |
| є (широкое е) | Church Slavonic | e |
| ꙗ (йот. а) | Church Slavonic | ja |
| щ | Church Slavonic | sh|t (št) |
| і | Church Slavonic | 'y |
| ѝ (і с грависом) | Church Slavonic | i |
| ѐ (є с грависом) | Church Slavonic | e |
| ҆ (псили) | Church Slavonic | ∅ (stripped as titlo) |
| ⷭ (комб. ес) | Church Slavonic | ∅ (stripped as titlo) |
| ᲂ (узкое о) | Church Slavonic | ∅ (part of digraph оу) |

## 4. Latin → Medžuslavica ASCII rules

| Latin | Language(s) | Medžuslavica ASCII |
|---|---|---|
| sz | Polish | sh |
| cz | Polish | t|sh |
| rz | Polish | `zh |
| ł | Polish | `l |
| ć | Polish | t|sh' (or ch') |
| ś | Polish | s' |
| ź | Polish | z' |
| ń | Polish | n' |
| ą | Polish | a~ |
| ę | Polish | e~ |
| č | Czech/Slovak/Croatian | t|sh (or ch) |
| š | Czech/Slovak/Croatian/Slovenian | sh |
| ž | Czech/Slovak/Croatian/Slovenian | zh |
| ř | Czech | rzh (or r`zh) |
| ť | Slovak | t' |
| ď | Slovak | d' |
| ľ | Slovak | l' |
| ň | Slovak | n' |
| đ | Croatian/Serbian | d|zh' |
| dž | Croatian/Serbian | d|zh |
| lj | Croatian/Serbian | l' |
| nj | Croatian/Serbian | n' |
| á/é/í/ó/ú/ý | Czech/Slovak | a:/e:/i:/o:/u:/y: |

## 5. Base alphabet (§3)

B = {a, ı, e, o, ȷ́, l, m, n, r, b, p, d, t, g, k, v, f, z, s}

Prohibited in Unicode layer: `i`, `j`, `c`, `q`, `x` (replaced by ı, ȷ́, ş/ş̌, k̆, ks).

## 6. Key sources

- doc/medzhuslavica_rus_cyrl.md — full spec
- doc/levenshtein_damerau_distance.md — feature model
- src/interslavic/ — Python reference implementation
