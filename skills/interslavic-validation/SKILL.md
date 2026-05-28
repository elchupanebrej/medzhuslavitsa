---
name: interslavic-validation
description: Validacija tekstu napisanogo v medžuslovjanskom jezyku (Interslavic) — latinicom ili kirilicom. Prověrja orfografiju, gramatiku, slovnik i fonotaktiku. Use when user asks to check Interslavic text, fix errors in Medžuslovjansky, verify grammar, or validate spelling.
---

# Validacija medžuslovjanskogo tekstu

## Bystry start

1. **Opreděli skript**: latinicu ili kirilicu
2. **Prověri orfografiju** po tablici znakov
3. **Prověri gramatiku**: padeže, glagoly, soglasonija
4. **Prověri slovnik**: izbjegaj neslovjanske zaimstvovanja
5. **Vrati** spisok problem + predloženja za popravku

## 1. Orfografija (Latinica)

### Dovoljene bukvy i digrafy

| Bukva | MFA | Priměr | Opis |
|-------|-----|--------|------|
| a | /a/ | a**v**to | — |
| b | /b/ | **b**rat | — |
| c | /ts/ | **c**ena | Afrika |
| č | /tʃ/ | **č**lověk | Afrika s karonom |
| d | /d/ | **d**om | — |
| dž | /dʒ/ | **dž**em | Afrika |
| e | /e/ | **e**ra | — |
| ě | /je/~/ʲe/ | **ě**sti, kon**ě** | Jestor. jat’ |
| f | /f/ | **f**orma | — |
| g | /g/ | **g**lava | — |
| h | /x/ | **h**leb | H — vsegda /x/ (nikogda /h/) |
| i | /i/ | **i**mati | — |
| j | /j/ | **j**abloko | — |
| k | /k/ | **k**raj | — |
| l | /l/ | **l**uk | — |
| lj | /ʎ/ | **lj**udi | Palatalizovano l |
| m | /m/ | **m**atka | — |
| n | /n/ | **n**os | — |
| nj | /ɲ/ | ko**nj** | Palatalizovano n |
| o | /o/ | **o**ko | — |
| p | /p/ | **p**ole | — |
| r | /r/ | **r**uka | — |
| s | /s/ | **s**vet | — |
| š | /ʃ/ | **š**kola | — |
| t | /t/ | **t**om | — |
| u | /u/ | **u**ho | — |
| v | /v/ | **v**oda | — |
| y | /ɨ/~/i/ | s**y**n, b**y**ti | — |
| z | /z/ | **z**ora | — |
| ž | /ʒ/ | **ž**ivot | — |

### Dodatne bukvy (istor. i specifične)

| Bukva | MFA | Priměr | Opis |
|-------|-----|--------|------|
| đ | /dʑ/ | **đ**avol | Srbsko će |
| ć | /tɕ/ | **ć**irilica | Srbsko će (Latinica) |
| ň | /ɲ/ | **ň**edělja | Slovač./češ. palat. n |
| ľ | /ʎ/ | **ľ**ud | Slovač. palat. l |
| ŕ | /r̝/ | **ŕ**ad | Slovač. palat. r |
| ĺ | /l̩ː/ | s**ĺ**nko | Slovač. slogovno l |
| ń | /ɲ/ | **ń**ebo | Poljske palat. n |
| ś | /ɕ/ | **ś**więty | Poljske palat. s |
| ź | /ʑ/ | **ź**le | Poljske palat. z |
| ę | /ɛ̃/ | **ę**zyk | Nazalno e |
| ų | /ɔ̃/ | r**ų**ka | Nazalno o |
| ė | /ɛw/ | m**ė** | Labializ. e (pol. -eł) |
| ȯ | /ɔw/ | t**ȯ** | Labializ. o (pol. -oł) |
| å | /waw/ | **å** | Psl. *-ov- v rez. metateze |

### Često problemy

| Problem | Nepravilno | Pravilno |
|---------|-----------|----------|
| `h` kako /h/ (germansko) | h**otel** | **h**otel (/x/) |
| `i` namjesto `y` | i**mati, s**in** | i**mati, s**y**n** |
| propuščena palatalizacija | **kon** (**n** bez `nj`) | ko**nj** |
| `c` kako /k/ | **c**omputer | kompjuter, počitač |
| `x` | te**x**t | te**ks**t |
| `q` | **q**vestija | kvestija, vopros |
| `w` kako /w/ | **w**oda | voda |
| zaimka `j` prěd `i` | **ji**mati | **i**mati |
| `ě` v nespravnoj poziciji | ml**ě**ko | ml**e**ko (ne joti.) |
| Digraf `ch` | č**ch** | č**h** |

## 2. Orfografija (Kirilica)

| Bukva | MFA | Opis |
|-------|-----|------|
| а | /a/ | — |
| б | /b/ | — |
| в | /v/ | — |
| г | /g/ | — |
| д | /d/ | — |
| е | /je/~/ʲe/ | Jotovano |
| ж | /ʒ/ | — |
| з | /z/ | — |
| и | /i/ | — |
| і | /i/ | V ukr. tradiciji |
| к | /k/ | — |
| л | /l/ | — |
| м | /m/ | — |
| н | /n/ | — |
| о | /o/ | — |
| п | /p/ | — |
| р | /r/ | — |
| с | /s/ | — |
| т | /t/ | — |
| у | /u/ | — |
| ф | /f/ | — |
| х | /x/ | — |
| ц | /ts/ | — |
| ч | /tʃ/ | — |
| ш | /ʃ/ | — |
| ъ | /∅/ | Tvrdy znak |
| ь | /ʲ/ | Mekky znak |
| ѣ | /je/~/ʲe/ | Jat’ |
| ю | /ju/ | — |
| я | /ja/ | — |
| ѫ | /ɔ̃/ | Veliky jus (nazal) |
| ѧ | /ɛ̃/ | Maly jus (nazal) |
| ѩ | /jɛ̃/ | Jot. maly jus |
| ѭ | /jɔ̃/ | Jot. veliky jus |

## 3. Gramatika

### 3.1. Rod (муж., жен., ср.)

Agreement: adj + noun must match gender.

```
pravilno:  dobry člověk (m), dobra žena (f), dobro dělo (n)
nepravilno: *dobra člověk, *dobry žena
```

### 3.2. Padeže (7)

| Paděž | Vopros | Priměr (m. jed.) |
|-------|--------|-----------------|
| N | kto? čto? | člověk |
| A | kogo? čto? | člověka |
| G | kogo? čego? | člověka |
| D | komu? čemu? | člověku |
| I | kim? čim? | člověkom |
| L | o kom? o čem? | člověkě |
| V | — | člověče! |

Česte problemy: `s` + I (nikogda `s` + N), `bez` + G, `k` + D.

### 3.3. Glagoly

**Vremena:**
- Prezent: ja děla**ju**, ty děla**ješ**, on děla**je**
- Preteritum: ja děla**l**, ty děla**l**, on děla**l** (rod)
- Futur: **budu** děla**ti** / **s**děla**ti**
- Imperativ: děla**j**!, děla**jte**!

**Vid:** perfektivny ~ imperfektivny
- čin**ati** ~ **s**činiti
- děl**ati** ~ **s**dělati

Česte problemy: `byti` + L namjesto I (`s` + I dla instrumentala).

### 3.4. Soglasonije (agreement)

- Adj. + N.: **dobry** člověk, **dobra** žena, **dobro** město
- Čisl. 2–4: G. jed. (dva člověka), 5+: G. mn. (pet člověkov)
- Glagol s subjektom: č. i osoba musę soglasy

## 4. Slovnik

**Pravilo:** Ne ispolzuj neslovjanske zaimstvovanja, kogda jest slovjanska alternativa.

| Neslovjansko | Medžuslovjanska alternativa |
|-------------|----------------------------|
| problem (gr.) | trudnost, vopros, zadatka |
| sistem (gr.) | ustroj, uredba |
| projekt (lat.) | zamysl, načinanje |
| kompjuter (angl.) | počitač, izčislitel |
| menedžment (angl.) | upravljenje, rukovodstvo |
| avtobus (gr.) | kolovez, omnibus |
| restoran (franc.) | gostinnica, jedilnica |
| radijo (lat.) | bezprovodnik, radioprijemnik |
| telefon (gr.) | dalekogovoritel, telefona |
| univerzitet (lat.) | vysšaja škola, vseučilišče |

Ne zaměnja se: imena sobstveny, geografičny nazvanja, etnonimy.

## 5. Fonotaktika

| Pravilo | Pravilno | Nepravilno |
|---------|----------|-----------|
| Bez geminat | o**t**e**c**, o**t**e**c**a | o**tt**eca |
| Bez neprirodnyh grupp | **sv**et, **dr**evo | *št**, *kdt* |
| Zvuk /h/ v Interslavicu = /x/ | **h**leb, **h**vala | **h**otel (/h/) |
| Jotacija na početku: j+V | **j**abloko, **j**ezero | **i**abloko |

## 6. Algoritm prověrky

1. **Opredělili skript**: po znakam `čšžěđć` → Latinica; `чшжщъь` → Kirilica
2. **Skaniruj tekst** po slovam
3. **Dla vsakogo slova**:
   a. Prověri orfografiju — vsaki znaky dovoljene? diakritiki na pravnom městě?
   b. Prověri morfologiju — koncovki sootvětstvujut rodu, čislu, paděžu?
   c. Prověri slovnik — net neslovjanskogo korna?
   d. Prověri fonotaktiku — grupy soglasnyh vozmožny?
4. **Soberi vse problemy** v spisok
5. **Popravi tekst** ili vrati spisok s predloženjami

## 7. Priměry

### Latinica — imaje problem
```
Text:  Ja imaju problem s kompjuterom.
Problemy:
  1. "problem" — grecizm, → trudnost / vopros
  2. "kompjuterom" — angl., → počitačem / izčislitelem
```

### Cyrillica — bez problem
```
Text:  Ја имам један вєлики проблем.
Problemy:
  1. "проблем" — grecizm, → трудност / задача
```

### Gramatika
```
Text:  Ja šel do dom.
Problemy:
  1. "do dom" — G. trěbuje: do doma
  2. "šel" — glagol "iti" (préteritum): šel, šla, šlo
```
