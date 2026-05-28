<!-- Language: Russian (Cyrillic) -->
# Розетский камень: ядро, усилители, примечания

## Зачем нужен этот текст

* Показать на параллельных примерах, как разные орфографические традиции отражают сходные звуки, и как нормализованная запись делает родство слов и фонем прозрачным для читателя.
* Протестировать конвертацию между базовым режимом без диакритики и типографским режимом Юникода: проверить правила йотации, палатализации, аффрикат, коартикуляции, назализации, долготы, специальных гласных, глайдов и слоговых согласных.
* Служить эталонным набором для автоматических проверок: контроль нормализованной формы декомпозиции Юникода, правильного порядка диакритических знаков, устойчивости к преобразованиям композиции и декомпозиции, корректности токенизации по графемным кластерам.
* Дать измеримый эффект для сопоставления: сравнивать расстояние Левенштейна–Дамерау между версиями текста в традиционных орфографиях и в унифицированной записи и демонстрировать уменьшение расстояний.
* Упростить демонстрации и обучение: один и тот же рассказ подходит для презентаций, документации и учебных материалов; краткие усиливающие фразы добавляют редкие и спорные звуки.
* Обеспечить расширяемость: возможно добавлять строки и языки, не нарушая сопоставимости корпуса.
* Помочь обучению инструментов: транслитераторы, парсеры, сегментаторы и системы подсветки синтаксиса могут использовать этот текст как тестовый стенд.
* Текст намеренно использует базовую лексику с устойчивыми когнатами. Это повышает сопоставимость и делает эффект нормализованной записи более наглядным.
* Усилители добавляют ключевые фонологические признаки, недостающие в конкретной версии ядра текста для данного языка.
* При необходимости возможно собрать компактную таблицу выравнивания по фонемным кластерам для каждой строки и предоставить целевые формы в унифицированной записи для базового и типографского режимов.

## Восточнославянские языки

### 🇷🇺 Русский (Русский)

#### Путешественник

Весенним вечером молодой путешественник с лёгким рюкзаком пришёл в маленькую деревню у реки. Он спросил у старой женщины о деревянном мосте и о красной дороге через лес. Она показала ему длинную карту и сказала, что с запада дует свежий ветер и ночью будет дождь. Путешественник выпил горячий чай, съел сыр и ржаной хлеб с мёдом и переночевал в тёплом доме. Утром он перешёл мост, услышал птиц и лягушек и быстро дошёл до городского рынка. Там он купил нож, книгу и новые часы и написал короткую записку другу.

#### Усилители признаков

В озере плыла щука, и тёплый южный дождь шуршал по камышу.

###### Цель

буква щ; длительность шипящих; йотация гласных; мягкость согласных.

#### Ядро рассказа в Compact Unicode

<pre>V́eśenńım v́eş̌ȩ́rom ml̆doȷ́ put́ešés̨v́enńık s ĺogḱım ŕukzakom pŕıšól v maĺeńkuu̧ d́eŕevńu u ŕeḱı. On sprośıl u s̨aroȷ́ žénšı́nı o d́eŕev́annom moś̨e ı́ o krasnoȷ́ dr̆ǵe ş̌ȩ́ŕez ĺes. Ona pokazala ȩmu dĺınnuu̧ kartu ı́ skazala, ş̌'to s zapada duȩt sv́ežı́ȷ́ v́et́er ı́ noş̌ú̧ bud́et dož̨́. Put́ešés̨v́enńık vıṕıl goŕaş̌ı́ȷ́ ş̌áȷ́, sȩl sır ı́ ržanoȷ́ ǩĺeb s ḿodom ı́ ṕeŕenoş̌ȩ́val v t́oplom doḿe. Utrom on ṕeŕešól mos̨, uslıšal pt́ış ı́ ĺagušék ı́ bıs̨ro došól do gr̆dskogo rınka. Tam on kuṕıl nož, kńıgu ı́ novıȩ ş̌ásı ı́ naṕısal kr̆tkuu̧ zaṕısku drugu.</pre>

#### Усилители признаков в Compact Unicode

<pre>V oźeŕe plıla šúka, ı́ t́oplıȷ́ u̧žnıȷ́ dož̨́ šuršal po kamıšu.</pre>

### 🇺🇦 Украинский (Українська)

#### Мандрівник

Весняного вечора молодий мандрівник із легким наплічником прийшов до маленького села біля річки. Він спитав у старої жінки про дерев'яний міст і про червону дорогу через ліс. Вона показала йому довгу мапу й сказала, що із заходу віє свіжий вітер і вночі буде дощ. Мандрівник випив гарячий чай, з'їв сир і житній хліб із медом та переночував у теплому домі. Вранці він перейшов міст, почув птахів і жаб і швидко дійшов до міського ринку. Там він купив ніж, книжку і новий годинник та написав коротку записку другові.

#### Усилители признаков

В озері пливла щука, а ввечері з'явився туман над лісом.

###### Цель

буква щ как \[ʃt͡ʃ]; последовательная йотация.

#### Ядро рассказа в Compact Unicode

<pre>Vesńanoǧo veş̌óra ml̆dıȷ́ mandŕıvnık ı́z leǧkım napĺış̌'nıkom prıȷ́šov do maleńkoǧo sela b́ıĺa ŕış̌'kı. V́ın spıtav u s̨aroı̧ žı́nkı pro derev'a̧nıȷ́ ḿıs̨ ı́ pro ş̌érvonu dr̆ǧu ş̌érez ĺıs. Vona pokazala o̧mu dovǧu mapu ȷ́ skazala, šş̌ó ı́z zaǩodu v́ıȩ sv́ıžıȷ́ v́ıter ı́ vnoş̌ı́ bude došş̌'. Mandŕıvnık vıpıv ǧaŕaş̌ı́ȷ́ ş̌áȷ́, z'ı̧v sır ı́ žıtńıȷ́ ǩĺıb ı́z medom ta perenoş̌úvav u teplomu doḿı. Vranş́ı v́ın pereȷ́šov ḿıs̨, poş̌úv ptaǩı́v ı́ žab ı́ švıdko d́ıȷ́šov do ḿıśkoǧo rınku. Tam v́ın kupıv ńıž, knıžku ı́ novıȷ́ ǧodınnık ta napısav kr̆tku zapısku druǧov́ı.</pre>

#### Усилители признаков в Compact Unicode

<pre>V ozeŕı plıvla šş̌úka, a vveş̌éŕı z'a̧vıvśa tuman nad ĺısom.</pre>

### 🇧🇾 Белорусский (Беларуская)

#### Падарожнік

Вясновым вечарам малады падарожнік з лёгкім заплечнікам прыйшоў у маленькую вёску каля ракі. Ён спытаў у старой жанчыны пра драўляны мост і пра чырвоную дарогу праз лес. Яна паказала яму доўгую карту і сказала, што з захаду дзьме свежы вецер і ноччу будзе дождж. Падарожнік выпіў гарачы чай, з'еў сыр і жытні хлеб з мёдам і пераначаваў у цёплым доме. Раніцай ён перайшоў мост, пачуў птушак і жаб і хутка дайшоў да гарадскога рынку. Там ён купіў нож, кнігу і новы гадзіннік і напісаў кароткую запіску сябру.

#### Усилители признаков

Паблізу воўк выў у лесе, а сцежка вяла да вёскі праз жытнёвае поле.

###### Цель

буква ў после гласных; шипящие ж и ш.

#### Ядро рассказа в Compact Unicode

<pre>V́asnovım v́e`ş̌aram maladı padaro`žńık z ĺogḱım zapĺe`ş̌ńıkam prıȷ́`šoŭ u maĺeńkuu̧ v́osku kaĺa raḱı. O̧n spıtaŭ u s̨aroȷ́ `žan`ş̌ını pra draŭĺanı mos̨ ı́ pra `ş̌ırvonuu̧ darogu praz ĺes. A̧na pakazala a̧mu doŭguu̧ kartu ı́ skazala, `š̨o z zaǩadu ź̧ḿe sv́e`žı v́eş́er ı́ no`ş̌`ş̌u buź̧e do`ž`ž̧. Padaro`žńık vıṕıŭ gara`ş̌ı `ş̌aȷ́, z'ȩŭ sır ı́ `žıtńı ǩĺeb z ḿodam ı́ ṕerana`ş̌avaŭ u ş́oplım doḿe. Rańışaȷ́ o̧n ṕeraȷ́`šoŭ mos̨, pa`ş̌uŭ ptu`šak ı́ `žab ı́ ǩutka daȷ́`šoŭ da garadskoga rınku. Tam o̧n kuṕıŭ no`ž, kńıgu ı́ novı gaź̧ınńık ı́ naṕısaŭ karotkuu̧ zaṕısku śabru.</pre>

#### Усилители признаков в Compact Unicode

<pre>Pabĺızu voŭk vıŭ u ĺeśe, a sş́e`žka v́ala da v́osḱı praz `žıtńovaȩ poĺe.</pre>

## Западнославянские языки

### 🇵🇱 Польский (Polski)

#### Podróżnik

Pewnego wiosennego wieczoru młody podróżnik z lekkim plecakiem przyszedł do małej wsi nad rzeką. Zapytał starszą kobietę o drewniany most i o czerwoną drogę przez las. Pokazała mu długą mapę i powiedziała, że z zachodu wieje świeży wiatr, a w nocy będzie deszcz. Podróżnik wypił gorącą herbatę, zjadł ser i żytni chleb z miodem i przenocował w ciepłym domu. Rano przeszedł przez most, usłyszał ptaki i żaby i szybko dotarł na miejski targ. Tam kupił nóż, książkę i nowy zegarek i napisał krótką wiadomość do przyjaciela.

#### Усилители признаков

Wziął ciężką torbę do ręki i poszedł wąską ścieżką w gęsty las.

###### Цель

назальные гласные ą и ę; мягкие согласные ś, ź, ć; сочетание szcz.

#### Ядро рассказа в Compact Unicode

<pre>Pevnego vo̧sennego vȩ`ş̌oru m̀lodı podru`žńık z lekḱım pleşakȩm p`žı`šed̀l do màleȷ́ všı́ nad `žekã. Zapıtàl s̨ar`šã kobȩtẽ o drevńanı mos̨ ı́ o `ş̌ervonã drogẽ p`žez las. Pokazàla mu d̀lugã mapẽ ı́ povȩž̧á̀la, `že z zaǩodu vȩȩ š'vȩ`žı va̧tr, a v noşı bẽž̧é de`š`ş̌. Podru`žńık vıṕı̀l gorãşã ǧerbatẽ, za̧d̀l ser ı́ `žıtńı ǩleb z ḿodem ı́ p`ženoşovàl v ǩép̀lım domu. Rano p`že`šed̀l p`žez mos̨, us̀lı`šàl ptaḱı ı́ `žabı ı́ `šıbko dotar̀l na ḿeȷ́sḱı targ. Tam kuṕı̀l nu`ž, kš́ ã`žkẽ ı́ novı zegarek ı́ naṕısàl krutkã va̧domoš'ş̌' do p`žıa̧ǩéla.</pre>

#### Усилители признаков в Compact Unicode

<pre>Vž́ ã̀l ǩ́ ẽ`žkã torbẽ do rẽḱı ı́ po`šed̀l vãskã š'ǩé`žkã v gẽs̨ı las.</pre>

### 🇨🇿 Чешский (Čeština)

#### Cestovatel

Jednoho jarního večera mladý cestovatel s lehkým batohem přišel do malé vesnice u řeky. Zeptal se staré ženy na dřevěný most a na červenou cestu přes les. Ukázala mu dlouhou mapu a řekla, že od západu vane čerstvý vítr a v noci bude déšť. Cestovatel vypil horký čaj, snědl sýr a žitný chléb s medem a přenocoval v teplém domě. Ráno přešel přes most, uslyšel ptáky a žáby a rychle došel na městský trh. Tam koupil nůž, knihu a nové hodinky a napsal krátký vzkaz příteli.

#### Усилители признаков

U řeky stál dlouhý červený vůz a člověk čekal na další člun.

##### Цель

долгие гласные; буквы ř и č.

#### Ядро рассказа в Compact Unicode

<pre>Ȩdnoǧo a̧rńı:ǧo veş̌era mladı: şes̨ovatel s leǧkı:m batoǧem pr`žı́šel do male: vesńışe u r`žekı. Zeptal se s̨are: ženı na dr`ževȩnı: mos̨ a na ş̌ervenou şes̨u pr`žes les. Uka:zala mu dlouǧou mapu a r`žekla, že od za:padu vane ş̌ers̨vı: vı:tr a v noşı bude de:šş́. Şes̨ovatel vıpıl ǧorkı: ş̌aȷ́, sńedl sı:r a žı́tnı: ǩle:b s medem a pr`ženoşoval v teple:m domńe. Ra:no pr`žešel pr`žes mos̨, uslıšel pta:kı a ža:bı a rıǩle došel na mńesşkı: trǧ. Tam koupıl nu:ž, kńıǧu a nove: ǧod́ınkı a napsal kra:tkı: vzkaz pr`žı́:teĺı.</pre>

#### Усилители признаков в Compact Unicode

<pre>U r`žekı s̨a:l dlouǧı: ş̌ervenı: vu:z a ş̌lovȩk ş̌ekal na dalšı́: ş̌lun.</pre>

### 🇸🇰 Словацкий (Slovenčina)

#### Cestovateľ

Jedného jarného večera mladý cestovateľ s ľahkým batohom prišiel do malej dediny pri rieke. Opýtal sa starej ženy na drevený most a na červenú cestu cez les. Ukázala mu dlhú mapu a povedala, že zo západu fúka čerstvý vietor a v noci bude dážď. Cestovateľ vypil horúci čaj, zjedol syr a ražný chlieb s medom a prenocoval v teplom dome. Ráno prešiel cez most, počul vtáky a žaby a rýchlo došiel na mestský trh. Tam kúpil nôž, knihu a nové hodinky a napísal krátku správu priateľovi.

#### Усилители признаков

Na trhu kúpil džem zo sliviek a videl koňa; po ceste stretol Juraja.

###### Цель

долгие гласные; буквы č, ž, š; мягкие согласные ľ, ň, ď, ť.

#### Ядро рассказа в Compact Unicode

<pre>Jedne:ǧo a̧rne:ǧo veş̌era mladı: şes̨ovateĺ s ĺaǧkı:m batoǧom prıšı́el do maleȷ́ ded́ını prı rıeke. Opı:tal sa s̨areȷ́ ženı na drevenı: mos̨ a na ş̌ervenu: şes̨u şez les. Uka:zala mu dlǧu: mapu a povedala, že zo za:padu fu:ka ş̌ers̨vı: vıetor a v noşı bude da:žź̧. Tses̨ovateĺ vıpıl ǧoru:şı ş̌aȷ́, zȩdol sır a ražnı: ǩĺıeb s medom a prenoşoval v teplom dome. Ra:no prešı́el şez mos̨, poş̌ul vta:kı a žabı a rı:ǩlo došı́el na mesşkı: trǧ. Tam ku:pıl nŏž, kńıǧu a nove: ǧod́ınkı a napı:sal kra:tku spra:vu prıateĺovı.</pre>

#### Усилители признаков в Compact Unicode

<pre>Na trǧu ku:pıl ž̧em zo sĺıvıek a vıdel końa; po şes̨e s̨retol Juraa̧.</pre>

## Южнославянские языки

### 🇧🇬 Болгарский (Български)

#### Пътник

В пролетна вечер млад пътник с лек ранец пристигна в малко село до реката. Той попита стара жена за дървения мост и за червения път през гората. Тя му показа дълга карта и каза, че от запад духа свеж вятър и през нощта ще вали дъжд. Пътникът изпи горещ чай, изяде сирене и ръжен хляб с мед и пренощува в топла къща. Сутринта той мина по моста, чу птици и жаби и бързо стигна до градския пазар. Там купи нож, книга и нов часовник и написа кратка бележка до приятел.

#### Усилители признаков

На ъгъла на пътя стоеше щанд с ръжени хлябове и джем от сливи.

###### Цель

буква ъ; буква щ как \[ʃt]; аффриката дж.

#### Ядро рассказа в Compact Unicode

<pre>V proletna veş̌er mlad p`ıtńık s lek raneş pŕıś̨ıgna v malko selo do rekata. Toȷ́ poṕıta s̨ara žena za d`ırveńıa̧ mos̨ ı́ za ş̌erveńıa̧ p`ıt prez gorata. T́a mu pokaza d`ılga karta ı́ kaza, ş̌e ot zapad duǩa svež v́at`ır ı́ prez noš̨ta š̨e vaĺı d`ıž̨. P`ıtńık`ıt ı́zṕı goreš̨ ş̌aȷ́, ı́źade śırene ı́ r`ıžen ǩĺab s med ı́ prenoš̨uva v topla k`ıš̨a. Sutŕınta toȷ́ ḿına po mos̨a, ş̌u pt́ış́ı ı́ žab́ı ı́ b`ırzo ś̨ıgna do gradsḱıa̧ pazar. Tam kuṕı nož, kńıga ı́ nov ş̌asovńık ı́ naṕısa kratka beležka do pŕıa̧tel.</pre>

#### Усилители признаков в Compact Unicode

<pre>Na `ıg`ıla na p`ıt́a s̨oeše š̨and s r`ıžeńı ǩĺabove ı́ ž̧em ot sĺıv́ı.</pre>

### 🇷🇸 Сербский (Srpski)


#### Путник

Једне пролећне вечери млади путник са лаганим ранцем стигао је у мало село крај ријеке. Питао је стару жену за дрвени мост и за црвени пут кроз шуму. Она му је показала дугу карту и рекла да пуше свјеж вјетар са запада и да ће ноћу падати киша. Путник је попио врући чај, појео сир и ражани хљеб с медом и преноћио у топлој кући. Ујутру је прешао мост, чуо птице и жабе и брзо стигао до градске пијаце. Тамо је купио нож, књигу и нови sat и написао кратку поруку пријатељу.

#### Усилители признаков

На пијаци је купио џем од шљива и видео је коња; успут је срео Ђорђа.

###### Цель

аффриката dž; диграфы lj и nj; буква đ; буквы з́ и с́.

#### Ядро рассказа в Compact Unicode

<pre>Jedne proleş̌'ne ve`ş̌eŕı mlad́ı putńık sa lagańım ranşem ś̨ıgao ȩ u malo selo kraȷ́ ŕıȩke. Pı́tao ȩ s̨aru `ženu za drveńı mos̨ ı́ za şrveńı put kroz `šumu. Ona mu ȩ pokazala dugu kartu ı́ rekla da pu`še svȩ`ž vȩtar sa zapada ı́ da ş̌é noş̌ú padat́ı ḱı`ša. Putńık ȩ poṕıo vruş̌ı́ `ş̌aȷ́, poȩo śır ı́ ra`žańı ǩĺeb s medom ı́ prenoş̌ı́o u toploȷ́ kuş̌ı́. Uu̧tru ȩ pre`šao mos̨, `ş̌uo pt́ışe ı́ `žabe ı́ brzo ś̨ıgao do gradske ṕıa̧şe. Tamo ȩ kuṕıo no`ž, kńıgu ı́ nov́ı sat ı́ naṕısao kratku poruku pŕıa̧teĺu.</pre>

#### Усилители признаков в Compact Unicode

<pre>Na ṕıa̧ş́ı ȩ kuṕıo `ž̧em od `šĺıva ı́ v́ıdeo ȩ końa; usput ȩ sreo Džórž̧á.</pre>

### 🇲🇰 Македонский (Македонски)


#### Патник

Во пролетна вечер млад патник со лесен ранец стигна во мало село покрај реката. Тој ја праша старата жена за дрвениот мост и за црвениот пат низ шумата. Таа му покажа долга карта и рече дека од запад дува свеж ветер и ноќе ќе врне дожд. Патникот испи топол чај, изеде сирење и ржан леб со мед и преноќи во топла куќа. Наутро тој го помина мостот, ги слушна птиците и жабите и брзо стигна до градскиот пазар. Таму купи нож, книга и нов часовник и напиша кратка белешка до пријател.

#### Усилители признаков

На ќошето го сретна Ѓорѓи и купи џем од сливи.

###### Цель

буквы ќ, Ѓ, џ.

#### Ядро рассказа в Compact Unicode

<pre>Vo proletna veş̌er mlad patńık so lesen raneş ś̨ıgna vo malo selo pokraȷ́ rekata. Toȷ́ a̧ praša s̨arata žena za drveńıot mos̨ ı́ za şrveńıot pat ńız šumata. Taa mu pokaža dolga karta ı́ reş̌e deka od zapad duva svež veter ı́ noḱe ḱe vrne dož̨. Patńıkot ı́sṕı topol ş̌aȷ́, ı́zede śıreńe ı́ ržan leb so med ı́ prenoḱı vo topla kuḱa. Nautro toȷ́ go poḿına mos̨ot, ǵı slušna pt́ış́ıte ı́ žab́ıte ı́ brzo ś̨ıgna do gradsḱıot pazar. Tamu kuṕı nož, kńıga ı́ nov ş̌asovńık ı́ naṕıša kratka beleška do pŕıa̧tel.</pre>

#### Усилители признаков в Compact Unicode

<pre>Na ḱošeto go sretna Górǵı ı́ kuṕı ž̧em od sĺıv́ı.</pre>

### 🇭🇷 Хорватский (Hrvatski)

#### Putnik

Jedne proljetne večeri mladi putnik s laganim rancem stigao je u malo selo kraj rijeke. Pitao je staru ženu za drveni most i za crveni put kroz šumu. Ona mu je pokazala dugu kartu i rekla da puše svjež vjetar sa zapada i da će noću padati kiša. Putnik je popio vrući čaj, pojeo sir i ražani kruh s medom i prenoćio u toploj kući. Ujutro je prešao most, čuo ptice i žabe i brzo stigao do gradske pijace. Tamo je kupio nož, knjigu i novi sat i napisao kratku poruku prijatelju.

#### Усилители признаков

Na pijaci je kupio džem od šljiva i video je konja; usput je sreo Đorđa.

###### Цель

аффриката dž; диграфы lj и nj; буква đ.

#### Ядро рассказа в Compact Unicode

<pre>Jedne proĺetne veс̌eŕı mlad́ı putńık s lagańım ranşem ś̨ıgao ȩ u malo selo kraȷ́ ŕıȩke. Pı́tao ȩ s̨aru `ženu za drveńı mos̨ ı́ za şrveńı put kroz `šumu. Ona mu ȩ pokazala dugu kartu ı́ rekla da pu`še svȩ`ž vȩtar sa zapada ı́ da ş̌é noş̌ú padat́ı ḱı`ša. Putńık ȩ poṕıo vruş̌ı́ с̌aȷ́, poȩo śır ı́ ra`žańı kruǩ s medom ı́ prenoş̌ı́o u toploȷ́ kuş̌ı́. Uu̧tro ȩ pre`šao mos̨, с̌uo pt́ışe ı́ `žabe ı́ brzo ś̨ıgao do gradske ṕıa̧şe. Tamo ȩ kuṕıo no`ž, kńıgu ı́ nov́ı sat ı́ naṕısao kratku poruku pŕıa̧teĺu.</pre>

#### Усилители признаков в Compact Unicode

<pre>Na ṕıa̧ş́ı ȩ kuṕıo `ž̧em od `šĺıva ı́ v́ıdeo ȩ końa; usput ȩ sreo Džórž̧á.</pre>

### 🇲🇪 Черногорский (Crnogorski)

#### Putnik

Jedne proljećne večeri mladi putnik sa laganim rancem stigao je u malo selo kraj rijeke. Pitao je staru ženu za drveni most i za crvenu cestu kroz šumu. Ona mu je pokazala dugu kartu i rekla da duva svjež vjetar sa zapada i da će noću padati kiša. Putnik je popio vruć čaj, pojeo sir i ražani hljeb s medom i prenoćio u toploj kući. Ujutro je prešao most, čuo ptice i žabe i brzo stigao do gradske pijace. Tamo je kupio nož, knjigu i novi sat i napisao kratku poruku prijatelju.

#### Усилители признаков

Na pijaci je kupio džem od šljiva i vidio je konja; usput je śedio pod śenkom i sreo Đorđa.

##### Цель

Буквы ś, ź, đ, dž; иекавизмы (ije/je); специфическая мягкость согласных.

#### Ядро рассказа в Compact Unicode

<pre>Ȩdne prolȩćne večeŕı mlad́ı putńık sa lagańım ranşem ś̨ıgao ȩ u malo selo kraȷ́ ŕıȩke. Ṕıtao ȩ s̨aru ženu za drveńı mos̨ ı́ za şrvenu şes̨u kroz šumu. Ona mu ȩ pokazala dugu kartu ı́ rekla da duva svȩž vȩtar sa zapada ı́ da će noću padat́ı ḱıša. Putńık ȩ poṕıo vruć čaȷ́, poȩo śır ı́ ražańı ̌lȩb s medom ı́ prenoćı́o u toploȷ́ kućı́. Uu̧tro ȩ prešao mos̨, čuo pt́ışe ı́ žabe ı́ brzo ś̨ıgao do gradske ṕıa̧şe. Tamo ȩ kuṕıo nož, knı̧gu ı́ nov́ı sat ı́ naṕısao kratku poruku pŕıa̧telu̧.</pre>

#### Усилители признаков в Compact Unicode

<pre>Na ṕıa̧ş́ı ȩ kuṕıo ž̧em od šlı̧va ı́ v́ıd́ıo ȩ kona̧; usput ȩ śed́ıo pod śenkom ı́ sreo Đorđa.</pre>

### 🇸🇮 Словенский (Slovenščina)

#### Popotnik

Nekega pomladnega večera je mladi popotnik z lahkimi nahrbtnikom prišel v majhno vas ob reki. Vprašal je staro žensko za lesen most in za rdečo pot skozi gozd. Pokazala mu je dolgo karto in rekla, da z zahoda piha svež veter in ponoči bo dež. Popotnik je spil vroč čaj, pojedel sir in ržen kruh z medom in prenočil v toplem domu. Zjutraj je prešel čez most, slišal ptice in žabe in hitro prišel do mestnega trga. Tam je kupil nož, knjigo in nove ure in napisal kratko sporočilo prijatelju.

#### Усилители признаков

V jezeru je plavala ščuka, v toplem južnem dežju pa je šumelo po trstju. Na trgu je kupil džem iz sliv in srečal prijatelja.

##### Цель

Сочетания šč и dž; шипящие š, ž, č; проверка диакритических знаков.

#### Ядро рассказа в Compact Unicode

<pre>Nekega pomladnega veş̌era ȩ mlad́ı popotńık z laǩḱıḿı naǩrbtńıkom pŕıšel v maȷ́ǩno vas ob reḱı. Vprašal ȩ s̨aro žensko za lesen mos̨ ı́n za rdeş̌o pot skoźı goz̨. Pokazala mu ȩ dolgo karto ı́n rekla, da z zaǩoda ṕıǩa svež veter ı́n ponoş̌ı́ bo dež. Popotńık ȩ sṕıl vroş̌ ş̌aȷ́, poȩdel śır ı́n ržen kruǩ z medom ı́n prenoş̌ı́l v toplem domu. Zu̧traȷ́ ȩ prešel ş̌ez mos̨, sĺıšal pt́ışe ı́n žabe ı́n ǩı́tro pŕıšel do mes̨nega trga. Tam ȩ kuṕıl nož, kńıgo ı́n nove ure ı́n naṕısal kratko spr̆ş̌ı́lo pŕıa̧teĺu.</pre>

#### Усилители признаков в Compact Unicode

<pre>V ȩzeru ȩ plavala šş̌uka, v toplem u̧žnem dežu̧ pa ȩ šumelo po trs̨u̧. Na trgu ȩ kuṕıl ž̧em ı́z sĺıv ı́n sreş̌al pŕıa̧teĺa.</pre>

## Исторические и искусственные языки

### ☦️Церковнославянский (Церковнославѧнскъ)

#### Стра́нникъ

Въ єди́нъ весе́нній ве́черъ ю́ный стра́нникъ съ ле́гкимъ мѣшко́мъ пріи́де въ ма́лꙋю вѣ́сь при рѣцѣ́. Вопроси́лъ ѻ́нъ ста́рꙋю женꙋ́ ѡ деревѧ́нномъ мостѣ́ и ѡ че́рмномъ пꙋтѝ чрезъ лѣсъ. Она̀ показа̀ емꙋ̀ до́лгꙋю ха́ртію и речѐ, ꙗ́кѡ ѿ за́пада дхне́тъ свѣ́жій вѣ́тръ и но́щію бꙋ́детъ до́ждь. Стра́нникъ пи́лъ го́рѧчій ча́й, ꙗ́лъ сы́ръ и ржаны́й хлѣ́бъ съ ме́домъ и пренощева̀ въ те́пломъ домꙋ̀. Ꙋ́тромъ прейдѐ мо́стъ, слы́шалъ пти́цъ и жа́бъ и бы́стрѡ дойдѐ до гра́дскагѡ то́рга. Та́мѡ кꙋпѝ но́жъ, кни́гꙋ и нѡ́выѧ часы̀ и написа̀ кра́ткꙋю епістолі́ю дрꙋ́гꙋ.

#### Усилители признаков

Въ сꙋббѡ́тꙋ ю́ный і҆ере́й чта́ше ѱалти́рь, и ѳѵміа́мъ восхожда́ше гѡрѣ̀.

###### Цель

буквы ѡ, ѳ, ѵ, ѱ; титла; старая орфография.

#### Ядро рассказа в Compact Unicode

<pre>V ȩd́ı́n v́eśénńıȷ́ v́éş̌ér ú̧nıȷ́ s̨ránńık s ĺégḱım ḿeškóm pŕıı́́d́e v máluu̧ v́éś pŕı ŕeş́é. Voprośı́l ón s̨áruu̧ žénú o d́eŕevẽ́nnom moś̨é ı́ o ş̌é́rmnom put́ı̀ ş̌ŕez ĺes. Onà pokazà ȩmù dólguu̧ ǩárt́ıu̧ ı́ ŕeş̌ѐ, á̧ko ot západa dǩńét sv́éžı́ȷ́ v́étr ı́ nóщı́u̧ búd́et dóž̨́. Stránńık ṕı́l górẽş̌ı́ȷ́ ş̌áȷ́, á̧l sı́r ı́ ržanı́ȷ́ ǩĺéb s ḿédom ı́ pŕenoщеvà v t́éplom domù. Útrom pŕeȷ́dѐ mós̨, slı́šal pt́ı́ş ı́ žáb ı́ bı́s̨ro doȷ́dѐ do grádskago tórga. Támo kuṕı̀ nóž, kńı́gu ı́ nóvıẽ ş̌ası̀ ı́ naṕısà krátkuu̧ ȩṕıs̨oĺı́u̧ drúgu.</pre>

#### Усилители признаков в Compact Unicode

<pre>V subbótu ú̧nıȷ́ ı́҆ȩŕéȷ́ ş̌tášé psalt́ı́ŕ, ı́ f́ıḿıám vosǩož̨ášé goŕè.</pre>

### 🌐 Межславянский (Medžuslovjansky)

#### Putnik

Jednogo jarnogo večera mlady putnik s lěgkim rancem prišel v malo selo u rěky. On sprosil staru ženu o drevjeny most i o črvenu cestu prez lěs. Ona pokazala jemu dĺgu kartu i rekla, že od zapada duje svěži větr i noću bude doždž. Putnik vypil teply čaj, jedl sir i žitny hleb s medom i prenočoval v teplom domu. Jutrom on perešel most, uslyšal ptice i žaby i bystro došel na gradsky trg. Tam on kupil nož, knigu i novy časovnik i napisal kratko poslanje drugu.

#### Усилители признаков

V jezeru plavala ščuka, a teply južny doždž šurčal po trstju. Na trgu on kupil džem od sliv i sretal prijatelja.

###### Цель

сочетания šč и dž; шипящие š, ž, č; проверка диакритических знаков.

#### Ядро рассказа в Compact Unicode

<pre>Ȩdnogo a̧rnogo veş̌era mladı putńık s ĺegḱım ranşem pŕıšel v malo selo u ŕekı. On sprośıl s̨aru ženu o drevȩnı mos̨ ı́ o ş̌rvenu şes̨u prez ĺes. Ona pokazala ȩmu dĺgu kartu ı́ rekla, že od zapada duȩ sv́ežı́ v́etr ı́ noş́u bude dožž̧. Putńık vıṕıl teplı ş̌aȷ́, ȩdl śır ı́ žı́tnı ǩleb s medom ı́ prenoş̌oval v teplom domu. U̧trom on perešel mos̨, uslıšal pt́ışe ı́ žabı ı́ bıs̨ro došel na gradskı trg. Tam on kuṕıl nož, kńıgu ı́ novı ş̌asovńık ı́ naṕısal kratko poslańe drugu.</pre>

#### Усилители признаков в Compact Unicode

<pre>V ȩzeru plavala šş̌uka, a teplı u̧žnı dožž̧ šurş̌al po trs̨u̧. Na trgu on kuṕıl ž̧em od sĺıv ı́ sretal pŕıa̧teĺa.</pre>

