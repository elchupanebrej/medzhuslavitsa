<!-- Language: Polish (Latin) -->
# Medžuslavica — uniwersalny słowiański alfabet

## 1. Rozszerzone cele nowego alfabetu

**Medžuslavica** to sztucznie skonstruowany, uniwersalny system graficzny przeznaczony do pełnej reprezentacji fonemów wszystkich współczesnych języków słowiańskich. Grafematyka została opracowana *ex nihilo* i realizuje zasadę izomorfii **(jedna grafema ↔ jeden fonem)**.

1. **Dwuwarstwowa architektura „ASCII ↔ Unicode”**  
   *W codziennej komunikacji tekstowej* wystarcza czysty ASCII, zgodny ze standardową klawiaturą QWERTY.  
   *W praktyce naukowo-wydawniczej* ten sam tekst jest jednoznacznie konwertowany do rozszerzonego Unicode z nad- i podwierszowymi znakami diakrytycznymi oraz nowymi grafemami; konwersja jest obustronnie jednoznaczna.   

2. **Pełne pokrycie fonemowe**  
   System obejmuje inwentarz artykulacyjny około dwudziestu idiomów słowiańskich, w tym warianty dialektalne i historyczne.

3. **Zasada izomorfii grafema ↔ fonem**  
   Każdemu fonemowi odpowiada litera podstawowa lub litera z jednym znakiem diakrytycznym; digrafy i trigrafy są wyeliminowane z warstwy Unicode.

4. **Jednoznaczna transkrypcja i formalizowalna porównywalność**  
   Dowolny ciąg zapisany Medžuslavicą deterministycznie przekłada się na unikalną sekwencję IPA, co umożliwia bezpośrednie stosowanie algorytmów metrycznych (Levenshtein-Damerau, n-gramy) bez wcześniejszej normalizacji korpusów.

5. **Minimalizacja nadmiaru graficznego**  
   Znaki diakrytyczne wprowadza się wyłącznie wtedy, gdy niosą informację; znaki dekoracyjne nie są stosowane.

6. **Optymalizacja pod kątem przetwarzania komputerowego**  
   Ścisła korelacja „fonem ↔ punkt kodowy” ułatwia implementację silników fontowych i przechowywanie w bazach danych, a możliwość zapisu tekstu w czystym ASCII gwarantuje zgodność z systemami o ograniczonej obsłudze Unicode.


## 2. Kluczowe zasady i reguły diakrytyki

| Reguła | ASCII | Unicode | Diakrytyka | Wyjaśnienie w ASCII | Słowo | MFA | Medžuslavica | Język |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Jotowane samogłoski | ja | a̧ | Sedilj | j przed samogłoską | jabłko | /ˈjabwko/ | **a̧**b`lko | polski |
| Frikatywizowane spółgłoski | zh | ž | Karon | h po spółgłosce | życie | /ˈʒɨt͡ɕɛ/ | **ž**ış̌é | polski |
| Frontowane samogłoski | 'y | ı́ | Akut | ' przed samogłoską | ikra | /iˈkra/ | **ı́**kra | polski |
| Palatalizowane spółgłoski | s' | ś | Akut | ' po samogłosce | koń | /kɔɲ/ | ko**ń** | polski |
| Post-dentalne afrykaty | t\|s | ş | Sedilj | koartykulacyjne \| między spółgłoskami | cena | /t͡sɛˈna/ | **ş**ena | polski |
| Przed‑dentalne afrykaty | sh\|t | š̨ | Ognjek | koartykulacyjne \| między spółgłoskami | щавел | /ˈʃ͡tavɛl/ | **š̨**avel | bułgarski |
| Retroflexne spółgłoski | `l | l̀ | Gravis | ` przed spółgłoską | łódź | /wut͡ɕ/ | **l̀**u**z̧̋** | polski |
| Złożone/polusamogłoski/glajdy | uw | ǔ | Breve | w po literze | ŭtka | /ˈu̯tka/ | **ǔ**tka | białoruski |
| Koartykulacja | sh\|t\|sh | š̨ ̲š̲ | Podkreślenie | koartykulacyjne \| między literami | щукa | /ʃ͡t͡ʃukɐ/ | **š̨ ̲š̲**uka | ukraiński |
| Nosowe samogłoski | a~ | ã | Tilda | ~ po literze | mąż | /mɔ̃ʂ/ | m**ã**`ž | polski |
| Długie samogłoski | a: | a: | Nema | : po samogłosce | kráva | /kraːva/ | kr**a:**va | czeski |
| Retrirowane samogłoski | `y | ı̀ | Gravis | ` przed samogłoską | ъгъл | /ɤɡɤl/ | **ı̀**g**ı̀**l | bułgarski |
| Jednoczesna frykatywizacja z retrofleksją | `sh | s̏ | Podwójny grawis | nie upraszcza się | шаша | /ʂaʂa/ | **s̏**a**s̏**a | białoruski |
| Jednoczesna frykatywizacja z palatalizacją | sh' | s̋ | Podwójny akut | nie upraszcza się | śruba | /ˈɕruba/ | **s̋**ruba | polski |
| Jednoczesny glajd z retrofleksją/retrakcją | `lw | l̏ | Podwójny grawis | nie upraszcza się | czoło | /t͡ʂɔwɔ/ | s̏**l̏** | polski |
| Jednoczesny glajd z palatalizacją/frontacją | l'w | l̋ | Podwójny akut | nie upraszcza się | полёт | /poˈlʲot/ | p**l̋**t | rosyjski |
| Jednoczesna przed- i post-dentalna afrykata | t\|s\|t | s̭ | Cyrkumfleks dolny | nie upraszcza się | bractwo | /ˈbrat͡stfɔ/ | bra**s̭**vo | polski |

## 3. Podstawowy alfabet (bez diakrytyki)

| Litera | ASCII | IPA    | Język | Słowo    | IPA słowa  | U-Medžuslavica |
|--------|-------|--------|-------|----------|------------|----------------|
| a      | /a/   | polski | auto  | /ˈaftɔ/  | **a**uto   |
| ı      | /ɨ/   | polski | mysz  | /mɨʃ/    | m**ı**š    |
| e      | /e/   | polski | era   | /ˈera/   | **e**ra    |
| o      | /o/   | polski | osa   | /oˈsa/   | **o**sa    |
| j́     | /j/   | polski | raj   | /raj/    | ra**j́**   |
| l      | /l/   | polski | łuk   | /wuk/    | **`l**uk   |
| m      | /m/   | polski | matka | /ˈmatka/ | **m**atka  |
| n      | /n/   | polski | nos   | /nɔs/    | **n**os    |
| r      | /r/   | polski | ręka  | /ˈrɛŋka/ | **r**ẽka   |
| b      | /b/   | polski | brat  | /brat/   | **b**rat   |
| p      | /p/   | polski | pole  | /ˈpɔlɛ/  | **p**ole   |
| d      | /d/   | polski | dom   | /dɔm/    | **d**om    |
| t      | /t/   | polski | tom   | /tɔm/    | **t**om    |
| g      | /ɡ/   | polski | głowa | /ˈɡwɔva/ | **g**`lova |
| k      | /k/   | polski | kraj  | /kraj/   | **k**raȷ́  |
| v      | /v/   | polski | woda  | /voˈda/  | **v**oda   |
| f      | /f/   | polski | forma | /ˈfɔrma/ | **f**orma  |
| z      | /z/   | polski | zorza | /zoˈrza/ | **z**orza  |
| s      | /s/   | polski | świat | /ɕfʲat/  | **s**v́at  |

## 4. Złożone/rzadkie połączenia grafemów i dozwolone uproszczenia

| Przykład             | Język              | ASCII     | Unicode  | Uproszczenie ASCII | Uproszczenie Unicode | Słowo    | MFA             | ASCII-Medžuslavica     | U-Medžuslavica     | Opis zastosowania                                                                        |
|----------------------|--------------------|-----------|----------|--------------------|----------------------|----------|-----------------|------------------------|--------------------|------------------------------------------------------------------------------------------|
| **rz**               | polski             | `zh       | `ž      |                    |                      | rzeka    | /ʐɛka/          | **`zh**eka             | **`ž**eka         | Połączenie **r** i **z** («rz»): karon nad *z*, podkreślenie łączy litery w jedną fonemę |
| **ř**                | czeski/słowacki    | `rzh      | r̀ž      |                    |                      | řeka     | /ˈr̝ɛka/         | **`rzh**eka             | **r̀ž**eka          | Czeska/słowacka litera **ř**: karon nad *z*, gravis nad *r*, oznacza /r̝/ |
| **ł**                | polski             | `l        | `l       |                    |                      | łódź     | /wut͡ɕ/         | **`l**u**dzh'**        | **l̀**u**ž̧'**    |                                                                                          |
| **ў**                | białoruski         | uw        | ŭ       |                    |                      | ŭrok     | /u̯rok/         | **uw**rok              | **ŭ**rok          |                                                                                          |
| **ż**/**ж**          | dowolny słowiański | zh        | ž       |                    |                      | żółty    | /ˈʒuwtɨ/        | **zh**uwtɨ             | **ž**uwtɨ         |                                                                                          |
| **sz**/**ш**         | dowolny słowiański | sh        | š       |                    |                      | szapka   | /ˈʃapka/        | **sh**apka             | **š**apka         |                                                                                          |
| **щ**                | ukraiński          | sh\|t\|sh | š̨ ̲š̲ | shtsh              | š̨ š               | щука     | /ʃ͡t͡ʃukɐ/      | **shtsh**uka           | **š̨ š**uka      |                                                                                          |
| **щ**                | bułgarski          | sh\|t     | š̨      | sht                | š̨                  | щавел    | /ˈʃ͡tavɛl/      | **sht**avel            | **š̨**avel        |                                                                                          |
| **ъ**                | bułgarski          | `y        | ı̀       |                    |                      | ъгъл     | /ɤɡɤl/          | **\`y**g&nbsp;**\`y**l | **ı̀**g**ı̀**l     |                                                                                          |
| **ѕ**/**dz**/**дз**  | dowolny słowiański | d\|z      | z̧       | x                  | nie dozwolone        | ѕvon     | /d͡zvɔn/        | **x**vɔn               | **z̧**vɔn          | Używa się w słowach, gdzie było pierwotnie pismo **ѕ** (zelo)                            |
| **ѓ**                | macedoński         | d\|z'     | ź̧      | x'                 | nie dozwolone        | ѓавол    | /ˈɟavɔl/        | **x'**avol             | **ź̧**avol        |                                                                                          |
| **џ**/**dž**/**дж** | macedoński/serbski | d\|zh     | ž̧      | xh                 | nie dozwolone        | џем      | /d͡ʒɛm/         | **xh**em               | **ž̧**em          | Używa się w słowach, gdzie było pierwotnie pismo **џ** (dže)                             |
| **đ**/**ђ**          | serbski/chorwacki  | d\|zh'    | z̧̋     | xh'                | nie dozwolone        | đavol    | /ˈd͡ʒavɔl/      | **xh'**avol            | **z̧̋**avol       |                                                                                          |
| **c**/**ц**/**ts**   | dowolny słowiański | t\|s      | ş       | c                  | nie dozwolone        | cena     | /t͡sɛˈna/       | **c**ena               | **ş**ena          |                                                                                          |
| **ќ**                | macedoński         | t\|s'     | ş́      | c'                 | nie dozwolone        | ќirilica | /ˈt͡sirilit͡sa/ | **c'**irilica          | **ş́**ıŕıĺışa  |                                                                                          |
| **cz** / **ч**       | dowolny słowiański | t\|sh     | ş̌      | ch                 | nie dozwolone        | czaša    | /ˈt͡ʃaʃa/       | **ch**aša              | **ş̌**aša         |                                                                                          |
| **ć**/**ћ**          | serbski/chorwacki  | t\|sh'    | ş̋    | ch'                | nie dozwolone        | ćirilica | /ˈt͡ʃirilit͡sa/ | **chi**rilica          | **ş̋ı́**ŕıĺışa | Używa się w serbskim i chorwackim, gdzie było pierwotnie pismo **ꙉ** (će)                |
| **oro**/**оро**      | dowolny słowiański | oro       | oro      | rw                 | r̆                   | ворона   | /vɐˈronə/       | v**rw**na              | v**r̆**na          | Wschodniosłowiańskie połnogłosie *or; zgłoskotwórcze *r̥ → rw w formie kompaktowej                                  |
| **olo**/**оло**      | dowolny słowiański | olo       | olo      | lw                 | l̆                   | молоко   | /mɐlɐˈko/       | m**lw**ko              | m**l̆**ko          | Wschodniosłowiańskie połnogłosie *ol; zgłoskotwórcze *l̥ → lw w formie kompaktowej                                  |
| **omo**/**омо**      | dowolny słowiański | omo       | omo      | mw                 | m̆                   | гомон    | /ˈɡomən/        | g**mw**n               | g**m̆**n           | Wschodniosłowiańskie połnogłosie *om; zgłoskotwórcze *m̥ → mw w formie kompaktowej                                                                       |
| **ono**/**оно**      | dowolny słowiański | ono       | ono      | nw                 | n̆                   | звонок   | /zvɐˈnok/       | z**nw**k               | z**n̆**k           | Wschodniosłowiańskie połnogłosie *on; zgłoskotwórcze *n̥ → nw w formie kompaktowej                                                                       |
| **oło**              | polski             | `lw       | l̏      |                    |                      | czoło    | /t͡ʂɔwɔ/        | **t\|`sh`lw**          | **s̏l̏**         | Polskie połnogłosie z ł; retrofleksyjne *l̥ → `lw w formie kompaktowej                         |
| **q**/**kw**/**kv**  | dowolny słowiański | kw        | k̆       | q                  | k̆                   | kwota    | /ˈkvɔta/        | **q**ota               | **k̆**ota          | Używa się w zapożyczeniach z łaciny, gdzie było pierwotnie pismo **q**                   |
| **w**                | dowolny słowiański | uw        | ŭ       |                    |                      | watt     | /wɔt/           | **uw**att              | **ŭ**att          | Używa się w zapożyczeniach z łaciny, gdzie było pierwotnie pismo **w**                   |
| **x**                | dowolny słowiański | k\|s      | k̲s̲     | ks                 | ks                   | kseroks  | /ˈksɛrɔks/      | **ks**erɔ**ks**        | **ks**erɔ**ks**    | Używa się w zapożyczeniach z greki, gdzie było pierwotnie pismo **ξ** (ksi)              |
| **i**/**і**/**и**    | dowolny słowiański | 'y        | ı́       | i                  | недопустимо          | ива      | /"iva/          | **i**va                | **i**va            |                                                                                          |
| **ї**                | ukraiński          | ji        | ı̧       |                    |                      | їжак     | /"iʒak/         | **j**izhak             | **ı̧**žak         |                                                                                          |
| **ё**                | rosyjski           | jo        | o̧       |                    |                      | ёжик     | /"jo""ɨk/       | **j**ozhyk             | **o̧**žık         |                                                                                          |

## 5. Rozszerzone aspekty użycia

| Tryb | Przeznaczenie | Wymagania techniczne | Zalety | Ograniczenia |
|------|---------------|----------------------|--------|--------------|
| **ASCII** | korespondencja elektroniczna, szkice, narzędzia CLI | klawiatura QWERTY; font monospace | natychmiastowy zapis; bezpośrednie wyszukiwanie pełnotekstowe (`grep`, `awk`) | dłuższe wiersze z powodu znaków pomocniczych |
| **Unicode** | publikacje naukowe, leksykografia, skład DTP | fonty sans-serif (Noto Sans, Gentium Plus, Inter) z obsługą *Combining Diacritics*; specjalny układ klawiszy | zwarty zapis bez digrafów; poprawne pozycjonowanie diakrytyków | konieczność zgodnych fontów; możliwe artefakty w starszych przeglądarkach PDF |

### 5.1. Poziomy diakrytyczne  
* **Nadwierszowe** (akut, gravis, haczek, breve) oznaczają cechy „nadbudowane” — palatalizację, frykatywizację, iloczas, glide.  
* **Podwierszowe** (cedilla, ogonek, podkreślenie) kodują cechy „podbudowane” — retrakcję, nasalizację, koartykulację.  
* Przy zestawianiu znaków najpierw zapisuje się podwierszowe, następnie nadwierszowe diakrytyki.

### 5.2. Dekodowanie niezależne od kontekstu  
Ciąg grafem zawiera explicite wszystkie parametry fonologiczne; reguły pozycyjne nie są potrzebne. Analizator zamienia tekst na IPA bez odwołań do kontekstu.

### 5.3. Di- i multigrafy  
*W warstwie ASCII* dozwolone są multigrafy (*d\|z*, *sh\|t*) dla przyspieszenia wprowadzania.  
*W warstwie Unicode* te same sekwencje zastępuje litera podstawowa z diakrytykiem, co skraca graficzną długość wyrazu.

### 5.4. Afrykaty i koartykulacja  
*W ASCII* można używać symboli *C*, *Q*, *X* dla historycznych grafem **ѕ**, **ꙉ** oraz greckiego **ξ**.  
*W Unicode* afrykaty są rozbijane na komponenty podstawowe z podkreśleniem: /d͡z/ → *z̧*, /t͡ʃ/ → *ş̌*.

### 5.5. Rekomendacje typograficzne  
Zaleca się fonty sans-serif z pełnym wsparciem *Combining Diacritics*. W systemach wydawniczych wskazana jest ręczna korekta *mark positioning* (OpenType), aby uniknąć pionowych „skoków” diakrytyków.


## 6. Geneza i systemowe uzasadnienie rozwiązań graficznych Medžuslavicy
Wybór znaków diakrytycznych dla warstwy Unicode oraz sekwencji znaków dla trybu ASCII w projekcie Medžuslavica nie jest przypadkowy. Stanowi on syntezę wszechsłowiańskich tradycji łacińskich, międzynarodowych standardów transliteracji (ISO 9, ALA-LC, BGN/PCGN) oraz wymogów logiki maszynowej. U podstaw leży zasada minimalnego oporu poznawczego: użycie znaków, które już kojarzą się użytkownikom z określonymi cechami fonetycznymi.

### 6.1. Uzasadnienie wyboru diakrytyki Unicode
Diakrytyka w Medžuslavicy jest rozmieszczona według hierarchii cech artykulacyjnych, zapożyczając trwałe wzorce z języków naturalnych:

- Karon (háček, ˇ): wybrany na podstawie czeskiej ortografii i chorwackich reform. Jest to standard de facto dla oznaczania spółgłosek postalweolarnych (szumiących) w slawistycznej łacinie; zapewnia wizualną ciągłość z językiem czeskim, słowackim, słoweńskim i chorwackim.
- Akut (acute, ´): tradycyjnie używany w języku polskim (`ś, ć, ź, ń`) i serbskim (`ć`) do oznaczania palatalizacji. W Medžuslavicy akut został uniwersalizowany jako znacznik podniesienia i frontacji dla spółgłosek i samogłosek.
- Cedilla (cedilla, ¸): wybór cedilli dla afrykat (`ş`) opiera się na tradycjach rumuńskiej (`ș, ț`) i tureckiej (`ç, ş`); pozwala uniknąć digrafów w warstwie Unicode, zachowując zasadę „jedna grafema — jeden fonem”.
- Breve (breve, ˘): zapożyczony z białoruskiej łacinki (`ŭ`) i rumuńskiego; intuicyjnie wskazuje na niesylabiczność lub krótkość (glidy `/j/, /w/).
- Gravis (grave, `): w slawistyce i bułgarskiej transliteracji używany do retrakcji samogłoski lub specyficznego akcentu. W systemie zarezerwowany dla retrofleksji i tylnego rzędu jako wizualny kontrapunkt dla akutu.

### 6.2. Uzasadnienie wyboru kombinacji ASCII
Warstwa ASCII została zaprojektowana do pracy w warunkach ograniczonych kodowań, opierając się na znanych użytkownikom podejściach QWERTY:

- Dwuznaki H (`zh, sh, ch`): zapożyczone z angielskiej ortografii i systemów transliteracji cyrylicy (BGN/PCGN); rozpoznawalne dla użytkowników alfabetu łacińskiego.
- Apostrof (`'`): klasyczny znacznik palatalizacji; pozycja przed lub po literze daje elastyczność bez wprowadzania nowych liter.
- Pionowa kreska (`|`): pipe jest używany do wyraźnego rozdzielenia komponentów afrykat (np. `d|z`, `t|s`); zapobiega błędnemu odczytaniu jako następujących po sobie dźwięków.
- Tilda (`~`): tradycyjny symbol nazalizacji (portugalski, IPA), łatwo dostępny na klawiaturze.
- Litera `w`: używana jako ekwiwalent ASCII kombinowanego brewisu (U+0306). Pomysł zaczerpnięty z białoruskiej łacinki (Łacinka), gdzie `ŭ` oznacza półsamogłoskę /w/; w transliteracji ASCII białoruskiego `ŭ` zastępuje się przez `w`. Konwencja ta (`w` ↔ brewis) została następnie rozszerzona na wszystkie konteksty oznaczenia glidów i półzgłoskotwórczości: płynną metatezę (olo→lw, oro→rw, omo→mw, ono→nw), labializację (ė→ew, ȯ→uw), a także zapożyczenia (w→vw).

### 6.3. Odrzucone alternatywy i ryzyka systemowe
Rozważano i odrzucono alternatywy z przyczyn technicznych i ergonomicznych:

- Kropka nad/pod: słaba widoczność w małych stopniach pisma i na ekranach o niskiej rozdzielczości; kropka pod literą zlewa się z podkreśleniem lub dolną krawędzią wiersza, co jest krytyczne dla OCR.
- Cyrkumfleks (`^`): kojarzy się z francuskim i esperanto; dla potrzeb słowiańskich wygląda obco i przeciąża górny element wydłużony litery.
- Użycie tylko digrafów w Unicode (model polski): narusza zasadę „jeden fonem — jeden punkt kodowy” i zniekształca metryki odległości (np. Levenshteina).
- Podwojenie spółgłosek dla miękkości (`ss, zz`): tworzy niejednoznaczności z geminatami w bułgarskim i rosyjskim na styku morfemów.
- Użycie `j` dla palatalizacji (model serbsko-chorwacki `nj, lj`): prowadzi do pomyłek przed samogłoskami; w Medžuslavicy `j` jest zarezerwowane dla jotacji.

Zatem obecny system stanowi równowagę między historyczną rozpoznawalnością a efektywnością techniczną, minimalizując prawdopodobieństwo kolizji graficznych przy automatycznym przetwarzaniu.
## 7. Wniosek  

Dwuwarstwowa konstrukcja Medžuslavicy łączy minimalne wymagania sprzętowe z akademicką precyzją. Zasada izomorfii „grafema ↔ fonem” zapewnia ścisłą dekodowalność, a kompletne pokrycie fonemowe czyni alfabet efektywnym narzędziem w slawistyce porównawczej, leksykografii komputerowej oraz automatycznej klasyfikacji danych językowych.

## 8. Uzupełnienia
### 8.1. Priorytet nakładania znaków diakrytycznych, zasady ich stosowania i normalizacja zapisów
**Cel tego punktu** — ustalenie jednolitego i jednoznacznego porządku nakładania znaków diakrytycznych na litery podstawowe, opisanie zachowania przy łączeniu kilku cech na jednej grafemie, określenie formatu normalizacji do przechowywania i wyświetlania, a także wskazanie, jak postępować z międzyznakowymi znacznikami koartykulacji. Poniżej przedstawiono definicje, ogólną zasadę, algorytm generowania krok po kroku, zasady rozwiązywania konfliktów, zalecenia dotyczące normalizacji i kontroli jakości.

##### 8.1.1. Definicje
* **Litera podstawowa** — znak bez diakrytyków (np.: `s`, `z`, `a`, `ı`, `ȷ`).
* **Łączony znak diakrytyczny** — znak, który dołącza się do litery podstawowej i wizualnie umieszcza się nad lub pod nią. W standardzie Unicode są to znaki typu *Combining*, na przykład:

  * dolne: **COMBINING CEDILLA** (U+0327), **COMBINING OGONEK** (U+0328), **COMBINING LOW LINE** (U+0332);
  * górne: **COMBINING CARON** (U+030C), **COMBINING ACUTE ACCENT** (U+0301), **COMBINING GRAVE ACCENT** (U+0300), **COMBINING BREVE** (U+0306), **COMBINING TILDE** (U+0303).
* **Klaster grafemiczny** — sekwencja „litera podstawowa + wszystkie jej diakrytyki” jako jednostka zapisu. Wewnątrz klastra **nigdy** nie wstawia się spacji, łączników ani innych znaków podziału.
* **Międzyznakowy znacznik koartykulacji** — **COMBINING LOW LINE** (U+0332), który nanosi się na każdą ze sprzężonych liter pary lub łańcucha, tym samym wizualnie „wiążąc” je w jeden kompleks artykulacyjny.

#### 8.1.2. Ogólna zasada stosowania
Porządek nakładania diakrytyków odzwierciedla „logikę artykulacji”: najpierw utrwala się **podstawowe cechy dolne** (dentalność, nosowość, złącze koartykulacyjne), następnie doprecyzowuje się **cechy górne miejsca i charakteru artykulacji** (postalweolarność, palatalizacja, retrakcja, krótkość/glid), a dopiero potem w razie potrzeby wskazuje się **długość**. Taki porządek:

1. czyni czytanie i automatyczną analizę przewidywalnymi;
2. dobrze współgra z istniejącymi silnikami typograficznymi (mniej konfliktów wizualnych);
3. zapewnia stabilną odwracalność ASCII ↔ Unicode bez heurystyk kontekstowych.

#### 8.1.3. Porządek nakładania (sformułowanie reguły)
**Reguła stosowania:**
**Najpierw wszystkie diakrytyki dolne**, potem **wszystkie diakrytyki górne**, następnie **znak długości**, jeśli występuje.

* **Diakrytyki dolne (wewnątrz klastra nanoszone jako pierwsze):**

  1. **COMBINING CEDILLA** (U+0327) — dentalność i afrykacja (np. `s` + U+0327 = „s” z cedillą, czyli fonem /t͡s/);
  2. **COMBINING OGONEK** (U+0328) — ogonek, używany w projekcie dla specjalnych przypadków koartykulacji w połączeniach typu „szcz”;
  3. **COMBINING CIRCUMFLEX ACCENT BELOW** (U+032D) — cyrkumfleks dolny, zastępuje jednoczesną cedillę i ogonek (np. `s` + U+032D = **s̭**, czyli fonem /t͡s/ z koartykulacją);
  4. **COMBINING LOW LINE** (U+0332) — podkreślenie dla koartykulacji. Jeśli złącze obejmuje dwie sąsiednie litery, **każda** z nich otrzymuje własne U+0332.

* **Diakrytyki górne (nanoszone po dolnych, wewnątrz tego samego klastra):**

  1. **COMBINING CARON** (U+030C) — postalweolarność (szumiące);
  2. **COMBINING ACUTE ACCENT** (U+0301) — palatalizacja i frontacja;
  3. **COMBINING GRAVE ACCENT** (U+0300) — retrakcja, przesunięcie do tyłu;
  4. **COMBINING BREVE** (U+0306) — krótkość, glid, sylabiczność;
  5. **COMBINING TILDE** (U+0303) — nazalizacja samogłosek.

* **Znak długości (nanoszony jako ostatni, po wszystkich diakrytykach):**

  * **Dwukropek ASCII** `:` lub **MODIFIER LETTER TRIANGULAR COLON** (U+02D0). Szczegóły wyboru symbolu i zamiany typograficznej podano w punkcie 13.5.

**Formuła końcowa:**
`LITERA_PODSTAWOWA + [diakrytyki dolne] + [diakrytyki górne] + [długość]`

#### 8.1.4. Algorytm generowania klastra krok po kroku (z reguł ASCII)

1. **Określ literę podstawową.**
   Przekształć sekwencję ASCII na odpowiednią literę podstawową. Przykłady:

   * `t|s` → litera podstawowa `s`;
   * `d|z` → litera podstawowa `z`;
   * `'` + samogłoska → litera podstawowa — odpowiednia samogłoska (`a`, `o`, `u`, `ı` itd.).

2. **Dodaj diakrytyki dolne, jeśli są wymagane.**

   * Dentalność i afrykacja → **COMBINING CEDILLA** (U+0327).
     Przykład: `t|s` → `s` + U+0327.
   * Szczególne przypadki z ogonkiem w połączeniach typu „szcz” → **COMBINING OGONEK** (U+0328).
   * Złącze koartykulacyjne → **COMBINING LOW LINE** (U+0332) na **każdej** literze uczestniczącej w złączu.

3. **Dodaj diakrytyki górne według hierarchii.**

   * Jeśli wymagana jest postalweolarność szeregu szumiącego, dodaj **COMBINING CARON** (U+030C).
   * Jeśli wymagana jest palatalizacja lub frontacja, dodaj **COMBINING ACUTE ACCENT** (U+0301).
   * Jeśli wymagana jest retrakcja (przesunięcie do tyłu), dodaj **COMBINING GRAVE ACCENT** (U+0300).
   * Jeśli wymagana jest krótkość, glid, sylabiczność, dodaj **COMBINING BREVE** (U+0306).
   * Jeśli samogłoska jest nazalizowana, dodaj **COMBINING TILDE** (U+0303).

4. **Dodaj znak długości w razie potrzeby.**

   * Postaw symbol długości **po** wszystkich diakrytykach.
   * Domyślnie używaj dwukropka `:`; przy wyjściu typograficznym system może zamienić `:` na U+02D0 bez utraty odwracalności.

#### 8.1.5. Przykłady

* **„ı” z cedillą i akutem** (przypadek /ji/ lub jotacji przed `i`):

  * Wizualnie: **ı̧́**
  * Sekwencja: `LATIN SMALL LETTER DOTLESS I (U+0131)` + `COMBINING CEDILLA (U+0327)` + `COMBINING ACUTE ACCENT (U+0301)`

* **„s” z cedillą i karonem** (afrykata /t͡ʃ/ jak w „cz”):

  * Wizualnie: **ş̌**
  * Sekwencja: `LATIN SMALL LETTER S (U+0073)` + `COMBINING CEDILLA (U+0327)` + `COMBINING CARON (U+030C)`

* **„z” z cedillą, karonem i akutem** (dźwięczna miękka afrykata postalweolarna /d͡ʑ/):

  * Wizualnie: **ž̧'**
  * Sekwencja: `LATIN SMALL LETTER Z (U+007A)` + `COMBINING CEDILLA (U+0327)` + `COMBINING CARON (U+030C)` + `COMBINING ACUTE ACCENT (U+0301)`

* **Koartykulacja na „š”** (podkreślenie jako złącze):

  * Wizualnie: **š̲**
  * Sekwencja: `LATIN SMALL LETTER S (U+0073)` + `COMBINING CARON (U+030C)` + `COMBINING LOW LINE (U+0332)`

* **Nazalizowana jotowana „a” z długością**:

  * Wizualnie: **ã̧:**
  * Sekwencja: `LATIN SMALL LETTER A (U+0061)` + `COMBINING CEDILLA (U+0327)` + `COMBINING TILDE (U+0303)` + `COLON (U+003A)`

#### 8.1.6. Rozwiązywanie konfliktów i przypadki szczególne

**Ogólny zakaz.** W jednym klastrze grafemicznym może znajdować się **nie więcej niż jeden górny znak diakrytyczny** (ze zbioru: karon U+030C, akut U+0301, gravis U+0300, breve U+0306, tilda U+0303, podwójny grawis U+030F, podwójny akut U+030B). Zabronione jest również jednoczesne używanie **cedilli** (U+0327) i **ogonka** (U+0328) na jednej literze. W przypadku konkurencji stosuje się następujące zasady przemianowania.

1. **Gravis z karonem lub breve nad spółgłoską.**
   Oba znaki zastępuje się **jednolitym podwójnym grawisem** `COMBINING DOUBLE GRAVE ACCENT` (U+030F).
   Przykłady:
   • chciano `s` + U+030C + U+0300 → otrzymujemy **s̏** (`s` + U+030F);
   • chciano `l` + U+0306 + U+0300 → otrzymujemy **l̏** (`l` + U+030F).

2. **Akut z karonem lub breve nad spółgłoską.**
   Oba znaki zastępuje się **jednolitym podwójnym akutem** `COMBINING DOUBLE ACUTE ACCENT` (U+030B).
   Przykłady:
   • chciano `s` + U+030C + U+0301 → otrzymujemy **s̋** (`s` + U+030B);
   • chciano `l` + U+0306 + U+0301 → otrzymujemy **l̋** (`l` + U+030B).

3. **Akut + tilda nad samogłoską.**
   Pozostaje **tylko tilda** nad samogłoską; akut zamienia się w **przedliterowy apostrof** (U+02BC), stojący **przed** samogłoską.
   Przykład: chciano `a` + U+0301 + U+0303 → otrzymujemy **ʼã** (U+02BC + `a` + U+0303).

4. **Diakrytyki dolne i długość.**
   Przemianowanie znaków górnych **nie wpływa** na dolne (cedilla, ogonek, podkreślenie), z wyjątkiem zakazu ich jednoczesnego użycia: jeśli cedilla i ogonek mają być na jednej literze, zastępowane są **COMBINING CIRCUMFLEX ACCENT BELOW** (U+032D).
    Przykład: chciano `s` + U+0327 + U+0328 → otrzymujemy **s̭** (`s` + U+032D).
   Znak długości stawia się, jak wcześniej, **na końcu** po wszystkich diakrytykach.

5. **Normalizacja.**
   Przekształcenia wykonuje się na etapie normalizacji Unicode **przed** sprowadzeniem do NFD/NFC. Celem jest uzyskanie jednego kanonicznego wyniku bez wielokrotnych górnych diakrytyków i zabronionych kombinacji dolnych diakrytyków, zgodnego z pozostałymi zasadami stosu (dolne → jeden górny → długość).

**Ilustracyjne przekształcenia**

* Było: **dzh'a** → stało się: **z̧̋a**.
* Było: **dzh'** → stało się: **z̧̋**.
* Było: **`sh** → stało się: **s̏**.
* Było: **`lw** → stało się: **l̏**.
* Było: **l'w** → stało się: **l̋**.
* Było: **'a~:** → stało się: **'ã:**.
* Było: **d|z|d** → stało się: **z̧̲d̲**.

#### 8.1.7. Normalizacja i przechowywanie
* **Domyślna forma przechowywania** — **Normalization Form D (NFD)**, czyli kanoniczna dekompozycja: „litera podstawowa” plus „łączone diakrytyki” w podanym w tym punkcie porządku.
* **Forma publikacji** — **Normalization Form C (NFC)** dopuszczalna pod warunkiem, że kompozycja nie zmienia logicznego porządku diakrytyków i nie prowadzi do pojawienia się prekomponowanych liter naruszających zasadę zakazu symboli `i`, `j`, `c`, `q`, `x` w warstwie Unicode.
* **Cel normalizacji** — zapewnienie jednakowej sekwencji punktów kodowych dla jednakowych grafemów we wszystkich plikach i systemach, co gwarantuje poprawne sortowanie, wyszukiwanie, porównywanie ciągów i mierzenie odległości (w tym Levenshteina–Damerau).

#### 8.1.8. Podział wierszy, wyszukiwanie i indeksowanie
* Podziały wierszy dopuszczalne są **tylko między klastrami grafemicznymi**.
* Indeksy wyszukiwania i wyrażenia regularne powinny traktować klaster jako niepodzielną jednostkę. Na przykład przy szukaniu „wszystkich afrykat /t͡s/” należy orientować się na literę podstawową `s` **z obecnością** **COMBINING CEDILLA (U+0327)**, a nie na konkretną reprezentację wizualną.
* Do podświetlania tekstu, podziału na tokeny i jednostek klikalnych należy stosować logikę „jeden klaster — jeden symbol”, aby nie „oderwać” diakrytyki od jej nośnika.

#### 8.1.9. Kontrola jakości i testowanie
* Dla każdej litery niosącej diakrytyki należy sprawdzać:

  1. poprawność **kolejności** znaków (dolne → górne → długość);
  2. brak „zabłąkanych” spacji i separatorów **wewnątrz** klastra;
  3. poprawność wyświetlania w docelowych krojach pisma (zalecane rodziny bezszeryfowe z obsługą *Combining Diacritics*);
  4. odporność na przekształcenia **NFD ↔ NFC** w systemach składu i eksportu do PDF.
* Zaleca się utrzymywanie automatycznych testów jednostkowych sprawdzających zgodność sekwencji punktów kodowych z podaną w tym punkcie specyfikacją.