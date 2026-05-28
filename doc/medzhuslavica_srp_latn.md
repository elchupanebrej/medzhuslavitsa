<!-- Language: Serbian (Latin) -->
# Medžuslavica — univerzalni slovenski alfabet

## 1. Prošireni ciljevi nove azbuke

**Medžuslavica** je veštački konstruisan, univerzalni grafički sistem namenjen potpunoj reprezentaciji fonema svih savremenih slovenskih jezika. Grafematika je razvijena *ex nihilo* i dosledno sprovodi načelo izomorfije **(jedna grafema ↔ jedan fonem)**.

1. **Dvoslojna arhitektura „ASCII ↔ Unicode“**  
   *U svakodnevnoj tekstualnoj komunikaciji* dovoljan je čisti ASCII, kompatibilan sa standardnom QWERTY-tastaturom.  
   *U naučno-izdavačkoj praksi* isti tekst se jednoznačno prevodi u prošireni Unicode sa nad- i podrednim dijakriticima i novim grafemama; konverzija je recipročno jednoznačna.   

2. **Potpuno fonemsko pokriće**  
   Sistem obuhvata artikulacione inventare približno dvadeset slovenskih idioma, uključujući dijalekatsku i istorijsku leksiku.

3. **Načelo izomorfije grafema ↔ fonem**  
   Svakom fonemu pripada ili osnovno slovo, ili slovo sa jednim jedinim dijakritičkim znakom; digrafi i trigrafi isključeni su iz Unicode-sloja.

4. **Jednoznačna transkripcija i formalizovana uporedivost**  
   Svaki niz ispisan Medžuslavicom deterministički se pretvara u jedinstvenu IPA-sekvencu, što omogućava direktnu primenu metričkih algoritama (Levenštajn–Damerau, n-grami) bez prethodne normalizacije korpusa.

5. **Minimizacija suvišne grafike**  
   Dijakritički znakovi uvode se samo kada nose informaciju; dekorativni znakovi se ne koriste.

6. **Optimizacija za računarsku obradu**  
   Stroga korelacija „fonem ↔ kod-point“ pojednostavljuje rad font-endžina i baza podataka, a mogućnost čuvanja teksta u čistom ASCII-ju garantuje kompatibilnost sa sistemima ograničene Unicode-podrške.


## 2. Ključni principi i pravila dijakritike

| Pravilo                                         | ASCII     | Unicode  | Dijakritika       | Objašnjenje u ASCII   | Reč      | MFA        | Medžuslavica    | Jezik      |
|-------------------------------------------------|-----------|----------|-------------------|-----------------------|----------|------------|-----------------|------------|
| Jotovani samoglasnici                           | ja        | a̧       | Sedilj            | j pred samoglasnikom  | jabuka   | /ˈjabuka/  | **a̧**buka      | srpski     |
| Frikativizovani suglasnici                      | zh        | ž       | Karon             | h posle suglasnika    | život    | /ʒivot/    | **ž**ı́vot      | srpski     |
| Frontovani samoglasnici                         | 'y        | ı́       | Akut              | ' pred samoglasnikom   | ikra     | /iˈkra/    | **ı́**kra       | srpski     |
| Palatalizovani suglasnici                       | s'        | ś       | Akut              | ' posle samoglasnika   | konj     | /koɲ/      | ko**ń**         | srpski     |
| Post-dentalni afrikati                          | t\|s      | ş       | Sedilj            | koartikulaciono \| između suglasnika | cena     | /t͡sena/   | **ş**ena       | srpski     |
| Pred‑dentalni afrikati                          | sh\|t     | š̨      | Ognejk            | koartikulaciono \| između suglasnika | щaвел    | /ˈʃ͡tavɛl/ | **š̨**av́el    | bugarski   |
| Retrofleksni suglasnici                         | `l        | l̀       | Gravis            | ` pred suglasnikom    | łódź     | /wut͡ɕ/    | **l̀**u**z̧̋**  | poljski    |
| Složeni/polusamoglasnici/glajdi                 | uw        | ǔ       | Breve             | w posle slova         | ŭtka     | /ˈu̯tka/   | **ǔ**tka       | beloruski  |
| Koartikulacija                                  | sh\|t\|sh | š̨ ̲š̲ | Podvučenost       | koartikulaciono \| između slova | щукa     | /ʃ͡t͡ʃukɐ/ | **š̨ ̲š̲**uka | ukrajinski |
| Nazalni samoglasnici                            | a~        | ã        | Tilda             | ~ posle slova         | mąż      | /mɔ̃ʂ/     | m**ã**`ž        | poljski    |
| Dugi samoglasnici                               | a:        | a:       | Nema              | : posle samoglasnika   | kráva    | /kraːva/   | kr**a:**va      | češki      |
| Retrirovani samoglasnici                        | `y        | ı̀       | Gravis            | ` pred samoglasnikom  | ъгъл     | /ɤɡɤl/     | **ı̀**g**ı̀**l  | bugarski   |
| Istovremena frikativizacija s retrofleksijom    | `sh       | s̏       | Dvostruki gravis  | ne pojednostavljuje se | шаша     | /ʂaʂa/     | **s̏**a**s̏**a  | beloruski  |
| Istovremena frikativizacija s palatalizacijom   | sh'       | s̋       | Dvostruki akut    | ne pojednostavljuje se | śruba    | /ˈɕruba/   | **s̋**ruba      | poljski    |
| Istovremeni glajd s retrofleksijom/retrakcijom  | `lw       | l̏       | Dvostruki gravis  | ne pojednostavljuje se | czoło    | /t͡ʂɔwɔ/   | s̏**l̏**        | poljski    |
| Istovremeni glajd s palatalizacijom/frontacijom | l'w       | l̋       | Dvostruki akut    | ne pojednostavljuje se | полёт    | /poˈlʲot/  | p**l̋**t        | ruski      |
| Istovremena pred- i post-dentalna afrikata      | t\|s\|t   | s̭       | Cirkumfleks donji | ne pojednostavljuje se | bratstvo | /bratstʋo/ | bra**s̭**vo     | srpski     |

## 3. Osnovni alfabet (bez dijakritike)

| Slovo | ASCII | IPA    | Jezik | Reč      | IPA reči   | U-Medžuslavica |
|-------|-------|--------|-------|----------|------------|----------------|
| a     | /a/   | srpski | auto  | /ˈauto/  | **a**uto   |
| ı     | /ı/   | srpski | miš   | /mɪʃ/    | m**ı**š    |
| e     | /e/   | srpski | era   | /ˈera/   | **e**ra    |
| o     | /o/   | srpski | osa   | /oˈsa/   | **o**sa    |
| j́    | /j/   | srpski | raj   | /râj/    | ra**j́**   |
| l     | /l/   | srpski | luk   | /luk/    | **l**uk    |
| m     | /m/   | srpski | majka | /ˈmajka/ | **m**aj́ka |
| n     | /n/   | srpski | nos   | /nos/    | **n**os    |
| r     | /r/   | srpski | ruka  | /ruˈka/  | **r**uka   |
| b     | /b/   | srpski | brat  | /brat/   | **b**rat   |
| p     | /p/   | srpski | polje | /ˈpoʎe/  | **p**oĺe  |
| d     | /d/   | srpski | dom   | /dom/    | **d**om    |
| t     | /t/   | srpski | tom   | /tom/    | **t**om    |
| g     | /g/   | srpski | glava | /ˈglava/ | **g**lava  |
| k     | /k/   | srpski | kraj  | /kraj/   | **k**raȷ́  |
| v     | /v/   | srpski | voda  | /voˈda/  | **v**oda   |
| f     | /f/   | srpski | forma | /ˈforma/ | **f**orma  |
| z     | /z/   | srpski | zora  | /zoˈra/  | **z**ora   |
| s     | /s/   | srpski | svet  | /svet/   | **s**vet   |

## 4. Složeni/retki spojevi grafema i dozvoljena pojednostavljenja

| Primer               | Jezik               | ASCII     | Unicode  | Pojednostavljenje ASCII | Pojednostavljenje Unicode | Reč      | MFA             | ASCII-Medžuslavica     | U-Medžuslavica    | Opis primene                                                                        |
|----------------------|---------------------|-----------|----------|-------------------------|---------------------------|----------|-----------------|------------------------|-------------------|-------------------------------------------------------------------------------------|
| **rz**               | poljski             | `zh       | `ž      |                         |                           | rzeka    | /ʐɛka/          | **`zh**eka             | **`ž**eka        | Spoj **r** i **z** («rz»): karon nad *z*, podvučenost povezuje slova u jednu fonemu |
| **ř**                | češki/slovački      | `rzh      | r̀ž      |                         |                           | řeka     | /ˈr̝ɛka/        | **`rzh**eka            | **r̀ž**eka        | Češko/slovačko slovo **ř**: karon nad *z*, gravis nad *r*, označava /r̝/            |
| **ł**                | poljski             | `l        | `l       |                         |                           | łódź     | /wut͡ɕ/         | **`l**u**dzh'**        | **l̀**u**ž̧'**   |                                                                                     |
| **ў**                | beloruski           | uw        | ŭ       |                         |                           | ŭrok     | /u̯rok/         | **uw**rok              | **ŭ**rok         |                                                                                     |
| **ж**/**ž**         | bilo koji slovenski | zh        | ž       |                         |                           | žuti     | /ˈʒuti/         | **zh**uti              | **ž**ut́ı        |                                                                                     |
| **ш**/**š**         | bilo koji slovenski | sh        | š       |                         |                           | šapka    | /ˈʃapka/        | **sh**apka             | **š**apka        |                                                                                     |
| **щ**                | ukrajinski          | sh\|t\|sh | š̨ ̲š̲ | shtsh                   | š̨ š                    | щука     | /ʃ͡t͡ʃukɐ/      | **shtsh**uka           | **š̨ š**uka     |                                                                                     |
| **щ**                | bugarski            | sh\|t     | š̨      | sht                     | š̨                       | щавел    | /ˈʃ͡tavɛl/      | **sht**av'el           | **š̨**av́el      |                                                                                     |
| **ъ**                | bugarski            | `y        | ı̀       |                         |                           | ъгъл     | /ɤɡɤl/          | **\`y**g&nbsp;**\`y**l | **ı̀**g**ı̀**l    |                                                                                     |
| **ѕ**/**dz**/**дз**  | bilo koji slovenski | d\|z      | z̧       | x                       | nije dozvoljeno           | dzvon    | /d͡zvon/        | **x**von               | **z̧**von         | Koristi se u rečima gde je prvobitno bilo slovo **ѕ** (zelo)                        |
| **ѓ**                | makedonski          | d\|z'     | ź̧      | x'                      | nije dozvoljeno           | ѓавол    | /ˈɟavol/        | **x'**avol             | **ź̧**avol       |                                                                                     |
| **џ**/**dž**/**дж** | makedonski/srpski   | d\|zh     | ž̧      | xh                      | nije dozvoljeno           | џем      | /d͡ʒɛm/         | **xh**em               | **ž̧**em         | Koristi se u rečima gde je prvobitno bilo slovo **џ** (dže)                         |
| **ђ**/**đ**          | srpski/hrvatski     | d\|zh'    | z̧̋      | xh'                     | nije dozvoljeno           | đavol    | /ˈd͡ʒavol/      | **xh'**avol            | **z̧̋**avol       |                                                                                     |
| **c**/**ц**/**ts**   | bilo koji slovenski | t\|s      | ş       | c                       | nije dozvoljeno           | cena     | /t͡sena/        | **c**ena               | **ş**ena         |                                                                                     |
| **ќ**                | makedonski          | t\|s'     | ş́      | c'                      | nije dozvoljeno           | ќirilica | /ˈt͡sirilit͡sa/ | **c'**irilica          | **ş́**ıŕıĺışa |                                                                                     |
| **č** / **ч**       | bilo koji slovenski | t\|sh     | ş̌      | ch                      | nije dozvoljeno           | čaša     | /ˈt͡ʃaʃa/       | **ch**asha             | **ş̌**aša        |                                                                                     |
| **ћ**/**ć**          | srpski/hrvatski     | t\|sh'    | ş̋      | ch'                     | nije dozvoljeno           | ćirilica | /ˈt͡ʃirilit͡sa/ | **chi**rilica          | **ş̋ı**ŕıĺışa | Koristi se u srpskom i hrvatskom gde je prvobitno bilo slovo **ꙉ** (će)             |
| **оро**/**oro**      | bilo koji slovenski | oro       | oro      | rw                      | r̆                        | ворона   | /vɐˈronə/       | v**rw**na              | v**r̆**na         | Istočnoslovensko punoglasje *or; slogovno *r̥ → rw u kompaktnoj formi               |
| **оло**/**olo**      | bilo koji slovenski | olo       | olo      | lw                      | l̆                        | молоко   | /mɐlɐˈko/       | m**lw**ko              | m**l̆**ko         | Istočnoslovensko punoglasje *ol; slogovno *l̥ → lw u kompaktnoj formi               |
| **омо**/**omo**      | bilo koji slovenski | omo       | omo      | mw                      | m̆                        | гомон    | /ˈɡomən/        | g**mw**n               | g**m̆**n          | Istočnoslovensko punoglasje *om; slogovno *m̥ → mw u kompaktnoj formi               |
| **оно**/**ono**      | bilo koji slovenski | ono       | ono      | nw                      | n̆                        | звонок   | /zvɐˈnok/       | z**nw**k               | z**n̆**k          | Istočnoslovensko punoglasje *on; slogovno *n̥ → nw u kompaktnoj formi               |
| **oło**              | poljski             | `lw       | l̏       |                         |                           | czoło    | /t͡ʂɔwɔ/        | **t\|`sh`lw**          | **s̏l̏**          | Poljsko punoglasje sa ł; retrofleksno *l̥ → `lw u kompaktnoj formi                  |
| **q**/**kw**/**kv**  | bilo koji slovenski | kw        | k̆       | q                       | k̆                        | kvota    | /ˈkvota/        | **q**ota               | **k̆**ota         | Koristi se u pozajmljenicama iz latinskog gde je prvobitno bilo slovo **q**         |
| **w**                | bilo koji slovenski | uw        | ŭ        |                         |                           | watt     | /wat/           | **uw**att              | **ŭ**att          | Koristi se u pozajmljenicama iz latinskog gde je prvobitno bilo slovo **w**         |
| **x**                | bilo koji slovenski | k\|s      | k̲s̲     | ks                      | ks                        | kseroks  | /ˈksʲerəks/     | **ks**'ero**ks**       | **kś**ero**ks**  | Koristi se u pozajmljenicama iz grčkog gde je prvobitno bilo slovo **ξ** (ksi)      |
| **i**/**і**/**и**    | bilo koji slovenski | 'y        | ı́       | i                       | недопустимо               | ива      | /"iva/          | **i**va                | **i**va           |                                                                                     |
| **ї**                | ukrajinski          | ji        | ı̧       |                         |                           | їжак     | /"iʒak/         | **j**izhak             | **ı̧**žak        |                                                                                     |
| **ё**                | ruski               | jo        | o̧       |                         |                           | ёжик     | /"jo""ɨk/       | **j**ozhyk             | **o̧**žık        |                                                                                     |

## 5. Prošireni aspekti upotrebe

| Režim | Namena | Tehnički preduslovi | Prednosti | Ograničenja |
|-------|--------|--------------------|-----------|------------|
| **ASCII** | elektronska prepiska, nacrti, CLI-alati | QWERTY-tastatura; monospace font | trenutni unos; direktno punotekstualno pretraživanje (`grep`, `awk`) | duži redovi zbog službenih znakova |
| **Unicode** | naučne publikacije, leksikografija, prelom | sans-serif fontovi (Noto Sans, Gentium Plus, Inter) sa podrškom *Combining Diacritics*; posebna raspodela tastera | kompaktan zapis bez digrafa; precizno pozicioniranje dijakritika | potrebni kompatibilni fontovi; mogući artefakti u starijim PDF čitačima |

### 5.1. Dijakritički nivoi  
* **Nadredni** (akut, gravis, karon, breve) označavaju „nadgradne“ osobine — palatalizaciju, frikativizaciju, dužinu, glide.  
* **Podredni** (sedila, ogonek, podvlaka) kodiraju „podgradne“ osobine — retrakciju, nazalizaciju, koartikulaciju.  
* Pri kombinovanju znakova prvo se zapisuju podredni, zatim nadredni dijakritici.

### 5.2. Dekodiranje nezavisno od konteksta  
Grafemski niz eksplicitno sadrži sve fonološke parametre; poziciona pravila čitanja nisu potrebna. Analizator prevodi tekst u IPA bez obzira na kontekst.

### 5.3. Di- i multigrafi  
*U ASCII-sloju* dozvoljeni su multigrafi (*d\|z*, *sh\|t*) radi bržeg unosa.  
*U Unicode-sloju* iste sekvence zamenjuje osnovno slovo sa dijakritikom, čime se skraćuje grafička dužina reči.

### 5.4. Afrikate i koartikulacija  
*U ASCII-ju* mogu se koristiti znakovi *C*, *Q*, *X* za istorijske grafeme **ѕ**, **ꙉ** i grčko **ξ**.  
*U Unicode-u* afrikate se rastavljaju na osnovne komponente sa podvlakom: /d͡z/ → *z̧*, /t͡ʃ/ → *ş̌*.

### 5.5. Tipografske preporuke  
Preporučuju se sans-serif fontovi sa punom podrškom za *Combining Diacritics*. U izdavačkim sistemima poželjno je ručno podesiti *mark positioning* (OpenType) kako bi se izbegla vertikalna „poskakivanja“ dijakritika.


## 6. Geneza i sistemsko obrazloženje grafičkih rešenja Međuslavice
Izbor dijakritičkih znakova za Unicode sloj i znakovnih sekvenci za ASCII režim u projektu Međuslavica nije slučajan. Predstavlja sintezu sveslovenskih latiničnih tradicija, međunarodnih standarda transliteracije (ISO 9, ALA-LC, BGN/PCGN) i zahteva mašinske logike. U osnovi leži princip minimalnog kognitivnog otpora: korišćenje znakova koje govornici već povezuju sa određenim fonetskim karakteristikama.

### 6.1. Obrazloženje izbora Unicode dijakritike
Dijakritika u Međuslavici raspoređena je prema hijerarhiji artikulacionih karakteristika, preuzimajući ustaljene obrasce iz prirodnih jezika:

- Kvačica (háček, ˇ): odabrana na osnovu češke ortografije i hrvatskih reformi. To je de facto standard za označavanje postalveolarnih (šumnih) suglasnika u slovenskoj latinici; obezbeđuje vizuelni kontinuitet sa češkim, slovačkim, slovenačkim i hrvatskim jezikom.
- Akut (acute, ´): tradicionalno se koristi u poljskom (`ś, ć, ź, ń`) i srpskom (`ć`) za označavanje palatalizacije. U Međuslavici je akut univerzalizovan kao oznaka za podizanje i prednji izgovor za suglasnike i samoglasnike.
- Cedilla (cedilla, ¸): izbor cedille za afrikate (`ş`) oslanja se na rumunsku (`ș, ț`) i tursku (`ç, ş`) tradiciju; omogućava izbegavanje digrafa u Unicode sloju, zadržavajući princip „jedan grafem - jedan fonem“.
- Breve (breve, ˘): preuzet iz beloruske latinice (`ŭ`) i rumunskog; intuitivno ukazuje na neslogovnost ili kratkoću (kliznici `/j/, /w/).
- Gravis (grave, `): u slavistici i bugarskoj transliteraciji koristi se za retrakciju samoglasnika ili specifičan naglasak. U sistemu je rezervisan za retrofleksiju i zadnji red kao vizuelni kontrapunkt akutu.

### 6.2. Obrazloženje izbora ASCII kombinacija
ASCII sloj dizajniran je za rad u uslovima ograničenog kodiranja, oslanjajući se na QWERTY pristupe poznate korisnicima:

- H‑digrafi (`zh, sh, ch`): preuzeti iz engleske ortografije i sistema transliteracije ćirilice (BGN/PCGN); prepoznatljivi korisnicima latinice.
- Apostrof (`'`): klasična oznaka palatalizacije; položaj ispred ili iza slova daje fleksibilnost bez uvođenja novih slova.
- Vertikalna crta (`|`): pajp se koristi za jasno odvajanje komponenti afrikata (npr. `d|z`, `t|s`); sprečava pogrešno čitanje kao uzastopnih glasova.
- Tilda (`~`): tradicionalni simbol nazalizacije (portugalski, IPA), lako dostupan na tastaturi.
- Slovo `w`: koristi se kao ASCII-ekvivalent kombinovanog brevea (U+0306). Ideja je preuzeta iz beloruske latinice (Łacinka), gde `ŭ` označava poluglasničko /w/; pri ASCII-transliteraciji beloruskog `ŭ` se zamenjuje sa `w`. Ova konvencija (`w` ↔ breve) je zatim proširena na sve kontekste označavanja glajdova i poluslogovnosti: tečnu metatezu (olo→lw, oro→rw, omo→mw, ono→nw), labijalizaciju (ė→ew, ȯ→uw), kao i pozajmljenice (w→vw).

### 6.3. Odbačene alternative i sistemski rizici
Alternative su razmotrene i odbačene iz tehničkih i ergonomskih razloga:

- Tačka iznad/ispod: loša vidljivost u malim veličinama pisma i na ekranima niske rezolucije; tačka ispod slova stapa se sa podvlačenjem ili donjom ivicom reda, što je kritično za OCR.
- Cirkumfleks (`^`): povezuje se sa francuskim i esperantom; za slovenske potrebe izgleda strano i preopterećuje gornji produžetak slova.
- Korišćenje samo digrafa u Unikodu (poljski model): krši princip „jedan fonem - jedna kodna tačka“ i iskrivljuje metrike udaljenosti (npr. Levenštajn).
- Udvostručenje suglasnika za mekoću (`ss, zz`): stvara dvosmislenosti sa geminatama u bugarskom i ruskom na spoju morfema.
- Korišćenje `j` za palatalizaciju (srpskohrvatski model `nj, lj`): dovodi do zabuna ispred samoglasnika; u Međuslavici je `j` rezervisano za jotaciju.

Trenutni sistem stoga predstavlja ravnotežu između istorijske prepoznatljivosti i tehničke efikasnosti, smanjujući verovatnoću grafičkih kolizija pri automatskoj obradi.
## 7. Zaključak  

Dvoslojna konstrukcija Medžuslavice objedinjuje minimalne hardverske zahteve sa akademskom preciznošću. Načelo izomorfije „grafema ↔ fonem“ obezbeđuje strogo dekodiranje, a sveobuhvatno fonemsko pokriće čini ovu azbuku efikasnim alatom za poređenje slovenskih jezika, računarsku leksikografiju i automatsku klasifikaciju jezičkih podataka.

## 8. Dopune
### 8.1. Prioritet slaganja dijakritičkih znakova, pravila njihovog ređanja i normalizacija zapisa
**Cilj ove tačke** - utvrditi jedinstven i nedvosmislen redosled slaganja dijakritičkih znakova na osnovna slova, opisati ponašanje pri kombinaciji više karakteristika na jednom grafemu, odrediti format normalizacije za čuvanje i ispis, te navesti kako postupati sa međuslovnim oznakama za koartikulaciju. U nastavku su navedene definicije, opšte načelo, koračni algoritam generisanja, pravila za rešavanje sukoba, preporuke za normalizaciju i kontrolu kvaliteta.

##### 8.1.1. Definicije
* **Osnovno slovo** - znak bez dijakritike (npr.: `s`, `z`, `a`, `ı`, `ȷ`).
* **Kombinovani dijakritički znak** - znak koji se priključuje osnovnom slovu i vizuelno se smešta iznad ili ispod njega. U Unicode standardu to su znakovi tipa *Combining*, na primer:

  * donji: **COMBINING CEDILLA** (U+0327), **COMBINING OGONEK** (U+0328), **COMBINING LOW LINE** (U+0332);
  * gornji: **COMBINING CARON** (U+030C), **COMBINING ACUTE ACCENT** (U+0301), **COMBINING GRAVE ACCENT** (U+0300), **COMBINING BREVE** (U+0306), **COMBINING TILDE** (U+0303).
* **Grafemski klaster** - sled „osnovno slovo + sva njegova dijakritika“ kao jedinica zapisa. Unutar klastera se **nikada** ne umeću razmaci, spojnice ili drugi znakovi razdvajanja.
* **Međuslovna oznaka koartikulacije** - **COMBINING LOW LINE** (U+0332), koji se nanosi na svako od povezanih slova para ili lanca, čime ih vizuelno „veže“ u jedinstveni artikulacioni kompleks.

#### 8.1.2. Opšte načelo ređanja
Redosled slaganja dijakritike odražava „logiku artikulacije“: prvo se fiksiraju **osnovne donje karakteristike** (dentalnost, nazalnost, koartikulaciona veza), zatim se preciziraju **gornje karakteristike mesta i načina artikulacije** (postalveolarnost, palatalizacija, retrakcija, kratkoća/kliznik), i tek tada se po potrebi navodi **dužina**. Takav redosled:

1. čini čitanje i automatsko raščlanjivanje predvidljivim;
2. dobro se slaže sa postojećim tipografskim pogonima (manje vizuelnih sukoba);
3. osigurava stabilnu povratnost ASCII ↔ Unicode bez kontekstualnih heuristika.

#### 8.1.3. Redosled slaganja (formulacija pravila)
**Pravilo ređanja:**
**Prvo sva donja dijakritika**, zatim **sva gornja dijakritika**, zatim **znak za dužinu**, ako postoji.

* **Donja dijakritika (unutar klastera nanosi se prva):**

  1. **COMBINING CEDILLA** (U+0327) - dentalnost i afrikacija (npr. `s` + U+0327 = „s“ sa cedillom, dakle fonem /t͡s/);
  2. **COMBINING OGONEK** (U+0328) - ogonek, korišćen u projektu za posebne slučajeve koartikulacije u kombinacijama tipa „šč“;
  3. **COMBINING CIRCUMFLEX ACCENT BELOW** (U+032D) - cirkumfleks donji, zamenjuje istovremenu cedilju i ogonek (npr. `s` + U+032D = **s̭**, tj. fonem /t͡s/ s koartikulacijom);
  4. **COMBINING LOW LINE** (U+0332) - podvlačenje za koartikulaciju. Ako veza zahvata dva susedna slova, **svako** od njih dobija svoj U+0332.

* **Gornja dijakritika (nanosi se nakon donje, unutar istog klastera):**

  1. **COMBINING CARON** (U+030C) - postalveolarnost (šumni „sa kupolom“);
  2. **COMBINING ACUTE ACCENT** (U+0301) - palatalizacija i frontacija;
  3. **COMBINING GRAVE ACCENT** (U+0300) - retrakcija, pomak unazad;
  4. **COMBINING BREVE** (U+0306) - kratkoća, kliznik, slogovnost;
  5. **COMBINING TILDE** (U+0303) - nazalizacija samoglasnika.

* **Znak za dužinu (nanosi se kao poslednji, nakon sve dijakritike):**

  * **ASCII-dvotačka** `:` ili **MODIFIER LETTER TRIANGULAR COLON** (U+02D0). Detalji o izboru simbola i poligrafskoj zameni navedeni su u tački 13.5.

**Konačna formula:**
`OSNOVNO_SLOVO + [donja dijakritika] + [gornja diakritika] + [dužina]`

#### 8.1.9. Kontrola kvalitete i testiranje
* Za svako slovo koje nosi dijakritiku potrebno je proveravati:

  1. ispravnost **redosleda** znakova (donji → gornji → dužina);
  2. odsustvo „zalutalih“ razmaka i razdelnika **unutar** klastera;
  3. ispravnost prikaza u ciljnim pismima (preporučene porodice bez serifa sa podrškom za *Combining Diacritics*);
  4. otpornost na pretvorbe **NFD ↔ NFC** u sistemima preloma i izvoza u PDF.
* Preporučuje se održavanje automatskih jediničnih testova koji proveravaju usklađenost sekvenci kodnih tačaka sa specifikacijom navedenom u ovoj tački.
