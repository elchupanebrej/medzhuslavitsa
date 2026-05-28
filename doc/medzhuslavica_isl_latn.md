<!-- Language: Interslavic (Latin) -->
# Medžuslavica — univerzalny slovjanskij alfabet

## 1. Rozširene cilje novogo alfaveta

Medžuslavica jest **iskusno skonstruovany i unifikovany grafičny sistem**, naměrjeny na reprezentaciju vseh fonemov sovremennych slovjanskich jezykov. Projekt ne prodolžuje ni kirilicu, ni latinicu; grafematika byla sozdana *od nule* po principu izomorfiji **(jedna grafema ↔ jeden fonem)**.

1. **Dvuslojna arhitektura “ASCII ↔ Unicode”**  
   *V rabotnom dokumentooborotu* upotrebjaje se tolko bazovy repertuar ASCII, kompatibilny so standardnoj QWERTY-klaviaturoj.  
   *V naučno-izdavatelskom prostoru* toj že tekst jednoznačno se prevede v širi Unicode s nadstočnymi i podstočnymi diakritikami i novymi grafemami; dvostoronna konversija izključuje neopredělennosti.

2. **Absolutny fonemny ohvat**  
   Alfavet opisyva artikulacionnu bazu okolo 20 slovjanskich idiomov, vkjučajųči dialektne i istorične segmenty (nazalizovane glasne, retrofleksne i palatalizovane soglasne, bolgarsky vokal /ɤ/ i drugy).

3. **Princip izomorfiji grafema ↔ fonem**  
   Každemu fonemu odgovara ili bazova litera, ili litera s jedinym diakritikom; digrafy i trigrafy sut isključene iz Unicode-sloja, što uprošča formalne procedury avtomatičnogo analiza.

4. **Jednoznačna transkripcija i formalizujema sravnimost**  
   Vsaka stroka, napisana Medžuslaviceju, strogo se konvertuje v unikalnu posledovatelnost IPA. To pozvolja neposredne primenjati metrične algoritmy (Levenštejn-Damerau, n-gram) dlja međujezykovogo sravnenja bez predvaritelne normalizaciji korpusov.

5. **Minimalizacija izbytočnoj grafiki**  
   Diakritiky se vvodėt tolko kogda jest informacijska nužnost; dekorativne ili dublirujųče znaky ne upotrebjavajut se, što umenšuje vizualny šum pri pečati.

6. **Optimizacija dlja kompjuternoj obrabotky**  
   Stroga korelacija «fonem ↔ kod-point» oblegčaje razrabotku šriftovych enžinov, parserov i baz dannyh, a vozmožnost hraniti tekst v čistem ASCII garantuje kompatibilnost s ograničenymi sistemami.


## 2. Ključne principy i pravila diakritiky

| Pravilo | ASCII | Unicode | Diakritika | Objasnenje v ASCII | Slovo | MFA | Medžuslavica | Jezyk |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Jotovane samoglasniki | ja | a̧ | Sedilj | j pred samoglasnikom | jabloko | /ˈjabɫkɔ/ | **a̧**blko | mežuslovjanski |
| Frikativizovane soglasniki | zh | ž | Karon | h po soglasniku | život | /ʒiˈvot/ | **ž**ı́vot | mežuslovjanski |
| Frontovane samoglasniki | 'y | ı́ | Akut | ' pred samoglasnikom | ikra | /iˈkra/ | **ı́**kra | mežuslovjanski |
| Palatalizovane soglasniki | s' | ś | Akut | ' po samoglasniku | konj | /kɔɲ/ | ko**ń** | mežuslovjanski |
| Post-dentalne afrikati | t\|s | ş | Sedilj | koartikulaciono \| medžu soglasnikami | cena | /t͡sɛˈna/ | **ş**ena | mežuslovjanski |
| Pred‑dentalne afrikati | sh\|t | š̨ | Ognjek | koartikulaciono \| medžu soglasnikami | щавел | /ˈʃ͡tavɛl/ | **š̨**avel | bolgarski |
| Retroflexne soglasniki | l̀ | `l | Gravis | ` pred soglasnikom | łódź | /wut͡ɕ/ | **l̀**u**z̧̋** | polski |
| Složni/polusamoglasniki/glajdi | uw | ǔ | Breve | w po črki | ўтка | /ˈu̯tka/ | **ǔ**tka | beloruski |
| Koartikulacija | sh\|t\|sh | š̨ ̲š̲ | Podčrtavanje | koartikulaciono \| medžu literami | щука | /ʃ͡t͡ʃukɐ/ | **š̨ ̲š̲**uka | ukrajinski |
| Nazalne samoglasniki | a~ | ã | Tilda | ~ po črke | mąż | /mɔ̃ʂ/ | m**ã**`ž | polski |
| Dolge samoglasniki | a: | a: | Nema | : po samoglasniku | kráva | /kraːva/ | kr**a:**va | češki |
| Retrirovane samoglasniki | `y | ı̀ | Gravis | ` pred samoglasnikom | ъгъл | /ɤɡɤl/ | **ı̀**g**ı̀**l | bolgarski |
| Odjednobna frikativizacija s retrofleksijoju | `sh | s̏ | Dvojni gravis | ne poenostavlja se | шаша | /ʂaʂa/ | **s̏**a**s̏**a | beloruski |
| Odjednobna frikativizacija s palatalizacijoju | sh' | s̋ | Dvojni akut | ne poenostavlja se | śruba | /ˈɕruba/ | **s̋**ruba | polski |
| Odjednobni glajd s retrofleksijoju/retrakcijoju | `lw | l̏ | Dvojni gravis | ne poenostavlja se | czoło | /t͡ʂɔwɔ/ | s̏**l̏** | polski |
| Odjednobni glajd s palatalizacijoju/frontacijoju | l'w | l̋ | Dvojni akut | ne poenostavlja se | полёт | /poˈlʲot/ | p**l̋**t | ruski |
| Odjednobna pred- i post-dentalna afrikata | t\|s\|t | s̭ | Cirkumfleks dolny | ne poenostavlja se | dětstvo | /ˈdʲetstvɔ/ | d́e**s̭**vo | međuslovjanski |

## 3. Osnovna abeceda (brez diakritike)

| Črka | ASCII | IPA            | Jezyk | Slovo    | IPA besede | U-Medžuslavica |
|------|-------|----------------|-------|----------|------------|----------------|
| a    | /a/   | mežuslovjanski | avto  | /ˈaftɔ/  | **a**vto   |
| ı    | /ɨ/   | mežuslovjanski | syn   | /sɨn/    | s**ı**n    |
| e    | /e/   | mežuslovjanski | era   | /ˈera/   | **e**ra    |
| o    | /o/   | mežuslovjanski | osa   | /oˈsa/   | **o**sa    |
| ȷ́   | /j/   | mežuslovjanski | raj   | /raj/    | ra**ȷ́**   |
| l    | /l/   | mežuslovjanski | luk   | /luk/    | **l**uk    |
| m    | /m/   | mežuslovjanski | matka | /ˈmatka/ | **m**atka  |
| n    | /n/   | mežuslovjanski | nos   | /nɔs/    | **n**os    |
| r    | /r/   | mežuslovjanski | ruka  | /ruˈka/  | **r**uka   |
| b    | /b/   | mežuslovjanski | brat  | /brat/   | **b**rat   |
| p    | /p/   | mežuslovjanski | pole  | /ˈpɔlɛ/  | **p**ole   |
| d    | /d/   | mežuslovjanski | dom   | /dɔm/    | **d**om    |
| t    | /t/   | mežuslovjanski | tom   | /tɔm/    | **t**om    |
| g    | /ɡ/   | mežuslovjanski | glava | /ˈɡlava/ | **g**lava  |
| k    | /k/   | mežuslovjanski | kraj  | /kraj/   | **k**raȷ́  |
| v    | /v/   | mežuslovjanski | voda  | /voˈda/  | **v**oda   |
| f    | /f/   | mežuslovjanski | forma | /ˈfɔrma/ | **f**orma  |
| z    | /z/   | mežuslovjanski | zora  | /zoˈra/  | **z**ora   |
| s    | /s/   | mežuslovjanski | svet  | /svɛt/   | **s**vet   |

## 4. Složni/redki spoj grafemov i dovoljena poenostavitve

| Primer               | Jezyk                 | ASCII     | Unicode  | Poenostavitev ASCII | Poenostavitev Unicode | Slovo    | MFA             | ASCII-Medžuslavica     | U-Medžuslavica     | Opis primjene                                                                     |
|----------------------|-----------------------|-----------|----------|---------------------|-----------------------|----------|-----------------|------------------------|--------------------|-----------------------------------------------------------------------------------|
| **rz**               | polski                | `zh       | `ž      |                     |                       | rzeka    | /ʐɛka/          | **`zh**eka             | **`ž**eka         | Spoj **r** i **z** («rz»): karon nad *z*, podčrtavanje povezuje črke v eno fonemo |
| **ř**                | češki/slovenski       | `rzh      | r̀ž      |                     |                       | řeka     | /ˈr̝ɛka/        | **`rzh**eka            | **r̀ž**eka         | Češsko/slovensko pismeno **ř**: karon nad *z*, gravis nad *r*, označuje /r̝/      |
| **ł**                | polski                | `l        | `l       |                     |                       | łódź     | /wut͡ɕ/         | **`l**u**dzh'**        | **l̀**u**ž̧'**    |                                                                                   |
| **ў**                | beloruski             | uw        | ŭ       |                     |                       | ўрок     | /u̯rok/         | **uw**rok              | **ŭ**rok          |                                                                                   |
| **ž**/**ж**          | katerikoli slovanski  | zh        | ž       |                     |                       | žolt     | /ˈʒɔɫt/         | **zh**olt              | **ž**olt          |                                                                                   |
| **š**/**ш**          | katerikoli slovanski  | sh        | š       |                     |                       | šapka    | /ˈʃapka/        | **sh**apka             | **š**apka         |                                                                                   |
| **щ**                | ukrajinski            | sh\|t\|sh | š̨ ̲š̲ | shtsh               | š̨ š                | щука     | /ʃ͡t͡ʃukɐ/      | **shtsh**uka           | **š̨ š**uka      |                                                                                   |
| **щ**                | bolgarski             | sh\|t     | š̨      | sht                 | š̨                   | щавел    | /ˈʃ͡tavɛl/      | **sht**av'el           | **š̨**av́el       |                                                                                   |
| **ъ**                | bolgarski             | `y        | ı̀       |                     |                       | ъгъл     | /ɤɡɤl/          | **\`y**g&nbsp;**\`y**l | **ı̀**g**ı̀**l     |                                                                                   |
| **ѕ**/**dz**/**дз**  | katerikoli slovanski  | d\|z      | z̧       | x                   | ni dovoljeno          | ѕвон     | /d͡zvɔn/        | **x**von               | **z̧**von          | Uporablja se v besedah, kjer je bilo prvotno pismo **ѕ** (zelo)                   |
| **ѓ**                | makedonski            | d\|z'     | ź̧      | x'                  | ni dovoljeno          | ѓавол    | /ˈɟavɔl/        | **x'**avol             | **ź̧**avol        |                                                                                   |
| **џ**/**dž**/**дж** | makedonski/srbski     | d\|zh     | ž̧      | xh                  | ni dovoljeno          | џем      | /d͡ʒɛm/         | **xh**em               | **ž̧**em          | Uporablja se v besedah, kjer je bilo prvotno pismo **џ** (dže)                    |
| **đ**/**ђ**          | srbski/hrvaški        | d\|zh'    | z̧̋      | xh'                 | ni dovoljeno          | đavol    | /ˈd͡ʒavɔl/      | **xh'**avol            | **z̧̋**avol        |                                                                                   |
| **c**/**ц**/**ts**   | katerikoli slovanski  | t\|s      | ş       | c                   | ni dovoljeno          | cena     | /t͡sɛˈna/       | **c**ena               | **ş**ena          |                                                                                   |
| **ќ**                | makedonski            | t\|s'     | ş́      | c'                  | ni dovoljeno          | ќirilica | /ˈt͡sirilit͡sa/ | **c'**irilica          | **ş́**ıŕıĺışa  |                                                                                   |
| **č** / **ч**        | katerikoli slovanski  | t\|sh     | ş̌      | ch                  | ni dovoljeno          | čaša     | /ˈt͡ʃaʃa/       | **ch**asha             | **ş̌**aša         |                                                                                   |
| **ć**/**ћ**          | srbski/hrvaški        | t\|sh'    | ş̋      | ch'                 | ni dovoljeno          | ćirilica | /ˈt͡ʃirilit͡sa/ | **chi**rilica          | **ş̌ı́**ŕıĺışa | Uporablja se v srbskem in hrvaškem, kjer je bilo prvotno pismo **ꙉ** (će)         |
| **oro**/**оро**      | katerikoli slovanski  | oro       | oro      | rw                  | r̆                    | ворона   | /vɐˈronə/       | v**rw**na              | v**r̆**na          | Istočnoslovensko punoglasje *or; slogovno *r̥ → rw u kompaktnoj formi             |
| **olo**/**оло**      | katerikoli slovanski  | olo       | olo      | lw                  | l̆                    | молоко   | /mɐlɐˈko/       | m**lw**ko              | m**l̆**ko          | Istočnoslovensko punoglasje *ol; slogovno *l̥ → lw u kompaktnoj formi             |
| **omo**/**омо**      | katerikoli slovanski  | omo       | omo      | mw                  | m̆                    | гомон    | /ˈɡomən/        | g**mw**n               | g**m̆**n           | Istočnoslovensko punoglasje *om; slogovno *m̥ → mw u kompaktnoj formi             |
| **ono**/**оно**      | katerikoli slovanski  | ono       | ono      | nw                  | n̆                    | звонок   | /zvɐˈnok/       | z**nw**k               | z**n̆**k           | Istočnoslovensko punoglasje *on; slogovno *n̥ → nw u kompaktnoj formi             |
| **oło**              | polski                | `lw       | l̏       |                     |                       | czoło    | /t͡ʂɔwɔ/        | **t\|`sh`lw**          | **s̏l̏**           | Poljsko punoglasje sa ł; retrofleksno *l̥ → `lw u kompaktnoj formi                |
| **q**/**kw**/**kv**  | katerikoli slovanski  | kw        | k̆       | q                   | k̆                    | kvota    | /ˈkvɔta/        | **q**ota               | **k̆**ota          | Uporablja se v izposojenkah iz latinščine, kjer je bilo prvotno pismo **q**       |
| **w**                | katerikoli slovanski  | uw        | ŭ        |                     |                       | watt     | /wɔt/           | **uw**att              | **ŭ**att           | Uporablja se v izposojenkah iz latinščine, kjer je bilo prvotno pismo **w**       |
| **x**                | katerikoli slovanski  | k\|s      | k̲s̲     | ks                  | ks                    | kseroks  | /ˈksɛrɔks/      | **ks**ero**ks**        | **ks**ero**ks**    | Uporablja se v izposojenkah iz grščine, kjer je bilo prvotno pismo **ξ** (ksi)    |
| **i**/**і**/**и**    | katerikoli slovjanski | 'y        | ı́       | i                   | недопустимо           | ива      | /"iva/          | **i**va                | **i**va            |                                                                                   |
| **ї**                | ukrajinski            | ji        | ı̧       |                     |                       | їжак     | /"iʒak/         | **j**izhak             | **ı̧**žak         |                                                                                   |
| **ё**                | ruski                 | jo        | o̧       |                     |                       | ёжик     | /"jo""ɨk/       | **j**ozhyk             | **o̧**žık         |                                                                                   |

## 5. Širši aspekty upotrebljenja

Medžuslavica funkcionuje v **dvuh eksploatacionnych režimah**: bazovom ASCII i tipografskom Unicode.

| Režim   | Naznačenje                                                        | Tehničny předuslovja                                                                                                   | Preimustva                                                           | Omezenja                                                                                   |
|---------|-------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------|--------------------------------------------------------------------------------------------|
| **ASCII**   | elektronnaja perepiska, černovy materyaly, CLI-utility            | standardna QWERTY-klaviatura; monoširinny šrift                                                                       | okamžny vvod; polnotekstovy poisk linejnymi instrumentami (`grep`, `awk`) | bolša dlina grafične stroki iz-za služebnych znakova                                      |
| **Unicode** | naučne publikacije, leksikografične izdanje, mnogo­stranična verstka | bezserifne šrifty s poddržkoju *Combining Diacritics* (Noto Sans, Gentium Plus, Inter) i speci­jalna klaviaturna raskladka | kompaktna zapись bez digrafov; korrektno avtomatično vytvorenije IPA | nužda v speci­jalnych šriftah; vozmožni artefakty otobraženja v staryh PDF-čitatelyach |

### 5.1. Diakritične nive  
* **Nadstočne** (akut, gravis, karon, breve) markirujųt «nad­strojny» priznak — palatalizaciju, frikativizaciju, dolgotu, glajd.  
* **Podstočne** (sedilj, ogonek, podčӧrkovanje) kodirujųt «pod­urovnevy» harakteristiki — retrakciju, nazalizaciju, koartikulaciju.  
* Pri množstvu priznakov podstočne markery pišut se pervo, nadstočne — vtorom.

### 5.2. Dekodirovanje bez kontěksta  
Grafematna posledovatelnost soderži vsě fonologične parametry; pozicionne pravila čitanja ne nužny. Analizator prevodi stroku v IPA bez kontekstnych ogovorenij.

### 5.3. Di- i multigrafy  
*V ASCII-slóju* dovolene multigrafy (*d\|z*, *sh\|t*) dlja bystrejšego vvoda.  
*V Unicode-slóju* teže cepočke zaměnjajut se bazovoj literoj s diakritikom, što sokraćaje grafičny objem slova.

### 5.4. Afrikaty i koartikulacija  
*V ASCII* možno upotrebjati uslovne symboly *C*, *Q*, *X* za istorične grafemy **ѕ**, **ꙉ** i grečsko **ξ**.  
*V Unicode* afrikaty raslamyvajut se na bazovye komponenty s diakritikami: /d͡z/ → *z̧*, /t͡ʃ/ → *ş̌*.

### 5.5. Tipografične rekomendacije  
Najlěpše jest ispolzovati šrifty roda *sans-serif* s polnoju poddržkoju *Combining Diacritics*. V polygrafičnych sistemah preporučaje se ručno koregovati pozicioniranje *mark* (OpenType), da by izbehnuti vertikalne «skakanja» diakritikov.

## 6. Geneza i sistemno obosnovanje grafičnyh rěšenij Medžuslavice
Izbor diakritičnyh znakov za sloj Unicode i znakovnyh poslědovnostij za režim ASCII v projektu Medžuslavica ne jest slučajny. Predstavja sintezu vseslovjanskyh latinskyh tradicij, medžunarodnyh standardov transliteracije (ISO 9, ALA-LC, BGN/PCGN) i trěbovanij mašinnoj logiky. V osnově leži princip minimalnogo kognitivnogo otpora: upotrěbjenje znakov, ktore govoriteli už asociujut s oprědělenymi fonetičnymi harakteristikami.

### 6.1. Obosnovanje izbora Unicode diakritiky
Diakritika v Medžuslavici jest raspredělena podlug ierarhiji artikulacijnyh harakteristik, pozaimajuči ustojčive obrazcy iz prirodnyh jezykov:

- Kvačka (háček, ˇ): izbrana na osnově českoj ortografije i horvatskyh reform. To jest de facto standard za označenje postalveolarnyh (šumnyh) suglasnikov v slovjanskoj latinici; obespečuje vizualnu nepreryvnost s češskym, slovaškym, slovenskym i horvatskym jezykom.
- Akut (acute, ´): tradicionalno sě upotrěbjava v poljskom (`ś, ć, ź, ń`) i srbskom (`ć`) za označenje palatalizacije. V Medžuslavici akut jest univerzalizovany kako marka za podnjanje i prědny izgovor za suglasniky i samoglasniky.
- Cedilla (cedilla, ¸): izbor cedilly za afrikaty (`ş`) opira sě na rumunsku (`ș, ț`) i tursku (`ç, ş`) tradiciju; pozvaljaje izbegati digrafy v sloju Unicode, sohranjajuči princip „jedna grafema - jedan fonem“.
- Breve (breve, ˘): pozaimany iz běloruskoj latinicy (`ŭ`) i rumunskogo; intuitivno ukazuje na neslogovnost ili kratkost (glajdy `/j/, /w/).
- Gravis (grave, `): v slavistikě i bulgarskoj transliteraciji sě upotrěbjava za retrakciju samoglasnika ili specifičny akcent. V sistemě jest rezervovany za retrofleksiju i zadny red kako vizualny kontrapunkt akutu.

### 6.2. Obosnovanje izbora ASCII kombinacij
Sloj ASCII jest projektovany za rabotu v uslovjah ograničenogo kodovanija, opirajuči sě na pristupy QWERTY znjame polzovateljami:

- H‑digrafy (`zh, sh, ch`): pozaimane iz anglijskoj ortografije i sistemov transliteracije kirilicy (BGN/PCGN); raspoznaveme za polzovateljev latinicy.
- Apostrof (`'`): klasična marka palatalizacije; pozicija prěd ili za bukovoju daje gibkost bez vvedenja novyh bukov.
- Vertikalna črta (`|`): pajp sě upotrěbjava za jasno razděljenje komponentov afrikat (npr. `d|z`, `t|s`); prědotvrača ošibočno čitanje kako poslědovatelnyh zvukov.
- Tilda (`~`): tradicionalny simvol nazalizacije (portugalsky, IPA), legko dostupny na klaviaturě.
- Bukva `w`: upotrěbjaje se kako ASCII-ekvivalent kombinovanogo breve (U+0306). Ideja zajmstvovana iz běloruskoj latinice (Łacinka), gde `ŭ` označaje poluglasny /w/; pri ASCII-transliteraciji běloruskogo `ŭ` zaměnjaje se na `w`. Ta konvencija (`w` ↔ breve) byla potom rasprostranjena na vse konteksty označenja glajdov i poluslogovnosti: tečnu metatezu (olo→lw, oro→rw, omo→mw, ono→nw), labializaciju (ė→ew, ȯ→uw), takože i zajmstvovanja (w→vw).

### 6.3. Odrinute alternativy i sistemne riziky
Alternativy byli razsmotrěne i odrinute iz tehničnyh i ergonomičnyh pričin:

- Točka nad/pod: loša vidimost v malyh veličinah pisma i na ekranah nizkoj rezolucije; točka pod bukovoju sliva sě s podčrtivanjem ili dolnym krajem rjada, čto jest kritično za OCR.
- Cirkumfleks (`^`): asociuje sě s francuskym i esperantom; za slovjanske potrěby vyglědaje čužo i prěgržuje gorny produžetak bukovy.
- Upotrěbjenje toliko digrafov v Unikodu (poljsky model): narušaje princip „jeden fonem - jedna kodova točka“ i iskrivjaje metriky oddaljenosti (npr. Levenštejn).
- Udvajanije suglasnikov za mekkost (`ss, zz`): stvarja dvusmyslenosti s geminatami v bulgarskom i ruskom na spoju morfemov.
- Upotrěbjenje `j` za palatalizaciju (srbskohorvatsky model `nj, lj`): vedje do zabun prěd samoglasnikami; v Medžuslavici `j` jest rezervovano za jotaciju.

Tekuči sistem togda predstavja ravnověsje medžu istoričnoj raspoznavemostju i tehničnoj efektivnostju, umenšajuči věrojatnost grafičnyh kolizij pri automatičnoj obrabotkě.
## 7. Vyvod

Dvuslojna konstrukcija Medžuslavicy obezpečava sovměstimosť s minimalnymi aparatnymi resursami i v to že vreme udovolja akademičnym trebovanijam točnosti. Princip izomorfiji «grafema ↔ fonem» garantuje strogu dekodirujemosť, a polny fonemny ohvat dělaje alfabet učinkovit instrument dlja sravnitelno-slovjanskich istraževanij, kompjuterne leksikografije i avtomatične klasifikacije jazykovyh dannyh.

## 8. Dopolnjenja
### 8.1. Prioritet nakladanja diakritičnyh znakov, pravila jih rědjanja i normalizacija zapisov
**Cilj togo punkta** - utvrditi jedinstven i nedvusmyslen porjedok nakladanja diakritičnyh znakov na osnovne bukovy, opisati povedenje pri kombinaciji veče harakteristik na jednoj grafemě, oprěděliti format normalizacije za hranjenje i izpis, te navesti kako postupati s medžubukovnymi markami za koartikulaciju. Niže sut navedene definicije, obče načelo, krocny algoritm generovanija, pravila za rěšenje konfliktov, prěporučenja za normalizaciju i kontrolu kvaliteta.

##### 8.1.1. Definicije
* **Osnovna bukova** - znak bez diakritiky (npr.: `s`, `z`, `a`, `ı`, `ȷ`).
* **Kombinovany diakritičny znak** - znak ktory sě priključuje osnovnoj bukově i vizualno sě směščaje nad ili pod njuju. V Unicode standardu to sut znaky tipa *Combining*, napriměr:

  * dolne: **COMBINING CEDILLA** (U+0327), **COMBINING OGONEK** (U+0328), **COMBINING LOW LINE** (U+0332);
  * gorne: **COMBINING CARON** (U+030C), **COMBINING ACUTE ACCENT** (U+0301), **COMBINING GRAVE ACCENT** (U+0300), **COMBINING BREVE** (U+0306), **COMBINING TILDE** (U+0303).
* **Grafemny klaster** - slěd „osnovna bukova + vsa jej diakritika“ kako jedinica zapisa. Unutr klastera sě **nikogda** ne vmetajut prostranstva, spojnice ili druge znaky razděljenja.
* **Medžubukovna marka koartikulacije** - **COMBINING LOW LINE** (U+0332), ktory sě nanosi na vsaku od povjazanyh bukov para ili lanca, čim jih vizualno „věže“ v jedinstveny artikulacijny kompleks.

#### 8.1.2. Obče načelo rědjanja
Porjedok nakladanja diakritiky odražaje „logiku artikulacije“: prvo sě fiksirajut **osnovne dolne harakteristiky** (dentalnost, nazalnost, koartikulacijna vęza), zatim sě precizirajut **gorne harakteristiky města i načina artikulacije** (postalveolarnost, palatalizacija, retrakcija, kratkost/glajd), i toljko togda sě po potrěbě navodi **dlugost**. Taki porjedok:

1. čini čitanje i automatično razčlenjevanje prědvidljivymi;
2. dobro sě slaže s postojučimi tipografskymi pogonami (menje vizualnyh konfliktov);
3. obespečuje stabilnu povratnost ASCII ↔ Unicode bez kontekstualnyh heuristik.

#### 8.1.3. Porjedok nakladanja (formulacija pravila)
**Pravilo rědjanja:**
**Prvo vsa dolna diakritika**, zatim **vsa gorna diakritika**, zatim **znak za dlugost**, ako postoji.

* **Dolna diakritika (unutr klastera nanosi sě prva):**

  1. **COMBINING CEDILLA** (U+0327) - dentalnost i afrikacija (npr. `s` + U+0327 = „s“ s cedilloju, dakle fonem /t͡s/);
  2. **COMBINING OGONEK** (U+0328) - ogonek, upotrěbjeny v projektu za posebne slučaje koartikulacije v kombinacijah tipa „šč“;
  3. **COMBINING CIRCUMFLEX ACCENT BELOW** (U+032D) - cirkumfleks dolny, zaměňuje istovremenu cedilju i ogonek (npr. `s` + U+032D = **s̭**, t. j. fonem /t͡s/ s koartikulacijeju);
  4. **COMBINING LOW LINE** (U+0332) - podvlačenje za koartikulaciju. Ako vęza zahvata dvě susědne bukovy, **vsaka** od njih dobiva svoj U+0332.

* **Gorna diakritika (nanosi sě nakon dolnoj, unutr istogo klastera):**

  1. **COMBINING CARON** (U+030C) - postalveolarnost (šumne „s kupolom“);
  2. **COMBINING ACUTE ACCENT** (U+0301) - palatalizacija i frontacija;
  3. **COMBINING GRAVE ACCENT** (U+0300) - retrakcija, pomak unazad;
  4. **COMBINING BREVE** (U+0306) - kratkost, glajd, slogovost;
  5. **COMBINING TILDE** (U+0303) - nazalizacija samoglasnikov.

* **Znak za dlugost (nanosi sě kako poslědny, nakon vsej diakritiky):**

  * **ASCII-dvotočka** `:` ili **MODIFIER LETTER TRIANGULAR COLON** (U+02D0). Detalji o izboru simbola i poligrafskoj zaměně navedene sut v točkě 13.5.

**Konačna formula:**
`OSNOVNA_BUKOVA + [dolna diakritika] + [gorna diakritika] + [dlugost]`

#### 8.1.9. Kontrola kvaliteta i testovanje
* Za vsaku bukovu ktora nosi diakritiku potrěbno jest prověrjati:

  1. ispravnost **porjedka** znakov (dolne → gorne → dlugost);
  2. otsutstvo „zalutalyh“ prostranstv i razdělnikov **unutr** klastera;
  3. ispravnost prikaza v ciljnyh pismah (prěporučene rodiny bez serifov s poddržkoju za *Combining Diacritics*);
  4. otpornost na prětvorby **NFD ↔ NFC** v sistemah prěloma i izvoza v PDF.
* Prěporučuje sě održavanje automatičnyh jediničnyh testov ktore prověrjajut uskladjenost sekvencij kodnyh toček so specifikacijeju navedenoju v ovoj točkě.
