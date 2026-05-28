---
name: medzuslavica-transliterator
description: Transliterate any Slavic text (Cyrillic or Latin orthography) into Medžuslavica, the unified Slavic Unicode transcription system. Handles Russian, Ukrainian, Belarusian, Polish, Czech, Slovak, Bulgarian, Serbian, Macedonian, Croatian, Slovenian, Church Slavonic, and Interslavic. Use when user provides Slavic text for transliteration, mentions Medžuslavica, or needs cross-Slavic phonetic normalisation.
---

# Medžuslavica Transliterator

## Quick start

Transliterate a single word or sentence:

```bash
cd <project_root>
python -m skills.medzuslavica.scripts.transliterate -l russian "Привет мир"
# → ASCII:   priV́et ḿir
# → Unicode: prıv́et ḿir
```

## Supported languages

| Code        | Language      | Script  |
|-------------|---------------|---------|
| `russian`   | Russian       | Cyrillic|
| `ukrainian` | Ukrainian     | Cyrillic|
| `belorussian`| Belarusian   | Cyrillic|
| `bolgarian` | Bulgarian     | Cyrillic|
| `serbian`   | Serbian       | Cyrillic|
| `makedonian`| Macedonian    | Cyrillic|
| `montenegrian`| Montenegrin | Cyrillic|
| `church_slavonic`| Church Slavonic | Cyrillic|
| `polish`    | Polish        | Latin   |
| `czech`     | Czech         | Latin   |
| `slovak`    | Slovak        | Latin   |
| `croatian`  | Croatian      | Latin   |
| `slovenian` | Slovenian     | Latin   |
| `interslavic`| Interslavic  | Latin   |

## Workflows

### Single text input
```bash
python -m skills.medzuslavica.scripts.transliterate -l polish "Mąż szedł wąską ścieżką"
```

### File input → file output
```bash
python -m skills.medzuslavica.scripts.transliterate -l ukrainian input.txt --output result.unicode.txt
```

### Output format selection
```bash
# ASCII only (no diacritics)
python -m skills.medzuslavica.scripts.transliterate -l russian -f ascii "что"
# → što

# Unicode (full diacritics, default)
python -m skills.medzuslavica.scripts.transliterate -l russian -f unicode "что"
# → što
```

## Pipeline stages

1. **ASCII transliteration** — source orthography → Medžuslavica ASCII (`zh`, `sh`, `t|s`, `'`)
2. **Compactification** — ASCII digraphs → compact form (`t|s` → `ts`, `d|z` → `dz`)
3. **Unicode conversion** — ASCII → Unicode combining diacritics (`sh` → `š`, `'a` → `á`)

## Advanced

See [REFERENCE.md](REFERENCE.md) for mapping tables and diacritic stacking rules. See [EXAMPLES.md](EXAMPLES.md) for language-by-language sample outputs.
