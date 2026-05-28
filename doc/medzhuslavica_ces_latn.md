<!-- Language: Czech (Latin) -->
# Medžuslavica – univerzální slovanská abeceda

## 1. Rozšířené cíle nové abecedy

**Medžuslavica** je uměle konstruovaný univerzální grafický systém určený k úplné reprezentaci foném všech současných slovanských jazyků. Grafematika byla vytvořena *ex nihilo* a naplňuje princip izomorfie **(jedna graféma ↔ jedna fonéma)**.

1. **Dvouvrstvá architektura „ASCII ↔ Unicode“**  
   *V běžném písemném styku* postačí čisté ASCII kompatibilní se standardní klávesnicí QWERTY.  
   *V akademické a nakladatelské praxi* je tentýž text jednoznačně převáděn do rozšířeného Unicode s nad- a podřádkovými diakritiky a novými grafémami; převod je oboustranně jednoznačný.   

2. **Absolutní fonémické pokrytí**  
   Systém postihuje artikulační inventář zhruba dvaceti slovanských idiomů včetně dialektologických a historických segmentů.

3. **Princip izomorfie graféma ↔ fonéma**  
   Každé fonémě odpovídá buď základní litera, nebo litera s jediným diakritickým znakem; digrafy a trigrafy jsou z Unicode-vrstvy vyloučeny.

4. **Jednoznačná transkripce a formálně definovatelné srovnání**  
   Jakýkoli řetězec zapsaný Medžuslavicí se deterministicky převádí na unikátní posloupnost IPA, takže lze přímo aplikovat metrické algoritmy (Levenshtein-Damerau, n-gramy) bez předchozí normalizace korpusů.

5. **Minimalizace redundantní grafiky**  
   Diakritika se používá výhradně tehdy, když nese informaci; dekorativní znaky se nepřipouštějí.

6. **Optimalizace pro počítačové zpracování**  
   Striktní korelace „fonéma ↔ kódový bod“ usnadňuje implementaci typografických enginů a ukládání v databázích; možnost uchovávat text v čistém ASCII zaručuje kompatibilitu se systémy s omezenou podporou znakových sad.


## 2. Klíčové principy a pravidla diakritiky

| Pravidlo | ASCII | Unicode | Diakritika | Vysvětlení v ASCII | Slovo | MFA | Medžuslavica | Jazyk |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Jotované samohlásky | ja | a̧ | Sedilj | j před samohláskou | jablko | /ˈjabɫko/ | **a̧**blko | český |
| Frikativizované souhlásky | zh | ž | Karon | h po souhlásce | život | /ʒiˈvot/ | **ž**ı́vot | český |
| Frontované samohlásky | 'y | ı́ | Akút | ' před samohláskou | ikra | /iˈkra/ | **ı́**kra | český |
| Palatalizované souhlásky | s' | ś | Akút | ' po samohlásce | kůň | /kuːɲ/ | ku:**ń** | český |
| Post-dentální afrikáty | t\|s | ş | Sedilj | koartikulační \| mezi souhláskami | cena | /t͡sɛˈna/ | **ş**ena | český |
| Před‑dentální afrikáty | sh\|t | š̨ | Ognjek | koartikulační \| mezi souhláskami | щавел | /ˈʃ͡tavɛl/ | **š̨**avel | bulharský |
| Retroflexní souhlásky | l̀ | `l | Gravis | ` před souhláskou | łódź | /wut͡ɕ/ | **l̀**u**z̧̋** | polský |
| Složné/polusamohlásky/glajdy | uw | ǔ | Breve | w po písmenu | ŭtka | /ˈu̯tka/ | **ǔ**tka | běloruský |
| Koartikulace | sh\|t\|sh | š̨ ̲š̲ | Podtržení | koartikulační \| mezi písmeny | щукa | /ʃ͡t͡ʃukɐ/ | **š̨ ̲š̲**uka | ukrajinský |
| Nazální samohlásky | a~ | ã | Tilda | ~ po písmenu | mąż | /mɔ̃ʂ/ | m**ã**`ž | polský |
| Dlouhé samohlásky | a: | a: | Nema | : po samohlásce | kráva | /kraːva/ | kr**a:**va | český |
| Retrirované samohlásky | `y | ı̀ | Gravis | ` před samohláskou | ъгъл | /ɤɡɤl/ | **ı̀**g**ı̀**l | bulharský |
| Současná frikativizace s retroflexí | `sh | s̏ | Dvojitý gravis | nezjednodušuje se | шаша | /ʂaʂa/ | **s̏**a**s̏**a | běloruský |
| Současná frikativizace s palatalizací | sh' | s̋ | Dvojitý akut | nezjednodušuje se | śruba | /ˈɕruba/ | **s̋**ruba | polský |
| Současný glajd s retroflexí/retrakcí | `lw | l̏ | Dvojitý gravis | nezjednodušuje se | czoło | /t͡ʂɔwɔ/ | s̏**l̏** | polský |
| Současný glajd s palatalizací/frontací | l'w | l̋ | Dvojitý akut | nezjednodušuje se | полёт | /poˈlʲot/ | p**l̋**t | ruský |
| Současná před- a post-dentální afrikáta | t\|s\|t | s̭ | Cirkumflex dolní | nezjednodušuje se | dětství | /ˈɟɛtstviː/ | d́e**s̭**vi: | český |

## 3. Základní abeceda (bez diakritiky)

| Písmeno | ASCII | IPA   | Jazyk | Slovo    | IPA slova | U-Medžuslavica |
|---------|-------|-------|-------|----------|-----------|----------------|
| a       | /a/   | český | auto  | /ˈafto/  | **a**uto  |
| ı       | /ɪ/   | český | myš   | /mɪʃ/    | m**ı**š   |
| e       | /e/   | český | éra   | /ˈera/   | **e**ra   |
| o       | /o/   | český | osa   | /oˈsa/   | **o**sa   |
| ȷ́      | /j/   | český | ráj   | /raːj/   | ra:**ȷ́** |
| l       | /l/   | český | luk   | /luk/    | **l**uk   |
| m       | /m/   | český | matka | /ˈmatka/ | **m**atka |
| n       | /n/   | český | nos   | /nos/    | **n**os   |
| r       | /r/   | český | ruka  | /ruˈka/  | **r**uka  |
| b       | /b/   | český | brat  | /brat/   | **b**rat  |
| p       | /p/   | český | pole  | /ˈpolɛ/  | **p**ole  |
| d       | /d/   | český | dům   | /duːm/   | **d**u:m  |
| t       | /t/   | český | tom   | /tom/    | **t**om   |
| g       | /ɡ/   | český | guma  | /ˈguma/  | **g**uma  |
| k       | /k/   | český | kraj  | /kraj/   | **k**raȷ́ |
| v       | /v/   | český | voda  | /voˈda/  | **v**oda  |
| f       | /f/   | český | forma | /ˈforma/ | **f**orma |
| z       | /z/   | český | zora  | /zoˈra/  | **z**ora  |
| s       | /s/   | český | svět  | /svjɛt/  | **s**vȩt |

## 4. Složné/vzácné spojení grafémů a dovolená zjednodušení

| Příklad              | Jazyk                | ASCII     | Unicode  | Zjednodušení ASCII | Zjednodušení Unicode | Slovo    | MFA             | ASCII-Medžuslavica     | U-Medžuslavica     | Popis použití                                                                         |
|----------------------|----------------------|-----------|----------|--------------------|----------------------|----------|-----------------|------------------------|--------------------|---------------------------------------------------------------------------------------|
| **rz**               | polský               | `zh       | `ž      |                    |                      | rzeka    | /ʐɛka/          | **`zh**eka             | **`ž**eka         | Spojení **r** a **z** («rz»): karon nad *z*, podtržení spojuje písmena v jednu fonému |
| **ř**                | český/slovenský      | `rzh      | r̀ž      |                    |                      | řeka     | /ˈr̝ɛka/         | **`rzh**eka             | **r̀ž**eka          | České/slovenské písmeno **ř**: karon nad *z*, gravis nad *r*, označuje /r̝/ |
| **ł**                | polský               | `l        | `l       |                    |                      | łódź     | /wut͡ɕ/         | **`l**u**dzh'**        | **l̀**u**ž̧'**    |                                                                                       |
| **ў**                | běloruský            | uw        | ŭ       |                    |                      | ŭrok     | /u̯rok/         | **uw**rok              | **ŭ**rok          |                                                                                       |
| **ž**/**ж**          | kterýkoliv slovanský | zh        | ž       |                    |                      | žlutý    | /ˈʒɫutiː/       | **zh**luti:            | **ž**lut́ı:       |                                                                                       |
| **š**/**ш**          | kterýkoliv slovanský | sh        | š       |                    |                      | šapka    | /ˈʃapka/        | **sh**apka             | **š**apka         |                                                                                       |
| **щ**                | ukrajinský           | sh\|t\|sh | š̨ ̲š̲ | shtsh              | š̨ š               | щука     | /ʃ͡t͡ʃukɐ/      | **shtsh**uka           | **š̨ š**uka      |                                                                                       |
| **щ**                | bulharský            | sh\|t     | š̨      | sht                | š̨                  | щавел    | /ˈʃ͡tavɛl/      | **sht**av'el           | **š̨**av́el       |                                                                                       |
| **ъ**                | bulharský            | `y        | ı̀       |                    |                      | ъгъл     | /ɤɡɤl/          | **\`y**g&nbsp;**\`y**l | **ı̀**g**ı̀**l     |                                                                                       |
| **ѕ**/**dz**/**дз**  | kterýkoliv slovanský | d\|z      | z̧       | x                  | není dovoleno        | ѕвон     | /d͡zvon/        | **x**von               | **z̧**von          | Používá se ve slovech, kde bylo původně písmeno **ѕ** (zelo)                          |
| **ѓ**                | makedonský           | d\|z'     | ź̧      | x'                 | není dovoleno        | ѓавол    | /ˈɟavol/        | **x'**avol             | **ź̧**avol        |                                                                                       |
| **џ**/**dž**/**дж** | makedonský/srbský    | d\|zh     | ž̧      | xh                 | není dovoleno        | џем      | /d͡ʒɛm/         | **xh**em               | **ž̧**em          | Používá se ve slovech, kde bylo původně písmeno **џ** (dže)                           |
| **đ**/**ђ**          | srbský/chorvatský    | d\|zh'    | z̧̋     | xh'                | není dovoleno        | đavol    | /ˈd͡ʒavol/      | **xh'**avol            | **z̧̋**avol       |                                                                                       |
| **c**/**ц**/**ts**   | kterýkoliv slovanský | t\|s      | ş       | c                  | není dovoleno        | cena     | /t͡sɛˈna/       | **c**ena               | **ş**ena          |                                                                                       |
| **ќ**                | makedonský           | t\|s'     | ş́      | c'                 | není dovoleno        | ќirilica | /ˈt͡sirilit͡sa/ | **c'**irilica          | **ş́**ıŕıĺışa  |                                                                                       |
| **č** / **ч**        | kterýkoliv slovanský | t\|sh     | ş̌      | ch                 | není dovoleno        | čaša     | /ˈt͡ʃaʃa/       | **ch**asha             | **ş̌**aša         |                                                                                       |
| **ć**/**ћ**          | srbský/chorvatský    | t\|sh'    | ş̋    | ch'                | není dovoleno        | ćirilica | /ˈt͡ʃirilit͡sa/ | **chi**rilica          | **ş̌ı́**ŕıĺışa | Používá se v srbském a chorvatském, kde bylo původně písmeno **ꙉ** (će)               |
| **oro**/**оро**      | kterýkoliv slovanský | oro       | oro      | rw                 | r̆                   | ворона   | /vɐˈronə/       | v**rw**na              | v**r̆**na          | Východoslovanské plnohlasí *or; slabikotvorné *r̥ → rw v kompaktní formě                                       |
| **olo**/**оло**      | kterýkoliv slovanský | olo       | olo      | lw                 | l̆                   | молоко   | /mɐlɐˈko/       | m**lw**ko              | m**l̆**ko          | Východoslovanské plnohlasí *ol; slabikotvorné *l̥ → lw v kompaktní formě                                       |
| **omo**/**омо**      | kterýkoliv slovanský | omo       | omo      | mw                 | m̆                   | гомон    | /ˈɡomən/        | g**mw**n               | g**m̆**n           | Východoslovanské plnohlasí *om; slabikotvorné *m̥ → mw v kompaktní formě                                                                     |
| **ono**/**оно**      | kterýkoliv slovanský | ono       | ono      | nw                 | n̆                   | звонок   | /zvɐˈnok/       | z**nw**k               | z**n̆**k           | Východoslovanské plnohlasí *on; slabikotvorné *n̥ → nw v kompaktní formě                                                                     |
| **oło**              | polský               | `lw       | l̏      |                    |                      | czoło    | /t͡ʂɔwɔ/        | **t\|`sh`lw**          | **s̏l̏**         | Polské plnohlasí s ł; retroflexní *l̥ → `lw v kompaktní formě                                                                     |
| **q**/**kw**/**kv**  | kterýkoliv slovanský | kw        | k̆       | q                  | k̆                   | kvóta    | /ˈkvɔta/        | **q**ota               | **k̆**ota          | Používá se v přejatých slovech z latiny, kde bylo původně písmeno **q**               |
| **w**                | kterýkoliv slovanský | uw        | ŭ       |                    |                      | watt     | /wat/           | **uw**att              | **ŭ**att          | Používá se v přejatých slovech z latiny, kde bylo původně písmeno **w**               |
| **x**                | kterýkoliv slovanský | k\|s      | k̲s̲     | ks                 | ks                   | kseroks  | /ˈksɛroks/      | **ks**ero**ks**        | **ks**ero**ks**    | Používá se v přejatých slovech z řečtiny, kde bylo původně písmeno **ξ** (ksi)        |
| **i**/**і**/**и**    | kterýkoliv slovanský | 'y        | ı́       | i                  | недопустимо          | ива      | /"iva/          | **i**va                | **i**va            |                                                                                       |
| **ї**                | ukrajinský           | ji        | ı̧       |                    |                      | їжак     | /"iʒak/         | **j**izhak             | **ı̧**žak         |                                                                                       |
| **ё**                | ruský                | jo        | o̧       |                    |                      | ёжик     | /"jo""ɨk/       | **j**ozhyk             | **o̧**žık         |                                                                                       |

## 5. Rozšířené aspekty používání

| Režim | Určení | Technické předpoklady | Výhody | Omezení |
|-------|--------|-----------------------|--------|---------|
| **ASCII** | elektronická korespondence, pracovní koncepty, CLI-nástroje | klávesnice QWERTY; neproporcionální písmo | okamžitý vstup; přímé full-textové vyhledávání (`grep`, `awk`) | delší zápis kvůli servisním znakům |
| **Unicode** | vědecké publikace, lexikografické edice, sazba | písma sans-serif (Noto Sans, Gentium Plus, Inter) s podporou *Combining Diacritics*; speciální rozložení kláves | kompaktní zápis bez digrafů; korektní umisťování diakritik | nutnost kompatibilních písem; možné artefakty ve starších PDF prohlížečích |

### 5.1. Diakritické úrovně  
* **Nadřádkové** (akut, gravis, karon, breve) označují „nadstavbové“ rysy — palatalizaci, frikativizaci, kvantitu či glide.  
* **Podřádkové** (cedilla, ogonek, podtržení) kódují „podstavbové“ vlastnosti — retrakci, nazalizaci, koartikulaci.  
* Při kombinaci znaků se nejprve zapisují podřádkové, poté nadřádkové diakritiky.

### 5.2. Kontextově nezávislá dekódovatelnost  
Grafematický řetězec explicitně obsahuje všechny fonologické parametry; poziční čtecí pravidla nejsou zapotřebí. Analyzátor převádí text do IPA bez ohledu na kontext.

### 5.3. Di- a multigrafy  
*V ASCII* jsou povoleny multigrafy (*d\|z*, *sh\|t*) pro rychlý vstup.  
*V Unicode* jsou tyto sekvence nahrazeny základní literou s diakritikou, čímž se zkracuje grafická délka slova.

### 5.4. Afikáty a koartikulace  
*V ASCII* je možné použít symboly *C*, *Q*, *X* pro historické grafémy **ѕ**, **ꙉ** a řecké **ξ**.  
*V Unicode* se afrikáty rozkládají na základní komponenty s podtržením: /d͡z/ → *z̧*, /t͡ʃ/ → *ş̌*.

### 5.5. Typografická doporučení  
Preferují se sans-serif písma s plnou podporou *Combining Diacritics*. V publikačních systémech je vhodné ručně korigovat *mark positioning* (OpenType), aby se předešlo vertikálním „poskokům“ diakritik.


## 6. Geneze a systémové zdůvodnění grafických řešení Medžuslavice
Výběr diakritických znamének pro vrstvu Unicode a znakových sekvencí pro režim ASCII v projektu Medžuslavice není náhodný. Představuje syntézu všeslovanských latinských tradic, mezinárodních standardů transliterace (ISO 9, ALA-LC, BGN/PCGN) a požadavků strojové logiky. Základem je princip minimálního kognitivního odporu: použití znaků, které si mluvčí již spojují s určitými fonetickými rysy.

### 6.1. Zdůvodnění výběru Unicode diakritiky
Diakritika v Medžuslavici je distribuována podle hierarchie artikulačních rysů, přebírajíc ustálené vzory z přirozených jazyků:

- Háček (háček, ˇ): vybrán na základě české ortografie a chorvatských reforem. Je to de facto standard pro označení postalveolárních (sykavých) souhlásek ve slovanské latince; zajišťuje vizuální kontinuitu s češtinou, slovenštinou, slovinštinou a chorvatštinou.
- Čárka (acute, ´): tradičně používána v polštině (`ś, ć, ź, ń`) a srbštině (`ć`) pro označení palatalizace. V Medžuslavici je čárka univerzalizována jako značka zdvihu a přední výslovnosti pro souhlásky a samohlásky.
- Cedilla (cedilla, ¸): výběr cedilly pro afrikáty (`ş`) vychází z rumunské (`ș, ț`) a turecké (`ç, ş`) tradice; umožňuje vyhnout se spřežkám ve vrstvě Unicode při zachování principu „jeden grafém — jeden foném“.
- Breve (breve, ˘): převzato z běloruské latinky (`ŭ`) a rumunštiny; intuitivně naznačuje neslabičnost nebo krátkost (glidy `/j/, /w/`).
- Gravis (grave, `): ve slavistice a bulharské transliteraci používán pro retrakci samohlásky nebo specifický přízvuk. V systému je vyhrazen pro retroflexi a zadní řadu jako vizuální kontrapunkt k čárce.

### 6.2. Zdůvodnění výběru ASCII kombinací
Vrstva ASCII je navržena pro práci v podmínkách omezeného kódování, spoléhajíc na přístupy QWERTY známé uživatelům:

- H‑spřežky (`zh, sh, ch`): převzaty z anglické ortografie a systémů transliterace cyrilice (BGN/PCGN); rozpoznatelné pro uživatele latinky.
- Apostrof (`'`): klasický značka palatalizace; pozice před nebo za písmenem dává flexibilitu bez zavádění nových písmen.
- Svislá čára (`|`): roura se používá pro jasné oddělení komponent afrikát (např. `d|z`, `t|s`); zabraňuje chybnému čtení jako po sobě jdoucích hlásek.
- Vlnovka (`~`): tradiční symbol nazalizace (portugalština, IPA), snadno dostupný na klávesnici.
- Písmeno `w`: používá se jako ASCII-ekvivalent kombinovaného breve (U+0306). Myšlenka je převzata z běloruské latinky (Łacinka), kde `ŭ` označuje polosamohlásku /w/; při ASCII-transliteraci běloruštiny se `ŭ` nahrazuje `w`. Tato konvence (`w` ↔ breve) byla poté rozšířena na všechny kontexty označování glidů a poloslabičnosti: plynnou metatezi (olo→lw, oro→rw, omo→mw, ono→nw), labializaci (ė→ew, ȯ→uw), jakož i přejímky (w→vw).

### 6.3. Zamítnuté alternativy a systémová rizika
Alternativy byly zváženy a zamítnuty z technických a ergonomických důvodů:

- Tečka nad/pod: špatná viditelnost v malých velikostech písma a na obrazovkách s nízkým rozlišením; tečka pod písmenem splývá s podtržením nebo dolním okrajem řádku, což je kritické pro OCR.
- Cirkumflex (`^`): spojován s francouzštinou a esperantem; pro slovanské potřeby vypadá cizorodě a přetěžuje horní dotažnici písmene.
- Použití pouze spřežek v Unicode (polský model): porušuje princip „jeden foném — jeden kódový bod“ a zkresluje metriky vzdáleností (např. Levenshtein).
- Zdvojení souhlásek pro měkkost (`ss, zz`): vytváří nejednoznačnosti s geminátami v bulharštině a ruštině na švu morfémů.
- Použití `j` pro palatalizaci (srbochorvatský model `nj, lj`): vede k záměnám před samohláskami; v Medžuslavici je `j` vyhrazeno pro jotaci.

Současný systém tak představuje rovnováhu mezi historickou rozpoznatelností a technickou efektivitou, minimalizujíc pravděpodobnost grafických kolizí při automatizovaném zpracování.
## 7. Závěr  

Dvouvrstvá konstrukce Medžuslavice spojuje minimální hardwarové nároky s akademickou precizností. Princip izomorfie „graféma ↔ fonéma“ zajišťuje striktní dekódovatelnost a úplné fonémické pokrytí činí abecedu účinným nástrojem pro srovnávací slavistiku, počítačovou lexikografii a automatickou klasifikaci jazykových dat.

## 8. Doplňky
### 8.1. Priorita ukládání diakritických znamének, pravidla jejich vrstvení a normalizace zápisů
**Cíl tohoto bodu** — stanovit jednotné a jednoznačné pořadí ukládání diakritických znamének na základní písmena, popsat chování při kombinaci více rysů na jednom grafému, určit formát normalizace pro ukládání a výstup a také uvést, jak zacházet s mezipísmennými markery koartikulace. Níže jsou uvedeny definice, obecný princip, krokový algoritmus generování, pravidla řešení konfliktů, doporučení pro normalizaci a kontrolu kvality.

##### 8.1.1. Definice
* **Základní písmeno** — znak bez diakritiky (např.: `s`, `z`, `a`, `ı`, `ȷ`).
* **Kombinované diakritické znaménko** — znak, který se připojuje k základnímu písmenu a vizuálně se umísťuje nad nebo pod ním. Ve standardu Unicode jsou to znaky typu *Combining*, například:

  * dolní: **COMBINING CEDILLA** (U+0327), **COMBINING OGONEK** (U+0328), **COMBINING LOW LINE** (U+0332);
  * horní: **COMBINING CARON** (U+030C), **COMBINING ACUTE ACCENT** (U+0301), **COMBINING GRAVE ACCENT** (U+0300), **COMBINING BREVE** (U+0306), **COMBINING TILDE** (U+0303).
* **Grafémový klastr** — sekvence „základní písmeno + všechny jeho diakritiky“ jako jednotka zápisu. Uvnitř klastru se **nikdy** nevkládají mezery, spojovníky ani jiné oddělovací znaky.
* **Mezipísmenný marker koartikulace** — **COMBINING LOW LINE** (U+0332), který se nanáší na každé ze spřažených písmen páru nebo řetězce, čímž je vizuálně „svazuje“ do jediného artikulačního komplexu.

#### 8.1.2. Obecný princip vrstvení
Pořadí ukládání diakritiky odráží „logiku artikulace“: nejprve se fixují **základní dolní rysy** (dentálnost, nazálnost, koartikulační vazba), poté se upřesňují **horní rysy místa a charakteru artikulace** (postalveolárnost, palatalizace, retrakce, krátkost/glid), a teprve poté se v případě potřeby uvádí **délka**. Takové pořadí:

1. činí čtení a automatický rozbor předvídatelnými;
2. dobře ladí s existujícími typografickými enginy (méně vizuálních konfliktů);
3. zajišťuje stabilní obratitelnost ASCII ↔ Unicode bez kontextových heuristik.

#### 8.1.3. Pořadí ukládání (formulace pravidla)
**Pravidlo vrstvení:**
**Nejprve všechny dolní diakritiky**, poté **všechny horní diakritiky**, poté **znak délky**, pokud existuje.

* **Dolní diakritiky (uvnitř klastru se nanášejí jako první):**

  1. **COMBINING CEDILLA** (U+0327) — dentálnost a afrikace (např. `s` + U+0327 = „s“ s cedillou, tedy foném /t͡s/);
  2. **COMBINING OGONEK** (U+0328) — ogonek, používaný v projektu pro speciální případy koartikulace v kombinacích typu „šč“;
  3. **COMBINING CIRCUMFLEX ACCENT BELOW** (U+032D) — cirkumflex dolní, nahrazuje současnou cedilu a ogonek (např. `s` + U+032D = **s̭**, tj. foném /t͡s/ s koartikulací);
  4. **COMBINING LOW LINE** (U+0332) — podtržení pro koartikulaci. Pokud vazba zasahuje dvě sousední písmena, **každé** z nich dostane své U+0332.

* **Horní diakritiky (nanášejí se po dolních, uvnitř téhož klastru):**

  1. **COMBINING CARON** (U+030C) — postalveolárnost (sykavky „kopulí“);
  2. **COMBINING ACUTE ACCENT** (U+0301) — palatalizace a frontace;
  3. **COMBINING GRAVE ACCENT** (U+0300) — retrakce, posun dozadu;
  4. **COMBINING BREVE** (U+0306) — krátkost, glid, slabičnost;
  5. **COMBINING TILDE** (U+0303) — nazalizace samohlásek.

* **Znak délky (nanáší se jako poslední, po všech diakritikách):**

  * **ASCII-dvojtečka** `:` nebo **MODIFIER LETTER TRIANGULAR COLON** (U+02D0). Podrobnosti výběru symbolu a polygrafické náhrady jsou uvedeny v bodě 13.5.

**Výsledný vzorec:**
`ZÁKLADNÍ_PÍSMENO + [dolní diakritiky] + [horní diakritiky] + [délka]`

#### 8.1.9. Kontrola kvality a testování
* Pro každé písmeno nesoucí diakritiku je nutné kontrolovat:

  1. správnost **pořadí** znaků (dolní → horní → délka);
  2. absenci „zatoulaných“ mezer a oddělovačů **uvnitř** klastru;
  3. správnost zobrazení v cílových písmech (doporučené rodiny bezpatkové s podporou *Combining Diacritics*);
  4. odolnost vůči převodům **NFD ↔ NFC** v systémech sazby a exportu do PDF.
* Doporučuje se udržovat automatické unit testy ověřující shodu sekvencí kódových bodů se specifikací uvedenou v tomto bodě.
