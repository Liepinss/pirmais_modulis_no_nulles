# Rezultātu interpretācija

## Kas ir šie dati un no kurienes tie nāk?

Šī ir Auto MPG datu kopa par automašīnām un to degvielas efektivitāti jūdzēs uz galonu (MPG). Tajā ir 398 ieraksti un 9 kolonnas: MPG, dzinēja un auto parametri, izcelsmes reģions un automašīnas nosaukums. UCI Machine Learning Repository ierakstā norādīts, ka dati balstīti uz StatLib datu kopu un sākotnēji izmantoti MPG prognozēšanai.

## Kas ar datiem bija nepareizi un ko es ar tiem izdarīju?

`01_tirisana.py` nolasīja 398 datu rindas. Tīrīšanas laikā netika izmesta neviena rinda:

| Iemesls | Izmestās rindas |
|---|---:|
| Tukša rinda | 0 |
| Nepareizs lauku skaits | 0 |
| Dublikāts | 0 |
| Trūkst prognozējamā MPG | 0 |
| **Izmestās kopā** | **0** |
| **Palika** | **398** |

Sešās rindās trūka `horsepower` vērtības; tās bija tukšas, nevis skaitliski derīgs mērījums. Aizpildīju šīs sešas vērtības ar kolonnas mediānu **93,5**, lai nezaudētu pārējās pilnīgās šo automašīnu pazīmes. CSV struktūrai nebija jālabo atdalītāji vai decimālzīmes, un avota fails netika mainīts. Automašīnas nosaukums palika tīrajā CSV, bet modelī netika izmantots, jo tas ir identifikators, nevis vispārīga skaitliska pazīme.

## Ko modelis prognozē un cik labi?

`02_modelis.py` klasificē, vai automašīnas degvielas efektivitāte ir **vismaz 23 MPG**. Šī robeža izvēlēta, jo 23 MPG ir šīs datu kopas mediāna; tā ir mācību uzdevuma robeža, nevis oficiāls transporta standarts. Modelis ir `RandomForestClassifier`; sešas skaitliskās pazīmes tiek dalītas nejaušā, stratificētā treniņa un testa kopā ar fiksētu nejaušības sākumvērtību.

| Pārbaude | Precizitāte |
|---|---:|
| Nejaušā meža modelis | **0,963 (96,3%; 77 no 80)** |
| Bāzes līnija — vienmēr prognozē treniņkopas vairākuma klasi | **0,500 (50,0%; 40 no 80)** |

Modelis šajā testa dalījumā bāzes līniju pārspēja par **46,3 procentpunktiem**, kas ir liela un praktiski pamanāma atšķirība šajā testa kopā. Tomēr 80 testa ieraksti ir neliels paraugs no vēsturiskas datu kopas; šis rezultāts negarantē tādu pašu precizitāti citiem automašīnu modeļiem vai mūsdienās.

## Kuras divas kolonnas bija svarīgākās, un vai tas ir loģiski?

1. `displacement` — **0,299**
2. `cylinders` — **0,236**

Tas ir loģiski: dzinēja tilpums un cilindru skaits ir saistīti ar dzinēja izmēru un degvielas patēriņu, tāpēc tie palīdz atšķirt augstāku un zemāku MPG. Pazīmju svarīgums rāda, ko šis modelis izmantoja prognozēm, nevis pierāda cēloņsakarību.

## Viena konkrēta kļūdaina prognoze

`tirs.csv` 121. datu rindā (ieskaitot galvenes rindu) ir 1973. gada Audi 100LS. Faktiskais patēriņa rādītājs ir **20 MPG**, tātad zem izvēlētās 23 MPG robežas, bet modelis paredzēja augstākas efektivitātes klasi. Modelis šai kļūdainajai klasei piešķīra aptuveni **82%** varbūtību.

| MPG | Cilindri | Tilpums | Zirgspēki | Svars | Paātrinājums | Modeļa gads | Izcelsme | Automašīna | Faktiskā klase | Prognoze |
|---:|---:|---:|---:|---:|---:|---:|---|---|---|---|
| 20 | 4 | 114 | 91 | 2582 | 14 | 73 | Europe | audi 100ls | Zem 23 MPG | Vismaz 23 MPG |

Iespējams, četru cilindru dzinējs un salīdzinoši neliels tilpums līdzinājās treniņa automašīnām ar labāku MPG, un modelis šo līdzību novērtēja vairāk nekā citus parametrus. Tas ir viens no kļūdu veidiem, ko kopējā testa precizitāte neparāda.

## Ko ar šo modeli nedrīkst darīt?

Šo modeli nedrīkst izmantot, lai mūsdienās pircējam garantētu konkrēta auto reālo degvielas patēriņu vai izmaksas. Dati attiecas uz 1970.–1982. gada automašīnām, un modelis prognozē tikai vēsturiskas kopas augstāka vai zemāka MPG klasi; tajā nav informācijas par mūsdienu auto, braukšanas apstākļiem vai individuālu vadītāja patēriņu.

## Pašvērtējums

Man izdevās apstrādāt sešas trūkstošās `horsepower` vērtības, nezaudējot nevienu datu rindu. Neizdevās panākt, lai modelis pareizi klasificētu katru testa automašīnu, un viens testa dalījums nedod pārliecību par rezultātu citos datos. Nākamreiz pārbaudītu modeli vairākos dalījumos un atsevišķi vērtētu, kā tas darbojas dažādu modeļa gadu automašīnām.

## Mākslīgā intelekta izmantošana

Šī darba izstrādē izmantoju mākslīgā intelekta palīdzību, lai sagatavotu un rediģētu projekta dokumentāciju (`README.md`, `AVOTS.txt` un šo rezultātu aprakstu). Ar mākslīgā intelekta palīdzību pārbaudīju skriptu sintaksi un izpildīju tos, lai pārliecinātos, ka tie darbojas; datu avotu un iegūtos rezultātus pārbaudīju pret projekta failiem.
