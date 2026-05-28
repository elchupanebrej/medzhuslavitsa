<!-- Language: Croatian (Latin) -->
# Medžuslavica — univerzalni slavenski alfabet

## 1. Prošireni ciljevi nove abecede

**Medžuslavica** je umjetno konstruiran univerzalni grafički sustav namijenjen cjelovitoj reprezentaciji fonema svih suvremenih slavenskih jezika. Grafematika je izrađena *ex nihilo* i provodi načelo izomorfije **(jedna grafema ↔ jedan fonem)**.

1. **Dvoslojna arhitektura “ASCII ↔ Unicode”**  
   *U svakodnevnoj tekstualnoj komunikaciji* dovoljan je čisti ASCII, kompatibilan sa standardnom QWERTY-tipkovnicom.  
   *U znanstveno-izdavačkoj praksi* isti se tekst jednoznačno prevodi u prošireni Unicode s nad- i podrednim dijakriticima i novim grafemama; konverzija je obostrano jednoznačna.   

2. **Potpuno fonemsko pokriće**  
   Sustav obuhvaća artikulacijske inventare otprilike dvadeset slavenskih idioma, uključujući dijalektalnu i povijesnu leksiku.

3. **Načelo izomorfije grafema ↔ fonem**  
   Svakom se fonemu pridružuje osnovno slovo ili slovo s jednim jedinim dijakritikom; digrafi i trigrafi isključeni su iz Unicode-sloja.

4. **Jednoznačna transkripcija i formalizabilna usporedivost**  
   Svaki niz zapisan Medžuslavicom deterministički se pretvara u jedinstveni niz IPA-simbola, pa se metrički algoritmi (Levenshtein-Damerau, n-grami) mogu primijeniti bez prethodne normalizacije korpusa.

5. **Minimizacija suvišne grafike**  
   Dijakritički se znakovi uvode isključivo kada nose informaciju; dekorativni se znakovi ne rabe.

6. **Optimizacija za računalnu obradu**  
   Stroga korelacija „fonem ↔ kod-point“ olakšava izradu font-enginea i pohranu u bazama podataka, a mogućnost spremanja teksta u čistom ASCII-ju jamči kompatibilnost sa sustavima ograničene podrške Unicode-a.


## 2. Ključni principi i pravila dijakritike

| Pravilo | ASCII | Unicode | Dijakritika | Objašnjenje u ASCII | Riječ | MFA | Medžuslavica | Jezik |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Jotovani samoglasnici | ja | a̧ | Sedilj | j pred samoglasnikom | jabuka | /ˈjabuka/ | **a̧**buka | hrvatski |
| Frikativizirani suglasnici | zh | ž | Karon | h poslije suglasnika | život | /ʒivot/ | **ž**ı́vot | hrvatski |
| Frontovani samoglasnici | 'y | ı́ | Akut | ' pred samoglasnikom | ikra | /iˈkra/ | **ı́**kra | hrvatski |
| Palatalizirani suglasnici | s' | ś | Akut | ' poslije samoglasnika | konj | /koɲ/ | ko**ń** | hrvatski |
| Post-dentalni afrikati | t\|s | ş | Sedilj | koartikulacijsko \| med suglasnicima | cijena | /t͡sijena/ | **ş́**ıȩna | hrvatski |
| Pred‑dentalni afrikati | sh\|t | š̨ | Ognejk | koartikulacijsko \| med suglasnicima | щaвел | /ˈʃ͡tavɛl/ | **š̨**avel | bugarski |
| Retrofleksni suglasnici | l̀ | `l | Gravis | ` pred suglasnikom | łódź | /wut͡ɕ/ | **l̀**u**z̧̋** | poljski |
| Složeni/polusamoglasnici/glajdi | uw | ǔ | Breve | w poslije slova | ŭtka | /ˈu̯tka/ | **ǔ**tka | bjeloruski |
| Koartikulacija | sh\|t\|sh | š̨ ̲š̲ | Podvučenost | koartikulacijsko \| med literama | щукa | /ʃ͡t͡ʃukɐ/ | **š̨ ̲š̲**uka | ukrajinski |
| Nazalni samoglasnici | a~ | ã | Tilda | ~ poslije slova | mąż | /mɔ̃ʂ/ | m**ã**`ž | poljski |
| Dugi samoglasnici | a: | a: | Nema | : poslije samoglasnika | kráva | /kraːva/ | kr**a:**va | češki |
| Retrirovani samoglasnici | `y | ı̀ | Gravis | ` pred samoglasnikom | ъгъл | /ɤɡɤl/ | **ı̀**g**ı̀**l | bugarski |
| Istodobna frikativizacija s retrofleksijom | `sh | s̏ | Dvostruki gravis | ne pojednostavljuje se | шаша | /ʂaʂa/ | **s̏**a**s̏**a | bjeloruski |
| Istodobna frikativizacija s palatalizacijom | sh' | s̋ | Dvostruki akut | ne pojednostavljuje se | śruba | /ˈɕruba/ | **s̋**ruba | poljski |
| Istodobni glajd s retrofleksijom/retrakcijom | `lw | l̏ | Dvostruki gravis | ne pojednostavljuje se | czoło | /t͡ʂɔwɔ/ | s̏**l̏** | poljski |
| Istodobni glajd s palatalizacijom/frontacijom | l'w | l̋ | Dvostruki akut | ne pojednostavljuje se | полёт | /poˈlʲot/ | p**l̋**t | ruski |
| Istodobna pred- i post-dentalna afrikata | t|s|t | s̭ | Cirkumfleks donji | ne pojednostavljuje se | bratstvo | /bratstʋo/ | bra**s̭**vo | hrvatski |

## 3. Osnovni alfabet (bez dijakritike)

| Slovo | ASCII | IPA      | Jezik  | Riječ    | IPA riječi  | U-Medžuslavica |
|-------|-------|----------|--------|----------|-------------|----------------|
| a     | /a/   | hrvatski | auto   | /ˈauto/  | **a**uto    |
| ı     | /ı/   | hrvatski | miš    | /mɪʃ/    | m**ı**š     |
| e     | /e/   | hrvatski | era    | /ˈera/   | **e**ra     |
| o     | /o/   | hrvatski | osa    | /oˈsa/   | **o**sa     |
| ȷ́    | /j/   | hrvatski | raj    | /râj/    | ra**ȷ́**    |
| l     | /l/   | hrvatski | luk    | /luk/    | **l**uk     |
| m     | /m/   | hrvatski | majka  | /ˈmajka/ | **m**aj́ka  |
| n     | /n/   | hrvatski | nos    | /nos/    | **n**os     |
| r     | /r/   | hrvatski | ruka   | /ruˈka/  | **r**uka    |
| b     | /b/   | hrvatski | brat   | /brat/   | **b**rat    |
| p     | /p/   | hrvatski | polje  | /ˈpoʎe/  | **p**oĺe   |
| d     | /d/   | hrvatski | dom    | /dom/    | **d**om     |
| t     | /t/   | hrvatski | tom    | /tom/    | **t**om     |
| g     | /g/   | hrvatski | glava  | /ˈglava/ | **g**lava   |
| k     | /k/   | hrvatski | kraj   | /kraj/   | **k**raȷ́   |
| v     | /v/   | hrvatski | voda   | /voˈda/  | **v**oda    |
| f     | /f/   | hrvatski | forma  | /ˈforma/ | **f**orma   |
| z     | /z/   | hrvatski | zora   | /zoˈra/  | **z**ora    |
| s     | /s/   | hrvatski | svijet | /svijet/ | **s**v́ıȩt |

## 4. Složeni/rijetki spojevi grafema i dopuštena pojednostavljenja

| Primjer              | Jezik               | ASCII     | Unicode  | Pojednostavljenje ASCII | Pojednostavljenje Unicode | Riječ    | MFA             | ASCII-Medžuslavica     | U-Medžuslavica     | Opis primjene                                                                       |
|----------------------|---------------------|-----------|----------|-------------------------|---------------------------|----------|-----------------|------------------------|--------------------|-------------------------------------------------------------------------------------|
| **rz**               | poljski              | `zh       | `ž      |                         |                           | rzeka    | /ʐɛka/          | **`zh**eka             | **`ž**eka         | Spoj **r** i **z** («rz»): karon nad *z*, podvučenost povezuje slova u jednu fonemu |
| **ř**                | češki/slovački       | `rzh      | r̀ž      |                         |                           | řeka     | /ˈr̝ɛka/         | **`rzh**eka             | **r̀ž**eka          | Češko/slovačko slovo **ř**: karon nad *z*, gravis nad *r*, označuje /r̝/              |
| **ł**                | poljski             | `l        | `l       |                         |                           | łódź     | /wut͡ɕ/         | **`l**u**dzh'**        | **l̀**u**ž̧'**    |                                                                                     |
| **ў**                | bjeloruski          | uw        | ŭ       |                         |                           | ŭrok     | /u̯rok/         | **uw**rok              | **ŭ**rok          |                                                                                     |
| **ž**/**ж**          | bilo koji slavenski | zh        | ž       |                         |                           | žuti     | /ˈʒuti/         | **zh**uti              | **ž**ut́ı         |                                                                                     |
| **š**/**ш**          | bilo koji slavenski | sh        | š       |                         |                           | šapka    | /ˈʃapka/        | **sh**apka             | **š**apka         |                                                                                     |
| **щ**                | ukrajinski          | sh\|t\|sh | š̨ ̲š̲ | shtsh                   | š̨ š                    | щука     | /ʃ͡t͡ʃukɐ/      | **shtsh**uka           | **š̨ š**uka      |                                                                                     |
| **щ**                | bugarski            | sh\|t     | š̨      | sht                     | š̨                       | щавел    | /ˈʃ͡tavɛl/      | **sht**av'el           | **š̨**av́el       |                                                                                     |
| **ъ**                | bugarski            | `y        | ı̀       |                         |                           | ъгъл     | /ɤɡɤl/          | **\`y**g&nbsp;**\`y**l | **ı̀**g**ı̀**l     |                                                                                     |
| **ѕ**/**dz**/**дз**  | bilo koji slavenski | d\|z      | z̧       | x                       | nije dopušteno            | ѕвон     | /d͡zvon/        | **x**von               | **z̧**von          | Koristi se u riječima gdje je prvobitno bilo slovo **ѕ** (zelo)                     |
| **ѓ**                | makedonski          | d\|z'     | ź̧      | x'                      | nije dopušteno            | ѓавол    | /ˈɟavol/        | **x'**avol             | **ź̧**avol        |                                                                                     |
| **џ**/**dž**/**дж** | makedonski/hrvatski | d\|zh     | ž̧      | xh                      | nije dopušteno            | џем      | /d͡ʒɛm/         | **xh**em               | **ž̧**em          | Koristi se u riječima gdje je prvobitno bilo slovo **џ** (dže)                      |
| **ђ**/**đ**          | hrvatski/srpski     | d\|zh'    | z̧̋     | xh'                     | nije dopušteno            | đavol    | /ˈd͡ʒavol/      | **xh'**avol            | **z̧̋**avol       |                                                                                     |
| **c**/**ц**/**ts**   | bilo koji slavenski | t\|s      | ş       | c                       | nije dopušteno            | cena     | /t͡sena/        | **c**ena               | **ş**ena          |                                                                                     |
| **ќ**                | makedonski          | t\|s'     | ş́      | c'                      | nije dopušteno            | ќirilica | /ˈt͡sirilit͡sa/ | **c'**irilica          | **ş́**ıŕıĺışa  |                                                                                     |
| **č**/**ч**         | bilo koji slavenski | t\|sh     | ş̌      | ch                      | nije dopušteno            | čaša     | /ˈt͡ʃaʃa/       | **ch**asha             | **ş̌**aša         |                                                                                     |
| **ć**/**ћ**          | hrvatski/srpski     | t\|sh'    | ş̋    | ch'                     | nije dopušteno            | ćirilica | /ˈt͡ʃirilit͡sa/ | **chi**rilica          | **ş̌ı́**ŕıĺışa | Koristi se u hrvatskom i srpskom gdje je prvobitno bilo slovo **ꙉ** (će)            |
| **oro**/**оро**      | bilo koji slavenski | oro       | oro      | rw                      | r̆                        | ворона   | /vɐˈronə/       | v**rw**na              | v**r̆**na          | Istočnoslavensko punoglasje *or; slogovno *r̥ → rw u kompaktnoj formi                                       |
| **olo**/**оло**      | bilo koji slavenski | olo       | olo      | lw                      | l̆                        | молоко   | /mɐlɐˈko/       | m**lw**ko              | m**l̆**ko          | Istočnoslavensko punoglasje *ol; slogovno *l̥ → lw u kompaktnoj formi                                       |
| **omo**/**омо**      | bilo koji slavenski | omo       | omo      | mw                      | m̆                        | гомон    | /ˈɡomən/        | g**mw**n               | g**m̆**n           | Istočnoslavensko punoglasje *om; slogovno *m̥ → mw u kompaktnoj formi                                                                   |
| **ono**/**оно**      | bilo koji slavenski | ono       | ono      | nw                      | n̆                        | звонок   | /zvɐˈnok/       | z**nw**k               | z**n̆**k           | Istočnoslavensko punoglasje *on; slogovno *n̥ → nw u kompaktnoj formi                                                                   |
| **oło**              | poljski             | `lw       | l̏      |                         |                           | czoło    | /t͡ʂɔwɔ/        | **t\|`sh`lw**          | **s̏l̏**         | Poljsko punoglasje s ł; retrofleksno *l̥ → `lw u kompaktnoj formi                                                                 |
| **q**/**kw**/**kv**  | bilo koji slavenski | kw        | k̆       | q                       | k̆                        | kvota    | /ˈkvota/        | **q**ota               | **k̆**ota          | Koristi se u posuđenicama iz latinskog gdje je prvobitno bilo slovo **q**           |
| **w**                | bilo koji slavenski | uw        | ŭ       |                         |                           | watt     | /wat/           | **uw**att              | **ŭ**att          | Koristi se u posuđenicama iz latinskog gdje je prvobitno bilo slovo **w**           |
| **x**                | bilo koji slavenski | k\|s      | k̲s̲     | ks                      | ks                        | kseroks  | /ˈksʲerəks/     | **ks**'ero**ks**       | **kś**ero**ks**   | Koristi se u posuđenicama iz grčkog gdje je prvobitno bilo slovo **ξ** (ksi)        |
| **i**/**і**/**и**    | bilo koji slavenski | 'y        | ı́       | i                       | недопустимо               | ива      | /"iva/          | **i**va                | **i**va            |                                                                                     |
| **ї**                | ukrajinski          | ji        | ı̧       |                         |                           | їжак     | /"iʒak/         | **j**izhak             | **ı̧**žak         |                                                                                     |
| **ё**                | ruski               | jo        | o̧       |                         |                           | ёжик     | /"jo""ɨk/       | **j**ozhyk             | **o̧**žık         |                                                                                     |

## 5. Prošireni aspekti uporabe

| Režim | Namjena | Tehnički preduvjeti | Prednosti | Ograničenja |
|-------|---------|--------------------|-----------|-------------|
| **ASCII** | e-pošta, skice, CLI-alati | QWERTY-tipkovnica; monospace font | trenutačan unos; izravno full-text pretraživanje (`grep`, `awk`) | dulji redci zbog službenih znakova |
| **Unicode** | znanstvene publikacije, leksikografija, prijelom | sans-serif fontovi (Noto Sans, Gentium Plus, Inter) s podrškom *Combining Diacritics*; posebna rasporedba tipki | kompaktan zapis bez digrafa; ispravno pozicioniranje dijakritika | potrebni kompatibilni fontovi; mogući artefakti u starijim PDF-čitačima |

### 5.1. Diakritičke razine  
* **Nadredni** (akut, gravis, krov, breve) označuju „nadgradne“ značajke — palatalizaciju, frikativizaciju, kvantitetu, glide.  
* **Podredni** (sedila, ogonek, podvlačenje) kodiraju „podgradne“ značajke — retrakciju, nazalizaciju, koartikulaciju.  
* Pri kombiniranju znakova prvo se pišu podredni, zatim nadredni dijakritici.

### 5.2. Dekodiranje neovisno o kontekstu  
Grafemski niz sadrži sve fonološke parametre; pozicijska pravila čitanja nisu potrebna. Analizator pretvara niz u IPA bez obzira na kontekst.

### 5.3. Di- i multigrafi  
*U ASCII-sloju* dopušteni su multigrafi (*d\|z*, *sh\|t*) radi bržeg unosa.  
*U Unicode-sloju* isti se nizovi zamjenjuju osnovnim slovom s dijakritikom, čime se smanjuje grafička duljina riječi.

### 5.4. Afrikate i koartikulacija  
*U ASCII-ju* mogu se koristiti simboli *C*, *Q*, *X* za povijesne grafeme **ѕ**, **ꙉ** i grčko **ξ**.  
*U Unicode-u* afrikate se rastavljaju na osnovne komponente s podvlačenjem: /d͡z/ → *z̧*, /t͡ʃ/ → *ş̌*.

### 5.5. Tipografske preporuke  
Preporučuju se sans-serif fontovi s potpunom podrškom za *Combining Diacritics*. U izdavačkim sustavima preporučuje se ručno podešavanje *mark positioning* (OpenType) kako bi se izbjegla vertikalna „poskakivanja“ dijakritika.


## 6. Geneza i sistemsko obrazloženje grafičkih rješenja Međuslavice
Izbor dijakritičkih znakova za Unicode sloj i znakovnih sekvenci za ASCII režim u projektu Međuslavica nije slučajan. Predstavlja sintezu sveslavenskih latiničnih tradicija, međunarodnih standarda transliteracije (ISO 9, ALA-LC, BGN/PCGN) i zahtjeva strojne logike. U osnovi leži načelo minimalnog kognitivnog otpora: korištenje znakova koje govornici već povezuju s određenim fonetskim značajkama.

### 6.1. Obrazloženje izbora Unicode dijakritike
Dijakritika u Međuslavici raspoređena je prema hijerarhiji artikulacijskih značajki, preuzimajući ustaljene obrasce iz prirodnih jezika:

- Kvačica (háček, ˇ): odabrana na temelju češke ortografije i hrvatskih reformi. To je de facto standard za označavanje postalveolarnih (šumnih) suglasnika u slavenskoj latinici; osigurava vizualni kontinuitet s češkim, slovačkim, slovenskim i hrvatskim jezikom.
- Akut (acute, ´): tradicionalno se koristi u poljskom (`ś, ć, ź, ń`) i srpskom (`ć`) za označavanje palatalizacije. U Međuslavici je akut univerzaliziran kao oznaka za podizanje i prednji izgovor za suglasnike i samoglasnike.
- Cedilla (cedilla, ¸): izbor cedille za afrikate (`ş`) oslanja se na rumunjsku (`ș, ț`) i tursku (`ç, ş`) tradiciju; omogućuje izbjegavanje digrafa u Unicode sloju, zadržavajući načelo „jedan grafem - jedan fonem“.
- Breve (breve, ˘): preuzet iz bjeloruske latinice (`ŭ`) i rumunjskog; intuitivno ukazuje na neslogovnost ili kratkoću (kliznici `/j/, /w/).
- Gravis (grave, `): u slavistici i bugarskoj transliteraciji koristi se za retrakciju samoglasnika ili specifičan naglasak. U sustavu je rezerviran za retrofleksiju i stražnji red kao vizualni kontrapunkt akutu.

### 6.2. Obrazloženje izbora ASCII kombinacija
ASCII sloj dizajniran je za rad u uvjetima ograničenog kodiranja, oslanjajući se na QWERTY pristupe poznate korisnicima:

- H‑digrafi (`zh, sh, ch`): preuzeti iz engleske ortografije i sustava transliteracije ćirilice (BGN/PCGN); prepoznatljivi korisnicima latinice.
- Apostrof (`'`): klasična oznaka palatalizacije; položaj ispred ili iza slova daje fleksibilnost bez uvođenja novih slova.
- Okomita crta (`|`): cijev se koristi za jasno odvajanje komponenti afrikata (npr. `d|z`, `t|s`); sprječava pogrešno čitanje kao uzastopnih glasova.
- Tilda (`~`): tradicionalni simbol nazalizacije (portugalski, IPA), lako dostupan na tipkovnici.
- Slovo `w`: koristi se kao ASCII-ekvivalent kombiniranog brevea (U+0306). Ideja je preuzeta iz bjeloruske latinice (Łacinka), gdje `ŭ` označava poluglasničko /w/; pri ASCII-transliteraciji bjeloruskog `ŭ` se zamjenjuje s `w`. Ova konvencija (`w` ↔ breve) je zatim proširena na sve kontekste označavanja glajdova i poluslogovnosti: tečnu metatezu (olo→lw, oro→rw, omo→mw, ono→nw), labijalizaciju (ė→ew, ȯ→uw), kao i posuđenice (w→vw).

### 6.3. Odbačene alternative i sistemski rizici
Alternative su razmotrene i odbačene iz tehničkih i ergonomskih razloga:

- Točka iznad/ispod: loša vidljivost u malim veličinama pisma i na zaslonima niske razlučivosti; točka ispod slova stapa se s podcrtavanjem ili donjim rubom retka, što je kritično za OCR.
- Cirkumfleks (`^`): povezuje se s francuskim i esperantom; za slavenske potrebe izgleda strano i preopterećuje gornji produžetak slova.
- Korištenje samo digrafa u Unicodeu (poljski model): krši načelo „jedan fonem - jedna kodna točka“ i iskrivljuje metrike udaljenosti (npr. Levenshtein).
- Udvostručenje suglasnika za mekoću (`ss, zz`): stvara dvosmislenosti s geminatama u bugarskom i ruskom na spoju morfema.
- Korištenje `j` za palatalizaciju (srpskohrvatski model `nj, lj`): dovodi do zabuna ispred samoglasnika; u Međuslavici je `j` rezervirano za jotaciju.

Trenutni sustav stoga predstavlja ravnotežu između povijesne prepoznatljivosti i tehničke učinkovitosti, smanjujući vjerojatnost grafičkih kolizija pri automatskoj obradi.
## 7. Zaključak  

Dvoslojna konstrukcija Medžuslavice spaja minimalne hardverske zahtjeve s akademskom preciznošću. Načelo izomorfije „grafema ↔ fonem“ jamči strogu dekodivost, a sveobuhvatno fonemsko pokriće čini abecedu učinkovitom u komparativnoj slavistici, računalnoj leksikografiji i automatskoj klasifikaciji jezičnih podataka.

## 8. Dopune
### 8.1. Prioritet slaganja dijakritičkih znakova, pravila njihovog redanja i normalizacija zapisa
**Cilj ove točke** - utvrditi jedinstven i nedvosmislen redoslijed slaganja dijakritičkih znakova na osnovna slova, opisati ponašanje pri kombinaciji više značajki na jednom grafemu, odrediti format normalizacije za pohranu i ispis, te navesti kako postupati s međuslovnim oznakama za koartikulaciju. U nastavku su navedene definicije, opće načelo, koračni algoritam generiranja, pravila za rješavanje sukoba, preporuke za normalizaciju i kontrolu kvalitete.

##### 8.1.1. Definicije
* **Osnovno slovo** - znak bez dijakritike (npr.: `s`, `z`, `a`, `ı`, `ȷ`).
* **Kombinirani dijakritički znak** - znak koji se priključuje osnovnom slovu i vizualno se smješta iznad ili ispod njega. U Unicode standardu to su znakovi tipa *Combining*, na primjer:

  * donji: **COMBINING CEDILLA** (U+0327), **COMBINING OGONEK** (U+0328), **COMBINING LOW LINE** (U+0332);
  * gornji: **COMBINING CARON** (U+030C), **COMBINING ACUTE ACCENT** (U+0301), **COMBINING GRAVE ACCENT** (U+0300), **COMBINING BREVE** (U+0306), **COMBINING TILDE** (U+0303).
* **Grafemski klaster** - slijed „osnovno slovo + sva njegova dijakritika“ kao jedinica zapisa. Unutar klastera se **nikada** ne umeću razmaci, spojnice ili drugi znakovi razdvajanja.
* **Međuslovna oznaka koartikulacije** - **COMBINING LOW LINE** (U+0332), koji se nanosi na svako od povezanih slova para ili lanca, čime ih vizualno „veže“ u jedinstveni artikulacijski kompleks.

#### 8.1.2. Opće načelo redanja
Redoslijed slaganja dijakritike odražava „logiku artikulacije“: prvo se fiksiraju **osnovne donje značajke** (dentalnost, nazalnost, koartikulacijska veza), zatim se preciziraju **gornje značajke mjesta i načina artikulacije** (postalveolarnost, palatalizacija, retrakcija, kratkoća/kliznik), i tek tada se po potrebi navodi **dužina**. Takav redoslijed:

1. čini čitanje i automatsko raščlanjivanje predvidljivima;
2. dobro se slaže s postojećim tipografskim pogonima (manje vizualnih sukoba);
3. osigurava stabilnu povratnost ASCII ↔ Unicode bez kontekstualnih heuristika.

#### 8.1.3. Redoslijed slaganja (formulacija pravila)
**Pravilo redanja:**
**Prvo sva donja dijakritika**, zatim **sva gornja dijakritika**, zatim **znak za dužinu**, ako postoji.

* **Donja dijakritika (unutar klastera nanosi se prva):**

  1. **COMBINING CEDILLA** (U+0327) - dentalnost i afrikacija (npr. `s` + U+0327 = „s“ s cedillom, dakle fonem /t͡s/);
  2. **COMBINING OGONEK** (U+0328) - ogonek, korišten u projektu za posebne slučajeve koartikulacije u kombinacijama tipa „šč“;
  3. **COMBINING CIRCUMFLEX ACCENT BELOW** (U+032D) - cirkumfleks donji, zamjenjuje istovremenu cedilju i ogonek (npr. `s` + U+032D = **s̭**, tj. fonem /t͡s/ s koartikulacijom);
  4. **COMBINING LOW LINE** (U+0332) - podcrtavanje za koartikulaciju. Ako veza zahvaća dva susjedna slova, **svako** od njih dobiva svoj U+0332.

* **Gornja dijakritika (nanosi se nakon donje, unutar istog klastera):**

  1. **COMBINING CARON** (U+030C) - postalveolarnost (šumni „s kupolom“);
  2. **COMBINING ACUTE ACCENT** (U+0301) - palatalizacija i frontacija;
  3. **COMBINING GRAVE ACCENT** (U+0300) - retrakcija, pomak unatrag;
  4. **COMBINING BREVE** (U+0306) - kratkoća, kliznik, slogovnost;
  5. **COMBINING TILDE** (U+0303) - nazalizacija samoglasnika.

* **Znak za dužinu (nanosi se kao posljednji, nakon sve dijakritike):**

  * **ASCII-dvotočka** `:` ili **MODIFIER LETTER TRIANGULAR COLON** (U+02D0). Pojedinosti o izboru simbola i poligrafskoj zamjeni navedene su u točki 13.5.

**Konačna formula:**
`OSNOVNO_SLOVO + [donja dijakritika] + [gornja diakritika] + [dužina]`

#### 8.1.9. Kontrola kvalitete i testiranje
* Za svako slovo koje nosi dijakritiku potrebno je provjeravati:

  1. ispravnost **redoslijeda** znakova (donji → gornji → dužina);
  2. odsutnost „zalutalih“ razmaka i razdjelnika **unutar** klastera;
  3. ispravnost prikaza u ciljnim pismima (preporučene obitelji bez serifa s podrškom za *Combining Diacritics*);
  4. otpornost na pretvorbe **NFD ↔ NFC** u sustavima prijeloma i izvoza u PDF.
* Preporučuje se održavanje automatskih jediničnih testova koji provjeravaju sukladnost sekvenci kodnih točaka sa specifikacijom navedenom u ovoj točki.
