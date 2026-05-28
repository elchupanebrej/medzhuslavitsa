<!-- Language: Interslavic (Latin) -->
# Kako normalizovati slovjansku fonetiku dla ljudij i algoritmov?

V slovjanskyh jezykah istorično razvitje pisma privedlo k raznonapravjenym ortografičnym rěšenjam.
To usložnjava uznavanje rodstvenyh slov člověkom i mješa algoritmičnu obrabotku korpusov: metriky podobnosti na urovi bukv nakazujuť za različija pisma, a ne za različija zvukov.
Niže najprvo razmatrajuť se tipične problemy na sopostavimyh priměrah iz nekoliko jezykov, potom predlagať se jedina sistema zapisa, koja snima tyje ograničenja.
V prvoj časti ne upominaje se konkretnaja sistema; v drugej časti opisuje se rěšenje, koje dalje nazyvaje se Medžuslavica.

# Problemy, ktore měšaju vzajemnomu razuměnju i vyčislitel’noj obrabotce

## 1. Odna i ta že fonema odražajetsja različnymi grafemami, a odna i ta že grafema odražajet različnyje fonemy

V různom slovjanskom prostranstve odnakovy zvuky pišuť se neodnakovo, a odnakove bukvy mogut označati različnyje zvuky. Postalveolarny frikativy /ʃ/ i /ʒ/ sut tipičny priklad: v russkoj i ukrajinskoj ortografii ispol’zujut se š i ž, v češskoj i slovenskoj — š i ž, v polskoj — digraf sz dla /ʃ/ i ż dla /ʒ/ narjadom s rz v istorično obumovljenyh pozicijah.

**Sopostavimy priměry.**

* rusko slovo желтый, pol’sko žółty, češko žlutý. Izgovor po Meďunarodnoj fonetičnoj abecedě (MFA): približno \[ˈʐɵltɨj], \[ˈʐuwtɨ], \[ˈʒlutiː]. Fonetna blizkost’ velika, no zapisy značajno razhodjať se.
* rusko slovo человек, pol’sko człowiek, češko člověk. Izgovor: približno \[t͡ɕɪlɐˈvʲek], \[t͡ʂwɔvjɛk], \[ˈt͡ʃlovjɛk]. Korěn’ poznavaemy, no grafičny rěšenja različny.

Sledstvo dla algoritmov: rastojańje Levenštejna–Damerau meždu takimi formami veliko iz-za nesootvetstvja grafem, hotja fonemna struktura vo mnogom sovpadaje.

## 2. Jotacija i měkkost’ kodirujut se po-raznomu

V nekotoryh ortografijah smjagčenje soglasnoj i prisutnost’ prethodečego glajda \[j] pišuť se specijalnymi glasnymi, v drugyh jezykah glajd vydělajetsja osobnoj bukvoj, a měkkost’ soglasnoj markirujetsja samostojatel’no.

**Sopostavimy priměry.**

* v russkoj ortografii bukvy е, ё, ю, я mogut odnovremenno označati poslidovnost’ \[j] + glasnuju i smjagčati prethodečuju soglasnuju: мел \[mʲel], Ева \[ˈjevə].
* v ukrajinskoj ortografii bukvy є, ї, ю, я posledovateljno dajuť \[je], \[ji], \[ju], \[ja]: їжак \[jiˈʒak], Єва \[ˈjeva].
* v polskoj ortografii glajd obično vyražajetsja osobnoj bukvoj j: jest \[jɛst], ja \[ja].

Sledstvo: odin i tot že priznák raspodělajetsja po različnyh nositeljach zapisa, čto osložnjava avtomatično sopostavjenje korpusov.

## 3. Palatalizacija vyražajetsja čerez različny mehanizmy

Smjagčenje soglasnyh može označati se osobnym znakom měkkosti, nadstrojnoju črtoju, diakritikoj ili digrafom. To vedet k množestvu sluhovo ekvivalentnyh form.

**Sopostavimy priměry.**

* rusko konь \[konʲ], pol’sko koń \[kɔɲ], srbohorvatsko konj \[kɔɲ]. Odin zvuk na koncu slova predstavlen trěma ortografičnymi rěšenjami.
* pol’sko ćma \[t͡ɕma], rusko тьма \[tʲma]. Měkkost’ soglasnyh oformlena različnymi sredstvami.

Sledstvo: priznák palatalizacije pereměščaetsja meždu bukvami ili razkladaetsja na dva znaka, čto měša normalizaciji zapisa.

## 4. Afrikaty i koartikulyacija sozda­jut neodnoznačnosti

Afrikaty i scěpljene soglasny pišuť se razno: osobnoj bukvoj, digrafom, trigrafom ili čerez kontekstnyje pravila. Znak щ osoblivo pokazatelny, ibo ego fonetična realizacija različajetsja meždu jezykami.

**Sopostavimy priměry.**

* zvuk /t͡s/ peredajetsja kak c, kak c ili kak ts.
* zvuk /t͡ʃ/ peredajetsja kak č, kak č, kak cz ili kak sočetanje t + š.
* zvuk /d͡ʒ/ peredajetsja kak dž, kak dž, kak џ ili inogda bukvoj g v zajmstvovanjah.
* ukrajinska bukva щ čašče vsego označaje \[ʃt͡ʃ], bolgarska bukva щ običajno \[ʃt], russka bukva щ v sovremennoj norme často sootvęstvuet dolgoj alveolo-palatal’noj ščelinnoj \[ɕː].

Sledstvo: odin i tot že znak v različnyh jezykah skryvaje različny fonemny lancygi, čto sbiva i čitatelja, i programny analiz.

## 5. Nazalizacija jest lokalna osobina

Nazalizacija glasnyh fonologično značima v pol’skom jezyku i otsutstvuet v boljšinstve drugih slovjanskyh jezykov ili projavljaetsja allofonično.

**Sopostavimy priměry.**

* pol’sko mąż \[mɔ̃ʂ], češko manžel \[ˈmanʒɛl], rusko муж \[muʐ]. Semantična blizkost’ očividna, no prisutnost’ nazalizacije i soprovoždajuščeje pozicionnoje izměnjenje sozda­jut grafičny raznoboj.

Sledstvo: bez obščej normy dla nazalizacije sopostavjenje zapisov osložneno.

## 6. Dĺžina glasnyh nepосledovatel’no odražajetsja v pismu

V nekotoryh jezykah dĺžina glasnyh fiksirujetsja, v drugyh — net, hotja protivopostavjenje po dĺžině vlivaje na fonologiju i morfologiju.

**Sopostavimy priměry.**

* češko kráva \[ˈkraːva], rusko корова \[kɐˈrovə], pol’sko krowa \[ˈkrɔva]. Priznák dĺžiny prisutstvuet v odnoj zapisi i otsutstvuet v drugih.

Sledstvo: dĺžina vypadaje iz avtomatičnogo sravnjenja, jesli ne iměti jedinyh označenij.

## 7. Specijalne glasne trebujuť soglasovanyh sposobov zapisa

V bolgarskom jezyku ispol’zujetsja fonema sredne-zadnjego neogubljenogo glasnogo \[ɤ], dla kojej v drugih slovjanskyh jezykah net očividnogo bukvennogo sootvęstvija.

**Sopostavimy priměry.**

* bolgarsko ъгъл \[ɤɡɤl], rusko угол \[ˈuɡəl], ukrajinsko кут \[kut]. Sopostavjenje vozmožno, no sposoby zapisa zvuka \[ɤ] silno varirujut v transliteracijah.

Sledstvo: bez soglasovanej grafiki dla \[ɤ] voznikajut raznočtenja v korpusah i poiskě.

## 8. Poluglasne i slogovne soglasne odražajut se neodinakovo

Glajdy i slogovne sonoranty imajut različny ortografičny realizaciji v različnyh jezykah.

**Sopostavimy priměry.**

* beloruska bukva ў peredaje \[u̯] posle glasnyh: ўтка \[ˈu̯tka].
* pol’ska bukva ł v sovremennoj norme često sootvęstvuet \[w].
* slogovne r i l za­fiksovane v češskom i srpskom korpusah, no oformljajuť se po-raznomu.

Sledstvo: odna i ta že akustična realnost’ kodirujetsja različnymi grafemami, čto zatrudnja mežujezyčno sopostavjenje.

## 9. Tehničny ograničenja zapisa

Mnogočisleny digrafy i trigrafy razrušaju princip “odna bukva = odna fonema” i veduť k trudnostjam pri tokenizaciji i poiskě. Nadstrojne diakritiki konfliktujuť s točkami bukv i i j, čto vyzyvaet sboyi pri nalaganju neskolikyh znakov v jednej poziciji. Različne formy normalizacije Unicode veduť k tomu, že vizual’no odnakove poslědovnosti sostojat iz različnih kodovyh toček. Kromě togo, v mnogyh kanaloh obměna danimi prigoden tol’ko bazovy nabor latinskih simbolov bez diakritiki.
