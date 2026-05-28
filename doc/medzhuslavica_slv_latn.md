<!-- Language: Slovenian (Latin) -->
# Medžuslavica — univerzalna slovenska abeceda

## 1. Razširjeni cilji nove abecede

**Medžuslavica** je umetno zasnovan univerzalni grafični sistem, namenjen popolni predstavitvi fonem vseh sodobnih slovanskih jezikov. Grafematika je oblikovana *ex nihilo* in dosledno uresničuje načelo izomorfije **(ena grafema ↔ en fonem)**.

1. **Dvoslojna arhitektura »ASCII ↔ Unicode«**  
   *V vsakdanji pisni komunikaciji* zadostuje čisti ASCII, združljiv s standardno tipkovnico QWERTY.  
   *V znanstveni in založniški praksi* se isti besedilni niz enopomensko pretvori v razširjeni Unicode z nad- in podvrstičnimi diakritiki ter novimi grafemami; pretvorba je povratno enolična.   

2. **Popolna fonemska pokritost**  
   Sistem zajema artikulacijske inventarje približno dvajsetih slovanskih idiomov, vključno z dialektalnimi in zgodovinskimi različicami.

3. **Načelo izomorfije grafema ↔ fonem**  
   Vsakemu fonemu ustreza bodisi osnovna črka bodisi črka z enim samim diakritičnim znakom; digrafi in trigrafi so iz Unicode-sloja izključeni.

4. **Enopomenska transkripcija in formalizirana primerljivost**  
   Poljuben niz, zapisan v Medžuslavici, se deterministično prevede v enolično zaporedje simbolov IPA, kar omogoča neposredno rabo metričnih algoritmov (Levenshtein–Damerau, n-grami) brez predhodne normalizacije korpusov.

5. **Minimizacija odvečne grafike**  
   Diakritični znaki se uvajajo samo, kadar nosijo informacijo; dekorativni elementi se ne uporabljajo.

6. **Optimizacija za računalniško obdelavo**  
   Stroga korelacija »fonem ↔ kodna točka« olajša razvoj pisavnih pogonov in shranjevanje v podatkovnih bazah, možnost shranjevanja besedila v čistem ASCII-ju pa zagotavlja združljivost s sistemi z omejeno podporo Unicode-a.


## 2. Ključni principi in pravila diakritike

| Pravilo | ASCII | Unicode | Diakritika | Pojasnilo v ASCII | Beseda | MFA | Medžuslavica | Jezik |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Jotirani samoglasniki | ja | a̧ | Sedilj | j pred samoglasnikom | jabolko | /ˈjabɔlkɔ/ | **a̧**bolko | slovenski |
| Frikativizirani soglasniki | zh | ž | Karon | h po soglasniku | življenje | /ʒiˈvljɛnjɛ/ | **ž**ı́vlȩnȩ | slovenski |
| Frontirani samoglasniki | 'y | ı́ | Akut | ' pred samoglasnikom | ikra | /iˈkra/ | **ı́**kra | slovenski |
| Palatalizirani soglasniki | s' | ś | Akut | ' po samoglasniku | konj | /kɔɲ/ | ko**ń** | slovenski |
| Post-dentalni afrikati | t\|s | ş | Sedilj | koartikulacijsko \| med soglasniki | cena | /t͡sɛˈna/ | **ş**ena | slovenski |
| Pred‑dentalni afrikati | sh\|t | š̨ | Ognjek | koartikulacijsko \| med soglasniki | щавел | /ˈʃ͡tavɛl/ | **š̨**avel | bolgarski |
| Retrofleksni soglasniki | `l | l̀ | Gravis | ` pred soglasnikom | łódź | /wut͡ɕ/ | **l̀**u**z̧̋** | poljski |
| Složni/polusamoglasniki/glajdi | uw | ǔ | Breve | w po črki | ŭtka | /ˈu̯tka/ | **ǔ**tka | beloruski |
| Koartikulacija | sh\|t\|sh | š̨ ̲š̲ | Podčrtavanje | koartikulacijsko \| med črkami | щукa | /ʃ͡t͡ʃukɐ/ | **š̨ ̲š̲**uka | ukrajinski |
| Nazalni samoglasniki | a~ | ã | Tilda | ~ po črki | mąż | /mɔ̃ʂ/ | m**ã**`ž | poljski |
| Dolgi samoglasniki | a: | a: | Nema | : po samoglasniku | kráva | /kraːva/ | kr**a:**va | češki |
| Retrirovani samoglasniki | `y | ı̀ | Gravis | ` pred samoglasnikom | ъгъл | /ɤɡɤl/ | **ı̀**g**ı̀**l | bolgarski |
| Sočasna frikativizacija z retrofleksijo | `sh | s̏ | Dvojni gravis | se ne poenostavlja | шаша | /ʂaʂa/ | **s̏**a**s̏**a | beloruski |
| Sočasna frikativizacija s palatalizacijo | sh' | s̋ | Dvojni akut | se ne poenostavlja | śruba | /ˈɕruba/ | **s̋**ruba | poljski |
| Sočasni glajd z retrofleksijo/retrakcijo | `lw | l̏ | Dvojni gravis | se ne poenostavlja | czoło | /t͡ʂɔwɔ/ | s̏**l̏** | poljski |
| Sočasni glajd s palatalizacijo/frontacijo | l'w | l̋ | Dvojni akut | se ne poenostavlja | полёт | /poˈlʲot/ | p**l̋**t | ruski |
| Sočasna pred- in post-dentalna afrikata | t\|s\|t | s̭ | Cirkumfleks spodnji | se ne poenostavlja | bratstvo | /ˈbratstvɔ/ | bra**s̭**vo | slovenski |

## 3. Osnovna abeceda (brez diakritike)

| Črka | ASCII | IPA       | Jezik | Beseda   | IPA besede | U-Medžuslavica |
|------|-------|-----------|-------|----------|------------|----------------|
| a    | /a/   | slovenski | avto  | /ˈaftɔ/  | **a**vto   |
| ı    | /ɨ/   | slovenski | miš   | /mɪʃ/    | m**ı**š    |
| e    | /e/   | slovenski | era   | /ˈera/   | **e**ra    |
| o    | /o/   | slovenski | osa   | /oˈsa/   | **o**sa    |
| ȷ́   | /j/   | slovenski | raj   | /raj/    | ra**ȷ́**   |
| l    | /l/   | slovenski | luk   | /luk/    | **l**uk    |
| m    | /m/   | slovenski | mati  | /ˈmati/  | **m**atı́  |
| n    | /n/   | slovenski | nos   | /nɔs/    | **n**os    |
| r    | /r/   | slovenski | roka  | /roˈka/  | **r**oka   |
| b    | /b/   | slovenski | brat  | /brat/   | **b**rat   |
| p    | /p/   | slovenski | polje | /ˈpɔljɛ/ | **p**olȩ  |
| d    | /d/   | slovenski | dom   | /dɔm/    | **d**om    |
| t    | /t/   | slovenski | tom   | /tɔm/    | **t**om    |
| g    | /ɡ/   | slovenski | glava | /ˈɡlava/ | **g**lava  |
| k    | /k/   | slovenski | kraj  | /kraj/   | **k**raȷ́  |
| v    | /v/   | slovenski | voda  | /voˈda/  | **v**oda   |
| f    | /f/   | slovenski | forma | /ˈfɔrma/ | **f**orma  |
| z    | /z/   | slovenski | zora  | /zoˈra/  | **z**ora   |
| s    | /s/   | slovenski | svet  | /svɛt/   | **s**vet   |

## 4. Složni/redki spojni grafemi in dovoljena poenostavitve

| Primer               | Jezik                | ASCII     | Unicode  | Poenostavitev ASCII | Poenostavitev Unicode | Beseda   | MFA             | ASCII-Medžuslavica     | U-Medžuslavica     | Opis uporabe                                                                       |
|----------------------|----------------------|-----------|----------|---------------------|-----------------------|----------|-----------------|------------------------|--------------------|------------------------------------------------------------------------------------|
| **rz**               | poljski              | `zh       | `ž      |                     |                       | rzeka    | /ʐɛka/          | **`zh**eka             | **`ž**eka         | Spoj **r** in **z** («rz»): karon nad *z*, podčrtavanje povezuje črke v eno fonemo |
| **ř**                | češki/slovaški       | `rzh      | r̀ž      |                     |                       | řeka     | /ˈr̝ɛka/         | **`rzh**eka             | **r̀ž**eka          | Češko/slovaško **ř**: karon nad *z*, gravis nad *r*, označuje /r̝/                    |
| **ł**                | poljski              | `l        | `l       |                     |                       | łódź     | /wut͡ɕ/         | **`l**u**dzh'**        | **l̀**u**ž̧'**    |                                                                                    |
| **ў**                | beloruski            | uw        | ŭ       |                     |                       | ŭrok     | /u̯rok/         | **uw**rok              | **ŭ**rok          |                                                                                    |
| **ž**/**ж**          | katerikoli slovanski | zh        | ž       |                     |                       | žolč     | /ˈʒɔɫtʃ/        | **zh**olch             | **ž**olş̌        |                                                                                    |
| **š**/**ш**          | katerikoli slovanski | sh        | š       |                     |                       | šapka    | /ˈʃapka/        | **sh**apka             | **š**apka         |                                                                                    |
| **щ**                | ukrajinski           | sh\|t\|sh | š̨ ̲š̲ | shtsh               | š̨ š                | щука     | /ʃ͡t͡ʃukɐ/      | **shtsh**uka           | **š̨ š**uka      |                                                                                    |
| **щ**                | bolgarski            | sh\|t     | š̨      | sht                 | š̨                   | щавел    | /ˈʃ͡tavɛl/      | **sht**av'el           | **š̨**av́el       |                                                                                    |
| **ъ**                | bolgarski            | `y        | ı̀       |                     |                       | ъгъл     | /ɤɡɤl/          | **\`y**g&nbsp;**\`y**l | **ı̀**g**ı̀**l     |                                                                                    |
| **ѕ**/**dz**/**дз**  | katerikoli slovanski | d\|z      | z̧       | x                   | ni dovoljeno          | ѕвон     | /d͡zvon/        | **x**von               | **z̧**von          | Uporablja se v besedah, kjer je prvotno bila črka **ѕ** (zelo)                     |
| **ѓ**                | makedonski           | d\|z'     | ź̧      | x'                  | ni dovoljeno          | ѓавол    | /ˈɟavol/        | **x'**avol             | **ź̧**avol        |                                                                                    |
| **џ**/**dž**/**дж** | makedonski/srbski    | d\|zh     | ž̧      | xh                  | ni dovoljeno          | џем      | /d͡ʒɛm/         | **xh**em               | **ž̧**em          | Uporablja se v besedah, kjer je prvotno bila črka **џ** (dže)                      |
| **đ**/**ђ**          | srbski/hrvaški       | d\|zh'    | z̧̋     | xh'                 | ni dovoljeno          | đavol    | /ˈd͡ʒavol/      | **xh'**avol            | **z̧̋**avol       |                                                                                    |
| **c**/**ц**/**ts**   | katerikoli slovanski | t\|s      | ş       | c                   | ni dovoljeno          | cena     | /t͡sɛˈna/       | **c**ena               | **ş**ena          |                                                                                    |
| **ќ**                | makedonski           | t\|s'     | ş́      | c'                  | ni dovoljeno          | ќirilica | /ˈt͡sirilit͡sa/ | **c'**irilica          | **ş́**ıŕıĺışa  |                                                                                    |
| **č**/**ч**         | katerikoli slovanski | t\|sh     | ş̌      | ch                  | ni dovoljeno          | čaša     | /ˈt͡ʃaʃa/       | **ch**asha             | **ş̌**aša         |                                                                                    |
| **ć**/**ћ**          | srbski/hrvaški       | t\|sh'    | ş̋    | ch'                 | ni dovoljeno          | ćirilica | /ˈt͡ʃirilit͡sa/ | **chi**rilica          | **ş̋ı́**ŕıĺışa | Uporablja se v srbskem in hrvaškem, kjer je prvotno bila črka **ꙉ** (će)           |
| **oro**/**оро**      | katerikoli slovanski | oro       | oro      | rw                  | r̆                    | ворона   | /vɐˈronə/       | v**rw**na              | v**r̆**na          | Vzhodnoslovansko polnoglasje *or; zlogotvorno *r̥ → rw v kompaktni obliki                                      |
| **olo**/**оло**      | katerikoli slovanski | olo       | olo      | lw                  | l̆                    | молоко   | /mɐlɐˈko/       | m**lw**ko              | m**l̆**ko          | Vzhodnoslovansko polnoglasje *ol; zlogotvorno *l̥ → lw v kompaktni obliki                                      |
| **omo**/**омо**      | katerikoli slovanski | omo       | omo      | mw                  | m̆                    | гомон    | /ˈɡomən/        | g**mw**n               | g**m̆**n           | Vzhodnoslovansko polnoglasje *om; zlogotvorno *m̥ → mw v kompaktni obliki                                                                   |
| **ono**/**оно**      | katerikoli slovanski | ono       | ono      | nw                  | n̆                    | звонок   | /zvɐˈnok/       | z**nw**k               | z**n̆**k           | Vzhodnoslovansko polnoglasje *on; zlogotvorno *n̥ → nw v kompaktni obliki                                                                   |
| **oło**              | poljski              | `lw       | l̏      |                     |                       | czoło    | /t͡ʂɔwɔ/        | **t\|`sh`lw**          | **s̏l̏**         | Poljsko polnoglasje z ł; retrofleksno *l̥ → `lw v kompaktni obliki                                                                   |
| **q**/**kw**/**kv**  | katerikoli slovanski | kw        | k̆       | q                   | k̆                    | kvota    | /ˈkvɔta/        | **q**ota               | **k̆**ota          | Uporablja se v izposojenkah iz latinščine, kjer je prvotno bila črka **q**         |
| **w**                | katerikoli slovanski | uw        | ŭ       |                     |                       | watt     | /wɔt/           | **uw**att              | **ŭ**att          | Uporablja se v izposojenkah iz latinščine, kjer je prvotno bila črka **w**         |
| **x**                | katerikoli slovanski | k\|s      | k̲s̲     | ks                  | ks                    | kseroks  | /ˈksɛrɔks/      | **ks**ero**ks**        | **ks**ero**ks**    | Uporablja se v izposojenkah iz grščine, kjer je prvotno bila črka **ξ** (ksi)      |
| **i**/**і**/**и**    | katerikoli slovanski | 'y        | ı́       | i                   | недопустимо           | ива      | /"iva/          | **i**va                | **i**va            |                                                                                    |
| **ї**                | ukrajinski           | ji        | ı̧       |                     |                       | їжак     | /"iʒak/         | **j**izhak             | **ı̧**žak         |                                                                                    |
| **ё**                | ruski                | jo        | o̧       |                     |                       | ёжик     | /"jo""ɨk/       | **j**ozhyk             | **o̧**žık         |                                                                                    |

## 5. Razširjeni vidiki uporabe

| Način | Namen | Tehnične zahteve | Prednosti | Omejitve |
|-------|-------|------------------|-----------|----------|
| **ASCII** | e-pošta, osnutki, CLI-orodja | tipkovnica QWERTY; neproporcionalna pisava | takojšen vnos; neposredno iskanje po celotnem besedilu (`grep`, `awk`) | daljše vrstice zaradi servisnih znakov |
| **Unicode** | znanstvene objave, leksikografija, prelomi | pisave sans-serif (Noto Sans, Gentium Plus, Inter) z podporo *Combining Diacritics*; posebna razporeditev tipk | zgoščen zapis brez digrafov; pravilno umeščanje diakritikov | potrebne združljive pisave; možni artefakti v starejših pregledovalnikih PDF |

### 5.1. Diakritične ravni  
* **Nadvrstični** (akut, gravis, strešica, breve) označujejo »nadgradne« lastnosti — palatalizacijo, frikativizacijo, dolžino, glide.  
* **Podvrstični** (sedila, ogonek, podčrtaj) kodirajo »podgradne« lastnosti — retrakcijo, nazalizacijo, koartikulacijo.  
* Kadar se znaki kombinirajo, se najprej zapišejo podvrstični, nato nadvrstični diakritiki.

### 5.2. Dekodiranje neodvisno od konteksta  
Grafemski niz eksplicitno vsebuje vse fonološke parametre; pozicijska pravila branja niso potrebna. Analizator pretvori niz v IPA ne glede na kontekst.

### 5.3. Di- in multigrafi  
*V sloju ASCII* so dovoljeni multigrafi (*d\|z*, *sh\|t*) za hitrejši vnos.  
*V sloju Unicode* se iste sekvence nadomestijo z osnovno črko in diakritikom, kar skrajša grafično dolžino besede.

### 5.4. Afrikate in koartikulacija  
*V ASCII* se lahko uporabljajo simboli *C*, *Q*, *X* za zgodovinske grafeme **ѕ**, **ꙉ** in grško **ξ**.  
*V Unicode* se afrikate razstavijo na osnovne komponente s podčrtajem: /d͡z/ → *z̧*, /t͡ʃ/ → *ş̌*.

### 5.5. Tipografska priporočila  
Priporočene so pisave sans-serif s polno podporo *Combining Diacritics*. V založniških sistemih je smiselno ročno prilagoditi *mark positioning* (OpenType), da se preprečijo navpična »poskakovanja« diakritikov.


## 6. Geneza in sistemska utemeljitev grafičnih rešitev Medžuslavice
Izbira diakritičnih znakov za plast Unicode in znakovnih zaporedij za način ASCII v projektu Medžuslavica ni naključna. Predstavlja sintezo vseslovanskih latiničnih tradicij, mednarodnih standardov za transliteracijo (ISO 9, ALA-LC, BGN/PCGN) in zahtev strojne logike. Temelji na načelu minimalnega kognitivnega odpora: uporaba znakov, ki jih govorci že povezujejo z določenimi fonetičnimi značilnostmi.

### 6.1. Utemeljitev izbire Unicode diakritike
Diakritika v Medžuslavici je razporejena po hierarhiji artikulacijskih značilnosti, pri čemer prevzema ustaljene vzorce iz naravnih jezikov:

- Strešica (háček, ˇ): izbrana na podlagi češkega pravopisa in hrvaških reform. To je de facto standard za označevanje postalveolarnih (sičnikov) soglasnikov v slovanski latinici; zagotavlja vizualno kontinuiteto s češčino, slovaščino, slovenščino in hrvaščino.
- Ostivec (acute, ´): tradicionalno uporabljen v poljščini (`ś, ć, ź, ń`) in srbščini (`ć`) za označevanje palatalizacije. V Medžuslavici je ostivec univerzaliziran kot oznaka za dvig in sprednjo izgovorjavo za soglasnike in samoglasnike.
- Cedilla (cedilla, ¸): izbira cedille za zlite glasove (`ş`) temelji na romunski (`ș, ț`) in turški (`ç, ş`) tradiciji; omogoča izogibanje dvočrkjem v plasti Unicode ob ohranjanju načela „en grafem - en fonem“.
- Breve (breve, ˘): prevzet iz beloruske latinice (`ŭ`) in romunščine; intuitivno nakazuje nesložnost ali kratkost (drsniki `/j/, /w/).
- Gravis (grave, `): v slavistiki in bolgarski transliteraciji uporabljen za retrakcijo samoglasnika ali specifičen naglas. V sistemu je rezerviran za retrofleksijo in zadnjo vrsto kot vizualni kontrapunkt ostivcu.

### 6.2. Utemeljitev izbire ASCII kombinacij
Plast ASCII je zasnovana za delo v pogojih omejenega kodiranja, zanašajoč se na pristope QWERTY, ki so uporabnikom znani:

- H‑dvočrkja (`zh, sh, ch`): prevzeta iz angleškega pravopisa in sistemov transliteracije cirilice (BGN/PCGN); prepoznavna za uporabnike latinice.
- Apostrof (`'`): klasična oznaka palatalizacije; položaj pred ali za črko daje prožnost brez uvajanja novih črk.
- Navpična črta (`|`): cevovod se uporablja za jasno ločevanje komponent zlitih glasov (npr. `d|z`, `t|s`); preprečuje napačno branje kot zaporednih glasov.
- Tilda (`~`): tradicionalni simbol nazalizacije (portugalščina, IPA), lahko dostopen na tipkovnici.
- Črka `w`: uporablja se kot ASCII-ekvivalent kombiniranega brevea (U+0306). Zamisel je prevzeta iz beloruske latinice (Łacinka), kjer `ŭ` označuje polsamoglasniški /w/; pri ASCII-transliteraciji beloruščine se `ŭ` nadomesti z `w`. Ta konvencija (`w` ↔ breve) je bila nato razširjena na vse kontekste označevanja drsnikov in polzlogovnosti: tekočo metatezo (olo→lw, oro→rw, omo→mw, ono→nw), labializacijo (ė→ew, ȯ→uw), kot tudi izposojenke (w→vw).

### 6.3. Zavrnjene alternative in sistemska tveganja
Alternative so bile preučene in zavrnjene iz tehničnih in ergonomskih razlogov:

- Pika nad/pod: slaba vidljivost pri majhnih velikostih pisave in na zaslonih z nizko ločljivostjo; pika pod črko se zlije s podčrtajem ali spodnjim robom vrstice, kar je kritično za OCR.
- Cirkumfleks (`^`): povezan s francoščino in esperantom; za slovanske potrebe deluje tuje in preobremenjuje zgornji del črke.
- Uporaba samo dvočrkij v Unicode (poljski model): krši načelo „en fonem - ena kodna točka“ in izkrivlja metrike razdalj (npr. Levenshtein).
- Podvajanje soglasnikov za mehkobo (`ss, zz`): ustvarja dvoumnosti z geminatami v bolgarščini in ruščini na stiku morfemov.
- Uporaba `j` za palatalizacijo (srbohrvaški model `nj, lj`): vodi do zamenjav pred samoglasniki; v Medžuslavici je `j` rezerviran za jotacijo.

Sedanji sistem tako predstavlja ravnovesje med zgodovinsko prepoznavnostjo in tehnično učinkovitostjo, s čimer zmanjšuje verjetnost grafičnih kolizij pri avtomatizirani obdelavi.
## 7. Sklep  

Dvoslojna zasnova Medžuslavice združuje minimalne strojne zahteve z akademsko natančnostjo. Načelo izomorfije »grafema ↔ fonem« zagotavlja strogo dekodibilnost, celovita fonemska pokritost pa abecedo postavlja kot učinkovito orodje za primerjalnoslovanske študije, računalniško leksikografijo in samodejno razvrščanje jezikovnih podatkov.

## 8. Dopolnila
### 8.1. Prednost nalaganja diakritičnih znakov, pravila njihovega razvrščanja in normalizacija zapisov
**Cilj te točke** - določiti enoten in nedvoumen vrstni red nalaganja diakritičnih znakov na osnovne črke, opisati vedenje pri kombinaciji več značilnosti na enem grafemu, določiti format normalizacije za shranjevanje in izpis ter navesti, kako ravnati z medčrkovnimi oznakami za koartikulacijo. Spodaj so navedene definicije, splošno načelo, koračni algoritem generiranja, pravila za reševanje konfliktov, priporočila za normalizacijo in nadzor kakovosti.

##### 8.1.1. Definicije
* **Osnovna črka** - znak brez diakritike (npr.: `s`, `z`, `a`, `ı`, `ȷ`).
* **Kombinirani diakritični znak** - znak, ki se priključi osnovni črki in se vizualno namesti nad ali pod njo. V standardu Unicode so to znaki tipa *Combining*, na primer:

  * spodnji: **COMBINING CEDILLA** (U+0327), **COMBINING OGONEK** (U+0328), **COMBINING LOW LINE** (U+0332);
  * zgornji: **COMBINING CARON** (U+030C), **COMBINING ACUTE ACCENT** (U+0301), **COMBINING GRAVE ACCENT** (U+0300), **COMBINING BREVE** (U+0306), **COMBINING TILDE** (U+0303).
* **Grafemski grozd** - zaporedje „osnovna črka + vsa njena diakritika“ kot enota zapisa. Znotraj grozda se **nikoli** ne vstavljajo presledki, vezaji ali drugi ločilni znaki.
* **Medčrkovna oznaka koartikulacije** - **COMBINING LOW LINE** (U+0332), ki se nanese na vsako od povezanih črk para ali verige, s čimer jih vizualno „poveže“ v enoten artikulacijski kompleks.

#### 8.1.2. Splošno načelo razvrščanja
Vrstni red nalaganja diakritike odraža „logiko artikulacije“: najprej se fiksiraju **osnovne spodnje značilnosti** (dentalnost, nazalnost, koartikulacijska vezava), nato se precizirajo **zgornje značilnosti mesta in načina artikulacije** (postalveolarnost, palatalizacija, retrakcija, kratkost/drsnik), in šele nato se po potrebi navede **dolžina**. Takšen vrstni red:

1. naredi branje in samodejno razčlenjevanje predvidljiva;
2. se dobro ujema z obstoječimi tipografskimi pogoni (manj vizualnih konfliktov);
3. zagotavlja stabilno obrnljivost ASCII ↔ Unicode brez kontekstualnih hevristik.

#### 8.1.3. Vrstni red nalaganja (formulacija pravila)
**Pravilo razvrščanja:**
**Najprej vsa spodnja diakritika**, nato **vsa zgornja diakritika**, nato **znak za dolžino**, če obstaja.

* **Spodnja diakritika (znotraj grozda se nanese prva):**

  1. **COMBINING CEDILLA** (U+0327) - dentalnost in afrikacija (npr. `s` + U+0327 = „s“ s cedillo, torej fonem /t͡s/);
  2. **COMBINING OGONEK** (U+0328) - ogonek, uporabljen v projektu za posebne primere koartikulacije v kombinacijah tipa „šč“;
  3. **COMBINING CIRCUMFLEX ACCENT BELOW** (U+032D) - cirkumfleks spodnji, nadomešča sočasno cedilo in ogonek (npr. `s` + U+032D = **s̭**, tj. fonem /t͡s/ s koartikulacijo);
  4. **COMBINING LOW LINE** (U+0332) - podčrtaj za koartikulacijo. Če vezava zajema dve sosednji črki, **vsaka** od njiju dobi svoj U+0332.

* **Zgornja diakritika (nanese se po spodnji, znotraj istega grozda):**

  1. **COMBINING CARON** (U+030C) - postalveolarnost (sičniki „s kupolo“);
  2. **COMBINING ACUTE ACCENT** (U+0301) - palatalizacija in frontacija;
  3. **COMBINING GRAVE ACCENT** (U+0300) - retrakcija, pomik nazaj;
  4. **COMBINING BREVE** (U+0306) - kratkost, drsnik, zložnost;
  5. **COMBINING TILDE** (U+0303) - nazalizacija samoglasnikov.

* **Znak za dolžino (nanese se kot zadnji, po vsej diakritiki):**

  * **ASCII-dvopičje** `:` ali **MODIFIER LETTER TRIANGULAR COLON** (U+02D0). Podrobnosti izbire simbola in poligrafske zamenjave so navedene v točki 13.5.

**Končna formula:**
`OSNOVNA_ČRKA + [spodnja diakritika] + [zgornja diakritika] + [dolžina]`

#### 8.1.9. Nadzor kakovosti in testiranje
* Za vsako črko, ki nosi diakritiko, je treba preverjati:

  1. pravilnost **vrstnega reda** znakov (spodnji → zgornji → dolžina);
  2. odsotnost „zablodanih“ presledkov in ločil **znotraj** grozda;
  3. pravilnost prikaza v ciljnih pisavah (priporočene družine brez serifov s podporo *Combining Diacritics*);
  4. odpornost na pretvorbe **NFD ↔ NFC** v sistemih stavljenja in izvoza v PDF.
* Priporoča se vzdrževanje samodejnih enotnih testov, ki preverjajo skladnost zaporedij kodnih točk s specifikacijo, navedeno v tej točki.
