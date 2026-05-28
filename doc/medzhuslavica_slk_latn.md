<!-- Language: Slovak (Latin) -->
# Medžuslavica — univerzálna slovanská abeceda

## 1. Rozšírené ciele nového písma

**Medžuslavica** je umelo vytvorený univerzálny grafický systém navrhnutý na úplnú reprezentáciu foném všetkých súčasných slovanských jazykov. Grafematika vznikla *ex nihilo* a striktne uplatňuje princíp izomorfie **(jedna graféma ↔ jeden foném)**.

1. **Dvojvrstvová architektúra „ASCII ↔ Unicode“**  
   *V bežnej textovej komunikácii* postačuje čistý ASCII kompatibilný so štandardnou klávesnicou QWERTY.  
   *V akademickej a vydavateľskej praxi* sa ten istý text jednoznačne prevádza do rozšíreného Unicode s nadradovými a podradovými diakritikami a novými grafémami; konverzia je obojstranne jednoznačná.   

2. **Absolútne fonematické pokrytie**  
   Systém zahŕňa artikulačné inventáre približne dvadsiatich slovanských idiomov vrátane dialektálnych a historických podôb.

3. **Princíp izomorfie graféma ↔ foném**  
   Každému fonému prislúcha buď základné písmeno, alebo písmeno s jediným diakritickým znakom; digrafy a trigrafy sú z Unicode-vrstvy vylúčené.

4. **Jednoznačná transkripcia a formálne porovnanie**  
   Ľubovoľný reťazec zapísaný Medžuslavicou sa deterministicky prekladá na unikátnu IPA-sekvenciu, takže metrické algoritmy (Levenshtein–Damerau, n-gramy) možno použiť bez predchádzajúcej normalizácie korpusov.

5. **Minimalizácia nadbytočnej grafiky**  
   Diakritické znaky sa zavádzajú výlučne vtedy, keď niesú informáciu; dekoratívne prvky sa neuplatňujú.

6. **Optimalizácia pre počítačové spracovanie**  
   Striktná korelácia „foném ↔ kódový bod“ uľahčuje implementáciu font-engines a databázové ukladanie, pričom možnosť uchovávať text v čistom ASCII garantuje kompatibilitu so systémami s limitovanou podporou Unicode.


## 2. Kľúčové princípy a pravidlá diakritiky

| Pravidlo | ASCII | Unicode | Diakritika | Vysvetlenie v ASCII | Slovo | MFA | Medžuslavica | Jazyk |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Jotované samohlásky | ja | a̧ | Sedilj | j pred samohláskou | jablko | /ˈjabɫkɔ/ | **a̧**blko | slovenský |
| Frikativizované spoluhlásky | zh | ž | Karon | h po spoluhláske | život | /ʒiˈvot/ | **ž**ı́vot | slovenský |
| Frontované samohlásky | 'y | ı́ | Akút | ' pred samohláskou | ikra | /iˈkra/ | **ı́**kra | slovenský |
| Palatalizované spoluhlásky | s' | ś | Akút | ' po samohláske | kôň | /kɔɲ/ | ko**ń** | slovenský |
| Post-dentálne afrikáty | t\|s | ş | Sedilj | koartikulačné \| medzi spoluhláskami | cena | /t͡sɛˈna/ | **ş**ena | slovenský |
| Pred‑dentálne afrikáty | sh\|t | š̨ | Ognjek | koartikulačné \| medzi spoluhláskami | щавел | /ˈʃ͡tavɛl/ | **š̨**avel | bulharský |
| Retroflexné spoluhlásky | `l | l̀ | Gravis | ` pred spoluhláskou | łódź | /wut͡ɕ/ | **l̀**u**z̧̋** | poľský |
| Složné/polusamohlásky/glajdy | uw | ǔ | Breve | w po písmene | ŭtka | /ˈu̯tka/ | **ǔ**tka | bieloruský |
| Koartikulácia | sh\|t\|sh | š̨ ̲š̲ | Podčiarkovanie | koartikulačné \| medzi písmenami | щукa | /ʃ͡t͡ʃukɐ/ | **š̨ ̲š̲**uka | ukrajinský |
| Nazálne samohlásky | a~ | ã | Tilda | ~ po písmene | mąż | /mɔ̃ʂ/ | m**ã**`ž | poľský |
| Dlhé samohlásky | a: | a: | Nema | : po samohláske | kráva | /kraːva/ | kr**a:**va | český |
| Retrirované samohlásky | `y | ı̀ | Gravis | ` pred samohláskou | ъгъл | /ɤɡɤl/ | **ı̀**g**ı̀**l | bulharský |
| Súčasná frikativizácia s retroflexiou | `sh | s̏ | Dvojitý gravis | nezjednodušuje sa | шаша | /ʂaʂa/ | **s̏**a**s̏**a | bieloruský |
| Súčasná frikativizácia s palatalizáciou | sh' | s̋ | Dvojitý akút | nezjednodušuje sa | śruba | /ˈɕruba/ | **s̋**ruba | poľský |
| Súčasný glajd s retroflexiou/retrakciou | `lw | l̏ | Dvojitý gravis | nezjednodušuje sa | czoło | /t͡ʂɔwɔ/ | s̏**l̏** | poľský |
| Súčasný glajd s palatalizáciou/frontáciou | l'w | l̋ | Dvojitý akút | nezjednodušuje sa | полёт | /poˈlʲot/ | p**l̋**t | ruský |
| Súčasná pred- a post-dentálna afrikáta | t\|s\|t | s̭ | Cirkumflex dolný | nezjednodušuje sa | detstvo | /ˈɟetstvɔ/ | d́e**s̭**vo | slovenský |

## 3. Základná abeceda (bez diakritiky)

| Písmeno | ASCII | IPA       | Jazyk  | Slovo      | IPA slova   | U-Medžuslavica |
|---------|-------|-----------|--------|------------|-------------|----------------|
| a       | /a/   | slovenský | auto   | /ˈaftɔ/    | **a**uto    |
| ı       | /ɨ/   | slovenský | myš    | /mɪʃ/      | m**ı**š     |
| e       | /e/   | slovenský | éra    | /ˈera/     | **e**ra     |
| o       | /o/   | slovenský | osa    | /oˈsa/     | **o**sa     |
| ȷ́      | /j/   | slovenský | raj    | /raj/      | ra**ȷ́**    |
| l       | /l/   | slovenský | luk    | /luk/      | **l**uk     |
| m       | /m/   | slovenský | matka  | /ˈmatka/   | **m**atka   |
| n       | /n/   | slovenský | nos    | /nɔs/      | **n**os     |
| r       | /r/   | slovenský | ruka   | /ruˈka/    | **r**uka    |
| b       | /b/   | slovenský | brat   | /brat/     | **b**rat    |
| p       | /p/   | slovenský | pole   | /ˈpɔlɛ/    | **p**ole    |
| d       | /d/   | slovenský | dom    | /dɔm/      | **d**om     |
| t       | /t/   | slovenský | tom    | /tɔm/      | **t**om     |
| g       | /ɡ/   | slovenský | golier | /ˈɡɔli̯er/ | **g**oĺıer |
| k       | /k/   | slovenský | kraj   | /kraj/     | **k**raȷ́   |
| v       | /v/   | slovenský | voda   | /voˈda/    | **v**oda    |
| f       | /f/   | slovenský | forma  | /ˈfɔrma/   | **f**orma   |
| z       | /z/   | slovenský | zora   | /zoˈra/    | **z**ora    |
| s       | /s/   | slovenský | svet   | /svɛt/     | **s**vet    |

## 4. Složné/riedke spojenia grafémov a dovolené zjednodušenia

| Príklad              | Jazyk                 | ASCII     | Unicode  | Zjednodušenie ASCII | Zjednodušenie Unicode | Slovo    | MFA             | ASCII-Medžuslavica     | U-Medžuslavica     | Opis použitia                                                                             |
|----------------------|-----------------------|-----------|----------|---------------------|-----------------------|----------|-----------------|------------------------|--------------------|-------------------------------------------------------------------------------------------|
| **rz**               | poľský                | `zh       | `ž      |                     |                       | rzeka    | /ʐɛka/          | **`zh**eka             | **`ž**eka         | Spojenie **r** a **z** («rz»): karon nad *z*, podčiarkovanie spája písmená v jednu fonému |
| **ř**                | český/slovenský       | `rzh      | r̀ž      |                     |                       | řeka     | /ˈr̝ɛka/         | **`rzh**eka             | **r̀ž**eka          | České/slovenské písmeno **ř**: háčik nad *z*, gravis nad *r*, označuje /r̝/ |
| **ł**                | poľský                | `l        | `l       |                     |                       | łódź     | /wut͡ɕ/         | **`l**u**dzh'**        | **l̀**u**ž̧'**    |                                                                                           |
| **ў**                | bieloruský            | uw        | ŭ       |                     |                       | ŭrok     | /u̯rok/         | **uw**rok              | **ŭ**rok          |                                                                                           |
| **ž**/**ж**          | ktorýkoľvek slovanský | zh        | ž       |                     |                       | žltý     | /ˈʒɫtiː/        | **zh**lti:             | **ž**lt́ı:        |                                                                                           |
| **š**/**ш**          | ktorýkoľvek slovanský | sh        | š       |                     |                       | šapka    | /ˈʃapka/        | **sh**apka             | **š**apka         |                                                                                           |
| **щ**                | ukrajinský            | sh\|t\|sh | š̨ ̲š̲ | shtsh               | š̨ š                | щука     | /ʃ͡t͡ʃukɐ/      | **shtsh**uka           | **š̨ š**uka      |                                                                                           |
| **щ**                | bulharský             | sh\|t     | š̨      | sht                 | š̨                   | щавел    | /ˈʃ͡tavɛl/      | **sht**av'el           | **š̨**av́el       |                                                                                           |
| **ъ**                | bulharský             | `y        | ı̀       |                     |                       | ъгъл     | /ɤɡɤl/          | **\`y**g&nbsp;**\`y**l | **ı̀**g**ı̀**l     |                                                                                           |
| **ѕ**/**dz**/**дз**  | ktorýkoľvek slovanský | d\|z      | z̧       | x                   | nie je dovolené       | ѕвон     | /d͡zvɔn/        | **x**von               | **z̧**von          | Používa sa v slovách, kde bolo pôvodne písmeno **ѕ** (zelo)                               |
| **ѓ**                | macedónsky            | d\|z'     | ź̧      | x'                  | nie je dovolené       | ѓавол    | /ˈɟavɔl/        | **x'**avol             | **ź̧**avol        |                                                                                           |
| **џ**/**dž**/**дж** | macedónsky/srbský     | d\|zh     | ž̧      | xh                  | nie je dovolené       | џем      | /d͡ʒɛm/         | **xh**em               | **ž̧**em          | Používa sa v slovách, kde bolo pôvodne písmeno **џ** (dže)                                |
| **đ**/**ђ**          | srbský/chorvátsky     | d\|zh'    | z̧̋     | xh'                 | nie je dovolené       | đavol    | /ˈd͡ʒavɔl/      | **xh'**avol            | **z̧̋**avol       |                                                                                           |
| **c**/**ц**/**ts**   | ktorýkoľvek slovanský | t\|s      | ş       | c                   | nie je dovolené       | cena     | /t͡sɛˈna/       | **c**ena               | **ş**ena          |                                                                                           |
| **ќ**                | macedónsky            | t\|s'     | ş́      | c'                  | nie je dovolené       | ќirilica | /ˈt͡sirilit͡sa/ | **c'**irilica          | **ş́**ıŕıĺışa  |                                                                                           |
| **č** / **ч**       | ktorýkoľvek slovanský | t\|sh     | ş̌      | ch                  | nie je dovolené       | čaša     | /ˈt͡ʃaʃa/       | **ch**asha             | **ş̌**aša         |                                                                                           |
| **ć**/**ћ**          | srbský/chorvátsky     | t\|sh'    | ş̋    | ch'                 | nie je dovolené       | ćirilica | /ˈt͡ʃirilit͡sa/ | **chi**rilica          | **ş̋ı́**ŕıĺışa | Používa sa v srbskom a chorvátskom, kde bolo pôvodne písmeno **ꙉ** (će)                   |
| **oro**/**оро**      | ktorýkoľvek slovanský | oro       | oro      | rw                  | r̆                    | ворона   | /vɐˈronə/       | v**rw**na              | v**r̆**na          | Východoslovanské plnohlasie *or; slabikotvorné *r̥ → rw v kompaktnej forme                                          |
| **olo**/**оло**      | ktorýkoľvek slovanský | olo       | olo      | lw                  | l̆                    | молоко   | /mɐlɐˈko/       | m**lw**ko              | m**l̆**ko          | Východoslovanské plnohlasie *ol; slabikotvorné *l̥ → lw v kompaktnej forme                                          |
| **omo**/**омо**      | ktorýkoľvek slovanský | omo       | omo      | mw                  | m̆                    | гомон    | /ˈɡomən/        | g**mw**n               | g**m̆**n           | Východoslovanské plnohlasie *om; slabikotvorné *m̥ → mw v kompaktnej forme                                                                         |
| **ono**/**оно**      | ktorýkoľvek slovanský | ono       | ono      | nw                  | n̆                    | звонок   | /zvɐˈnok/       | z**nw**k               | z**n̆**k           | Východoslovanské plnohlasie *on; slabikotvorné *n̥ → nw v kompaktnej forme                                                                         |
| **oło**              | poľský                | `lw       | l̏      |                     |                       | czoło    | /t͡ʂɔwɔ/        | **t\|`sh`lw**          | **s̏l̏**         | Poľské plnohlasie s ł; retroflexné *l̥ → `lw v kompaktnej forme                                                                        |
| **q**/**kw**/**kv**  | ktorýkoľvek slovanský | kw        | k̆       | q                   | k̆                    | kvóta    | /ˈkvɔta/        | **q**ota               | **k̆**ota          | Používa sa v požičaných slovách z latinčiny, kde bolo pôvodne písmeno **q**               |
| **w**                | ktorýkoľvek slovanský | uw        | ŭ       |                     |                       | watt     | /wɔt/           | **uw**att              | **ŭ**att          | Používa sa v požičaných slovách z latinčiny, kde bolo pôvodne písmeno **w**               |
| **x**                | ktorýkoľvek slovanský | k\|s      | k̲s̲     | ks                  | ks                    | kseroks  | /ˈksɛrɔks/      | **ks**ero**ks**        | **ks**ero**ks**    | Používa sa v požičaných slovách z gréčtiny, kde bolo pôvodne písmeno **ξ** (ksi)          |
| **i**/**і**/**и**    | ktorýkoľvek slovanský | 'y        | ı́       | i                   | недопустимо           | ива      | /"iva/          | **i**va                | **i**va            |                                                                                           |
| **ї**                | ukrajinský            | ji        | ı̧       |                     |                       | їжак     | /"iʒak/         | **j**izhak             | **ı̧**žak         |                                                                                           |
| **ё**                | ruský                 | jo        | o̧       |                     |                       | ёжик     | /"jo""ɨk/       | **j**ozhyk             | **o̧**žık         |                                                                                           |

## 5. Rozšírené aspekty používania

| Režim | Určenie | Technické predpoklady | Výhody | Obmedzenia |
|-------|---------|-----------------------|--------|------------|
| **ASCII** | e-mail, koncepty, CLI-nástroje | klávesnica QWERTY; neproporcionálne písmo | okamžitý vstup; priame full-textové vyhľadávanie (`grep`, `awk`) | dlhšie riadky pre pomocné znaky |
| **Unicode** | vedecké publikácie, lexikografia, sadzba | písma sans-serif (Noto Sans, Gentium Plus, Inter) s podporou *Combining Diacritics*; špeciálne rozloženie kláves | kompaktný zápis bez digrafov; presné umiestnenie diakritík | nutné kompatibilné písma; možné artefakty v starších PDF prehliadačoch |

### 5.1. Diakritické úrovne  
* **Nadradové** (akút, gravis, karón, breve) označujú „nadstavbové“ črty — palatalizáciu, frikatívizáciu, kvantitu, glide.  
* **Podradové** (sedila, ogonek, podčiarknutie) kódujú „podstavbové“ črty — retrakciu, nazalizáciu, koartikuláciu.  
* Pri kombinácii znakov sa najprv zapisujú podradové, potom nadradové diakritiky.

### 5.2. Dekódovanie nezávislé od kontextu  
Grafematický reťazec explicitne obsahuje všetky fonologické parametre; pozičné pravidlá čítania nie sú potrebné. Analytický modul prevádza text do IPA bez závislosti od kontekstu.

### 5.3. Di- a multigrafy  
*V ASCII-vrstve* sú povolené multigrafy (*d\|z*, *sh\|t*) pre rýchlejší vstup.  
*V Unicode-vrstve* tieto sekvencie nahrádza základné písmeno s diakritikou, čím sa zmenšuje grafická dĺžka slova.

### 5.4. Afrikáty a koartikulácia  
*V ASCII* možno použiť symboly *C*, *Q*, *X* pre historické grafémy **ѕ**, **ꙉ** a grécke **ξ**.  
*V Unicode* sa afrikáty rozkladajú na základné komponenty s podčiarknutím: /d͡z/ → *z̧*, /t͡ʃ/ → *ş̌*.

### 5.5. Typografické odporúčania  
Odporúčajú sa písma sans-serif s plnou podporou *Combining Diacritics*. V publikačných systémoch je vhodné ručne korigovať *mark positioning* (OpenType), aby sa predišlo vertikálnym „poskokom“ diakritík.


## 6. Genéza a systémové zdôvodnenie grafických riešení Medžuslavice
Výber diakritických znamienok pre vrstvu Unicode a znakových sekvencií pre režim ASCII v projekte Medžuslavica nie je náhodný. Predstavuje syntézu všeslovanských latinských tradícií, medzinárodných štandardov transliterácie (ISO 9, ALA-LC, BGN/PCGN) a požiadaviek strojovej logiky. Základom je princíp minimálneho kognitívneho odporu: použitie znakov, ktoré si používatelia už spájajú s určitými fonetickými črtami.

### 6.1. Zdôvodnenie výberu Unicode diakritiky
Diakritika v Medžuslavici je distribuovaná podľa hierarchie artikulačných čŕt, preberajúc ustálené vzory z prirodzených jazykov:

- Mäkčeň (háček, ˇ): vybraný na základe českej ortografie a chorvátskych reforiem. Je to de facto štandard pre označenie postalveolárnych (sykavých) spoluhlások v slovanskej latinke; zabezpečuje vizuálnu kontinuitu s češtinou, slovenčinou, slovinčinou a chorvátčinou.
- Dĺžeň (acute, ´): tradične používaný v poľštine (`ś, ć, ź, ń`) a srbčine (`ć`) na označenie palatalizácie. V Medžuslavici je dĺžeň univerzalizovaný ako značka zdvihu a prednej výslovnosti pre spoluhlásky a samohlásky.
- Cedilla (cedilla, ¸): výber cedilly pre afrikáty (`ş`) vychádza z rumunskej (`ș, ț`) a tureckej (`ç, ş`) tradície; umožňuje vyhnúť sa digrafom vo vrstve Unicode pri zachovaní princípu „jeden grafém — jeden foném“.
- Breve (breve, ˘): prevzaté z bieloruskej latinky (`ŭ`) a rumunčiny; intuitívne naznačuje neslabičnosť alebo krátkosť (glidy `/j/, /w/`).
- Gravis (grave, `): v slavistike a bulharskej transliterácii používaný pre retrakciu samohlásky alebo špecifický prízvuk. V systéme je vyhradený pre retroflexiu a zadný rad ako vizuálny kontrapunkt k dĺžňu.

### 6.2. Zdôvodnenie výberu ASCII kombinácií
Vrstva ASCII je navrhnutá pre prácu v podmienkach obmedzeného kódovania, spoliehajúc sa na prístupy QWERTY známe používateľom:

- H‑digrafy (`zh, sh, ch`): prevzaté z anglickej ortografie a systémov transliterácie cyriliky (BGN/PCGN); rozpoznateľné pre používateľov latinky.
- Apostrof (`'`): klasická značka palatalizácie; pozícia pred alebo za písmenom dáva flexibilitu bez zavádzania nových písmen.
- Zvislá čiara (`|`): rúra sa používa pre jasné oddelenie komponentov afrikát (napr. `d|z`, `t|s`); zabraňuje chybnému čítaniu ako po sebe idúcich hlások.
- Vlnovka (`~`): tradičný symbol nazalizácie (portugalčina, IPA), ľahko dostupný na klávesnici.
- Písmeno `w`: používa sa ako ASCII-ekvivalent kombinovaného breve (U+0306). Myšlienka je prevzatá z bieloruskej latinky (Łacinka), kde `ŭ` označuje polosamohlásku /w/; pri ASCII-transliterácii bieloruštiny sa `ŭ` nahrádza `w`. Táto konvencia (`w` ↔ breve) bola potom rozšírená na všetky kontexty označovania glidov a poloslabičnosti: plynnú metatézu (olo→lw, oro→rw, omo→mw, ono→nw), labializáciu (ė→ew, ȯ→uw), ako aj prevzatia (w→vw).

### 6.3. Zamietnuté alternatívy a systémové riziká
Alternatívy boli zvážené a zamietnuté z technických a ergonomických dôvodov:

- Bodka nad/pod: zlá viditeľnosť v malých veľkostiach písma a na obrazovkách s nízkym rozlíšením; bodka pod písmenom splýva s podčiarknutím alebo dolným okrajom riadku, čo je kritické pre OCR.
- Cirkumflex (`^`): spájaný s francúzštinou a esperantom; pre slovanské potreby vyzerá cudzorodo a preťažuje hornú doťažnicu písmena.
- Použitie iba digrafov v Unicode (poľský model): porušuje princíp „jeden foném — jeden kódový bod“ a skresľuje metriky vzdialeností (napr. Levenshtein).
- Zdvojenie spoluhlások pre mäkkosť (`ss, zz`): vytvára nejednoznačnosti s geminátami v bulharčine a ruštine na švíku morfém.
- Použitie `j` pre palatalizáciu (srbochorvátsky model `nj, lj`): vedie k zámenám pred samohláskami; v Medžuslavici je `j` vyhradené pre jotáciu.

Súčasný systém tak predstavuje rovnováhu medzi historickou rozpoznateľnosťou a technickou efektivitou, minimalizujúc pravdepodobnosť grafických kolízií pri automatizovanom spracovaní.
## 7. Záver  

Dvojvrstvová konštrukcia Medžuslavice spája minimálne hardvérové nároky s akademickou presnosťou. Princíp izomorfie „graféma ↔ foném“ zaručuje striktne dekódovateľný zápis a úplné fonematické pokrytie robí toto písmo účinným nástrojom pre porovnávaciu slavistiku, počítačovú lexikografiu a automatickú klasifikáciu jazykových dát.

## 8. Doplnky
### 8.1. Priorita ukladania diakritických znamienok, pravidlá ich vrstvenia a normalizácia zápisov
**Cieľ tohto bodu** — stanoviť jednotné a jednoznačné poradie ukladania diakritických znamienok na základné písmená, opísať správanie pri kombinácii viacerých čŕt na jednom graféme, určiť formát normalizácie pre ukladanie a výstup a tiež uviesť, ako zaobchádzať s medzipísmennými markermi koartikulácie. Nižšie sú uvedené definície, všeobecný princíp, krokový algoritmus generovania, pravidlá riešenia konfliktov, odporúčania pre normalizáciu a kontrolu kvality.

##### 8.1.1. Definície
* **Základné písmeno** — znak bez diakritiky (napr.: `s`, `z`, `a`, `ı`, `ȷ`).
* **Kombinované diakritické znamienko** — znak, ktorý sa pripája k základnému písmenu a vizuálne sa umiestňuje nad alebo pod ním. V štandarde Unicode sú to znaky typu *Combining*, napríklad:

  * dolné: **COMBINING CEDILLA** (U+0327), **COMBINING OGONEK** (U+0328), **COMBINING LOW LINE** (U+0332);
  * horné: **COMBINING CARON** (U+030C), **COMBINING ACUTE ACCENT** (U+0301), **COMBINING GRAVE ACCENT** (U+0300), **COMBINING BREVE** (U+0306), **COMBINING TILDE** (U+0303).
* **Grafémový klaster** — sekvencia „základné písmeno + všetky jeho diakritiky“ ako jednotka zápisu. Vnútri klastra sa **nikdy** nevkladajú medzery, spojovníky ani iné oddeľovacie znaky.
* **Medzipísmenný marker koartikulácie** — **COMBINING LOW LINE** (U+0332), ktorý sa nanáša na každé zo spriahnutých písmen páru alebo reťazca, čím ich vizuálne „zväzuje“ do jediného artikulačného komplexu.

#### 8.1.2. Všeobecný princíp vrstvenia
Poradie ukladania diakritiky odráža „logiku artikulácie“: najprv sa fixujú **základné dolné črty** (dentálnosť, nazálnosť, koartikulačná väzba), potom sa upresňujú **horné črty miesta a charakteru artikulácie** (postalveolárnosť, palatalizácia, retrakcia, krátkosť/glid), a až potom sa v prípade potreby uvádza **dĺžka**. Takéto poradie:

1. robí čítanie a automatický rozbor predvídateľnými;
2. dobre ladí s existujúcimi typografickými enginami (menej vizuálnych konfliktov);
3. zabezpečuje stabilnú obrátiteľnosť ASCII ↔ Unicode bez kontextových heuristík.

#### 8.1.3. Poradie ukladania (formulácia pravidla)
**Pravidlo vrstvenia:**
**Najprv všetky dolné diakritiky**, potom **všetky horné diakritiky**, potom **znak dĺžky**, ak existuje.

* **Dolné diakritiky (vnútri klastra sa nanášajú ako prvé):**

  1. **COMBINING CEDILLA** (U+0327) — dentálnosť a afrikácia (napr. `s` + U+0327 = „s“ s cedillou, teda fonéma /t͡s/);
  2. **COMBINING OGONEK** (U+0328) — ogonek, používaný v projekte pre špeciálne prípady koartikulácie v kombináciách typu „šč“;
  3. **COMBINING CIRCUMFLEX ACCENT BELOW** (U+032D) — cirkumflex dolný, nahrádza súčasnú cedilu a ogonek (napr. `s` + U+032D = **s̭**, t. j. foném /t͡s/ s koartikuláciou);
  4. **COMBINING LOW LINE** (U+0332) — podčiarknutie pre koartikuláciu. Ak väzba zasahuje dve susedné písmená, **každé** z nich dostane svoje U+0332.

* **Horné diakritiky (nanášajú sa po dolných, vnútri toho istého klastra):**

  1. **COMBINING CARON** (U+030C) — postalveolárnosť (sykavky „kopulou“);
  2. **COMBINING ACUTE ACCENT** (U+0301) — palatalizácia a frontácia;
  3. **COMBINING GRAVE ACCENT** (U+0300) — retrakcia, posun dozadu;
  4. **COMBINING BREVE** (U+0306) — krátkosť, glid, slabičnosť;
  5. **COMBINING TILDE** (U+0303) — nazalizácia samohlások.

* **Znak dĺžky (nanáša sa ako posledný, po všetkých diakritikách):**

  * **ASCII-dvojbodka** `:` alebo **MODIFIER LETTER TRIANGULAR COLON** (U+02D0). Podrobnosti výberu symbolu a polygrafickej náhrady sú uvedené v bode 13.5.

**Výsledný vzorec:**
`ZÁKLADNÉ_PÍSMENO + [dolné diakritiky] + [horné diakritiky] + [dĺžka]`

#### 8.1.9. Kontrola kvality a testovanie
* Pre každé písmeno nesúce diakritiku je nutné kontrolovať:

  1. správnosť **poradia** znakov (dolné → horné → dĺžka);
  2. absenciu „zatúlaných“ medzier a oddeľovačov **vnútri** klastra;
  3. správnosť zobrazenia v cieľových písmach (odporúčané rodiny bezpätkové s podporou *Combining Diacritics*);
  4. odolnosť voči prevodom **NFD ↔ NFC** v systémoch sadzby a exportu do PDF.
* Odporúča sa udržiavať automatické unit testy overujúce zhodu sekvencií kódových bodov so špecifikáciou uvedenou v tomto bode.
