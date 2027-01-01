"""Search titles and descriptions per guide, keyed by the Norwegian slug.
Each guide aims at one search phrase (first in the title). Titles max 60 characters, descriptions max 158.
The visible headline and lead on the page are not changed by this file."""
SEO = {
"hodelykt-vinter": dict(
  no=("Hodelykt til vinter: slik velger du riktig | Nordic Trail Gear", "Hodelykt til vinter og mørketid: batteri som tåler kulde, lysstyrke og lyskjegle, betjening med votter, vekt og passform. Dette bør du se etter."),
  en=("Winter headlamp: what to look for | Nordic Trail Gear", "Choosing a winter headlamp: batteries that cope with cold, brightness and beam, controls you can use with gloves, weight and fit.")),
"powerbank-kulde": dict(
  no=("Powerbank som tåler kulde: dette funker | Nordic Trail Gear", "Hvorfor powerbanken går tom i kulda, og hvordan du får mer strøm ut av den på vintertur. Kapasitet i mAh forklart, og hvilke modeller vi anbefaler."),
  en=("Power bank in cold weather: how to choose | Nordic Trail Gear", "A power bank delivers less in cold weather. How to choose capacity, weight and ports for a winter trip, and how to keep the battery warm.")),
"gps-klokke-tur": dict(
  no=("GPS-klokke til tur: dette bør du se etter | Nordic Trail Gear", "GPS-klokke til tur og fjell: batteritid, kart og navigasjon, satellittsystemer og betjening. Disse egenskapene betyr mest langt fra folk."),
  en=("GPS watch for hiking: what to look for | Nordic Trail Gear", "Choosing a GPS watch for hiking: battery life, maps and navigation, satellite systems and controls. The features that matter far from people.")),
"skalljakke-eller-regnjakke": dict(
  no=("Skalljakke eller regnjakke? Forskjellen | Nordic Trail Gear", "Skalljakke eller regnjakke: forskjellen forklart. Vannsøyle og pusteevne, to, to og et halvt eller tre lag, og hvordan du vedlikeholder jakka."),
  en=("Shell jacket vs rain jacket: the difference | Nordic Trail Gear", "Shell jacket vs rain jacket: the difference explained. Water column and breathability, 2, 2.5 or 3 layers, and how to care for the jacket.")),
"lag-pa-lag": dict(
  no=("Lag på lag-prinsippet: slik kler du deg | Nordic Trail Gear", "Lag på lag-prinsippet forklart: innerst, mellomlag og ytterst. Slik kler du deg til tur, og slik regulerer du varmen underveis."),
  en=("Layering for hiking: base, mid and outer | Nordic Trail Gear", "Layering for hiking explained: base layer, mid layer and outer layer. How to dress for the outdoors and adjust your warmth as you go.")),
"tursko-eller-fjellstovler": dict(
  no=("Tursko eller fjellstøvler: hva trenger du? | Nordic Trail Gear", "Tursko eller fjellstøvler? Valget avhenger av terreng og vekta på ryggen. Lave tursko, støvler, med eller uten membran, og riktig passform."),
  en=("Hiking shoes vs boots: which do you need? | Nordic Trail Gear", "Hiking shoes vs boots: the choice depends on terrain and pack weight. Low shoes, boots, with or without a membrane, and getting the fit right.")),
"velge-telt": dict(
  no=("Velge telt: tunnel eller kuppel, sesong | Nordic Trail Gear", "Slik velger du telt til nordiske forhold: sesong, tunnel eller kuppel, størrelse og vekt, og oppsett i regn. Avklar dette før du velger."),
  en=("How to choose a tent: tunnel or dome | Nordic Trail Gear", "How to choose a tent for Nordic conditions: season rating, tunnel or dome, size and weight, and pitching in rain. Settle these points first.")),
"sovepose-temperatur": dict(
  no=("Sovepose-temperatur: komfort, grense, ekstrem | Nordic Trail Gear", "Sovepose og temperatur: slik leser du komfort, grense og ekstrem. Bare én av dem bør du planlegge etter. Pluss dun eller syntetisk, og passform."),
  en=("Sleeping bag temperature ratings explained | Nordic Trail Gear", "Sleeping bag temperature ratings explained: comfort, limit and extreme. Plan around only one of them. Plus down or synthetic, and fit.")),
"liggeunderlag-r-verdi": dict(
  no=("Liggeunderlag og R-verdi: hvor mye trengs? | Nordic Trail Gear", "R-verdi på liggeunderlag forteller hvor godt det isolerer mot bakken. Hvor mye du trenger sommer og vinter, og hvilke typer underlag som finnes."),
  en=("Sleeping pad R-value: how much do you need? | Nordic Trail Gear", "The R-value of a sleeping pad tells you how well it insulates from the ground. How much you need in summer and winter, and the types of pad.")),
"kikkert-tallene-forklart": dict(
  no=("Kikkert tall forklart: hva betyr 8x42? | Nordic Trail Gear", "8x42, 10x50 eller 10x25? Første tall er forstørrelsen, andre er objektivet i mm. Slik velger du riktig kikkert til tur og jakt på 2 minutter."),
  en=("Binocular numbers explained: 8x42 vs 10x50 | Nordic Trail Gear", "What do the numbers on binoculars mean? 8x42 vs 10x50: magnification, objective size and brightness, field of view and sealing explained.")),
"snohule-i-snostorm": dict(
  no=("Grave snøhule trygt: steg for steg | Nordic Trail Gear", "Slik graver du en trygg snøhule: hvor du graver, sjekk av snødybden, kuldegrop og ventilasjon, og hvordan du holder varmen til uværet gir seg."),
  en=("How to dig a snow cave safely | Nordic Trail Gear", "How to dig a snow cave shelter safely: where to dig, checking the snow depth, the cold trap, the air hole, and how to stay warm until the storm passes.")),
"uforutsett-natt-ute": dict(
  no=("Uforutsett natt ute: slik holder du varmen | Nordic Trail Gear", "Når dagsturen blir til en uforutsett natt ute: slik klarer du deg med det du har i sekken, og dette holder deg varm til det lysner."),
  en=("Unplanned night outdoors: how to stay warm | Nordic Trail Gear", "When a day hike turns into an unplanned night outdoors: how to get through it with what is in your pack, and what keeps you warm until dawn.")),
"fjellvettreglene-forklart": dict(
  no=("Fjellvettreglene forklart: de ni reglene | Nordic Trail Gear", "Fjellvettreglene forklart, regel for regel, med film: hva de ni reglene betyr i praksis, og historien om påsken 1967 som de ble til etter."),
  en=("The Norwegian mountain code explained | Nordic Trail Gear", "The Norwegian mountain code explained rule by rule, with film: what the nine rules mean in practice, and the Easter of 1967 that led to them.")),
"pakkeliste-vintertur": dict(
  no=("Pakkeliste vintertur (DNT): alt i sekken | Nordic Trail Gear", "Pakkeliste for vintertur med film: klær, sikkerhetsutstyr, kart og kompass, mat og drikke. Dette skal alltid være med i sekken på fjellet."),
  en=("Winter hiking packing list: the gear | Nordic Trail Gear", "Winter hiking packing list with film: clothing, safety gear, map and compass, food and drink. What should always be in your pack in the mountains.")),
"julegaver-til-turfolk": dict(
  no=("Julegaver til turfolk: 8 ideer | Nordic Trail Gear", "Julegaver til turfolk fra under 300 til over 1500 kroner: ullsokker, hodelykt, termos, kokesett, powerbank og ullgenser. Dette bør du vite før du kjøper."),
  en=("Gifts for hikers: ideas at every price | Nordic Trail Gear", "Gifts for hikers from under NOK 300 to over 1,500: wool socks, headlamp, flask, stove set, power bank and wool jacket. What to know before you buy.")),
"vinter-tursko": dict(
  no=("Vinter tursko: varme, grep og passform | Nordic Trail Gear", "Vinter tursko: hvor mye isolasjon du trenger, membran og svette, grep på snø og is, og passform med tykke ullsokker. Dette bør du sjekke før du kjøper."),
  en=("Winter hiking shoes: warmth, grip, fit | Nordic Trail Gear", "Winter hiking shoes: how much insulation you need, membranes and sweat, grip on snow and ice, and fit with thick wool socks. What to check before buying.")),
"fiskevettreglene-forklart": dict(
  no=("Fiskevettreglene: 8 regler og isfiske | Nordic Trail Gear", "Fiskevettreglene forklart regel for regel, og trygt isfiske om vinteren: istykkelse, farlige steder, ispigger og hva du gjør om du går gjennom."),
  en=("Ice fishing safety and the fishing code | Nordic Trail Gear", "Ice fishing safety: how thick the ice must be, where it is weak, what gear to bring and what to do if you fall through. Plus Norway's eight fishing rules.")),
"beste-vintertursko": dict(
  no=("Tursko vinter: 6 beste til kulde og is | Nordic Trail Gear", "Tursko til vinter: vi sammenligner seks vintersko og -støvler til aktiv tur, kulde og glatt is. Dette skiller dem, med isolasjon, vekt og pigger."),
  en=("Best winter hiking shoes: cold and ice | Nordic Trail Gear", "We compare six winter hiking shoes and boots for active trips, hard cold and icy trails: what sets them apart, with insulation, weight and studs.")),
"ullundertoy-forklart": dict(
  no=("Ullundertøy: hvilken tykkelse? g/m² | Nordic Trail Gear", "Ullundertøy forklart: hva g/m² betyr, hvorfor merino ikke klør, ren ull eller blanding med polyamid, netting, passform og hvordan du vasker ull riktig."),
  en=("Wool base layers: weight, merino, care | Nordic Trail Gear", "Wool base layers explained: what g/m² means, why merino does not itch, pure wool or nylon blends, mesh, fit, and how to wash wool the right way.")),
"isfiskeutstyr-nybegynnere": dict(
  no=('Isfiskeutstyr for nybegynnere: 5 valg | Nordic Trail Gear', 'Isfiskeutstyr for nybegynnere: vi sammenligner isbor, pimpelsett, balansepilk, isøse og ispigger. Hvilken borstørrelse du trenger, og hva du bør kjøpe først.'),
  en=('Ice fishing gear for beginners: 5 picks | Nordic Trail Gear', 'Ice fishing gear for beginners: we compare augers, jigging sets, balance jigs, ice scoops and ice picks. Which auger size you need, and what to buy first.')),
"dunjakke-forklart": dict(
  no=("Dunjakke: fyllkraft, fyllvekt og vask | Nordic Trail Gear", "Dunjakke forklart: hva fyllkraft (cuin) betyr, hvorfor fyllvekten avgjør varmen, 90/10 eller 80/20, dun eller syntetisk i fukt, og hvordan du vasker dun."),
  en=("Down fill power explained: 600 vs 800 | Nordic Trail Gear", "Down fill power explained: what 600, 700 and 800 cuin mean, why fill weight decides warmth, 90/10 vs 80/20, down vs synthetic and how to wash down.")),
"beste-ullundertoy-vinter": dict(
  no=('Beste ullundertøy til vinter: 6 valg | Nordic Trail Gear', 'Beste ullundertøy til vinter: vi sammenligner seks trøyer og longs i merino og ullfrotté, tynne til aktive turer og tykke til isfiske og stillesitting.'),
  en=('Best wool base layers for winter, by weight | Nordic Trail Gear', 'Best wool base layers for winter: which weight you need (150, 250 or 400 g/m²) and six merino and wool-terry picks, from active trips to ice fishing.')),
"hvor-tykk-ma-isen-vaere": dict(
  no=("Hvor tykk må isen være? Tall og istyper | Nordic Trail Gear", "Hvor tykk må isen være? Minst 10 cm stålis for én person, mer for grupper og snøscooter. Slik skiller du stålis, sørpeis og våris, og slik måler du isen."),
  en=("How thick must ice be to walk on? | Nordic Trail Gear", "How thick must ice be? At least 10 cm of black ice for one person, more for groups and snowmobiles. Black, slush and spring ice, and how to measure it.")),
"kjekt-a-ha-pa-hytta-vinter": dict(
  no=('Kjekt å ha på hytta i vinter: 6 valg | Nordic Trail Gear', 'Kjekt å ha på hytta i vinter: vi sammenligner lanterne, kløyvøks, lommesag, snøspade og hyttetøfler, og forklarer brannvern og tørr ved.'),
  en=('Winter cabin essentials: 6 picks | Nordic Trail Gear', 'Winter cabin essentials: we compare a lantern, splitting axe, pocket saw, snow shovel and cabin booties, and explain fire safety and dry firewood.')),
"votter-eller-hansker": dict(
  no=("Votter eller hansker: hva er varmest? | Nordic Trail Gear", "Votter eller hansker? Votter er varmest, hansker gir grep. Slik kler du hendene i lag, velger etter tur, finner riktig passform og holder fingrene varme."),
  en=("Mittens or gloves: which is warmer? | Nordic Trail Gear", "Mittens or gloves? Mittens are warmer, gloves give grip. How to layer your hands, choose by activity, get the fit right and keep your fingers warm.")),
"beste-dunjakke-tur": dict(
  no=("Beste dunjakke til tur: 6 valg | Nordic Trail Gear", "Beste dunjakke til tur: vi sammenligner seks dunjakker til herre og dame, fra lette pausejakker på 338 g til varme jakker for kulde og fuktig vær."),
  en=("Best down jackets for hiking: 6 picks | Nordic Trail Gear", "Best down jackets for hiking: we compare six men's and women's down jackets, from light 338 g break jackets to warm ones for hard cold and damp weather.")),
"brenner-i-kulda": dict(
  no=("Brenner i kulda: gass eller bensin? | Nordic Trail Gear", "Hvorfor gassbrenneren svikter i kulda, hva vintergass og flytende gass gjør, når bensin er best, og hvordan du lager mat trygt uten kullos i telt og snøhule."),
  en=("Camping stove in the cold: gas or fuel? | Nordic Trail Gear", "Why gas stoves struggle in the cold, what winter gas and liquid feed do, when a liquid-fuel stove is best, and how to cook safely without carbon monoxide.")),
"beste-vintersko-dame": dict(
  no=("Beste vintersko til dame: 6 valg | Nordic Trail Gear", "Beste vintersko til dame: vi sammenligner seks vintersko og -støvler, fra en lett sko på 310 g til filtstøvel for -35 °C og piggsko for is."),
  en=("Best winter shoes for women: 6 picks | Nordic Trail Gear", "Best winter shoes for women: we compare six winter shoes and boots, from a light 310 g shoe to a felt boot rated to -35 °C and studded shoes for ice.")),
"pakkeliste-skiferie": dict(
  no=("Pakkeliste skiferie med barn og alpint | Nordic Trail Gear", "Pakkeliste til skiferie i bakken og på hytta: klær til heis og barnebakke, hjelm, skibriller og sol, helsetrygdkort og forsikring. Dette bør med."),
  en=("Ski holiday packing list for families | Nordic Trail Gear", "Ski holiday packing list for the slopes and the cabin: clothes for lifts and ski school, helmet, goggles and sun, health card and insurance.")),
"beste-turdingser": dict(
  no=("Beste turdingser til vinteren: 6 valg | Nordic Trail Gear", "Beste turdingser til vinterturen: vi sammenligner hodelykter på 1 500 lumen, powerbanker på 10 000 og 20 000 mAh, solcellepanel og en GPS-klokke på 60 g."),
  en=("Best hiking gadgets for winter: 6 picks | Nordic Trail Gear", "Best hiking gadgets for winter: we compare 1,500-lumen headlamps, 10,000 and 20,000 mAh power banks, a solar panel and a 60 g GPS watch.")),
"pakkeliste-topptur-ski": dict(
  no=("Pakkeliste topptur ski: alt i sekken | Nordic Trail Gear", "Pakkeliste for topptur på ski: ski, feller og støvler, skredsøker, spade og søkestang, klær i lag, førstehjelp og nødutstyr. Sjekk Varsom før du drar."),
  en=("Ski touring packing list: what to bring | Nordic Trail Gear", "Ski touring packing list: skis, skins and boots, transceiver, shovel and probe, layered clothing, first aid and emergency gear. Check the forecast first.")),
"beste-votter-vinter": dict(
  no=("Beste votter til vinteren: 5 valg | Nordic Trail Gear", "Beste votter til vinteren: vi sammenligner fem votter, fra en ullvott uten fôr til skinnvotter med 170 g isolasjon for -26 °C, til ski, kulde og hverdag."),
  en=("Best winter mittens: 5 picks | Nordic Trail Gear", "Best winter mittens: we compare five mittens, from an unlined wool mitten to leather mitts with 170 g of insulation rated to -26 °C, for skiing and cold days.")),
"klaer-fjelltur-vinter": dict(
  no=("Fjelltur klær vinter: fra topp til tå | Nordic Trail Gear", "Fjelltur om vinteren: hva du har på deg, fra ullundertøy og mellomlag til vindtett anorakk, lue, votter og sokker. Og hvorfor bomull gjør deg kald."),
  en=("What to wear winter hiking: head to toe | Nordic Trail Gear", "What to wear on a winter mountain hike: wool base layers, mid layers, a windproof anorak, hat, mittens and socks. And why cotton makes you cold.")),
"beste-turstovler": dict(
  no=("Beste turstøvler: 5 valg til fjellet | Nordic Trail Gear", "Beste turstøvler: vi sammenligner fem støvler, fra en lett støvel på 440 g til skinnstøvler med Vibram-såle og en gummistøvel uten membran for våt myr."),
  en=("Best hiking boots: 5 picks | Nordic Trail Gear", "Best hiking boots: we compare five boots, from a light 440 g boot to leather boots with Vibram soles and a rubber-and-leather boot for wet bogs.")),
"frostskader-pa-tur": dict(
  no=("Frostskader på tur: slik unngår du dem | Nordic Trail Gear", "Slik unngår du frostskader på vintertur: tidlige tegn, hva som øker risikoen, vaner med klær og pauser, og førstehjelpen helsemyndighetene beskriver."),
  en=("Frostbite on the trail: how to avoid it | Nordic Trail Gear", "How to prevent frostbite on winter hikes: early signs, what raises the risk, habits with clothing and breaks, and the first aid health authorities describe.")),
"beste-brenner-vintertur": dict(
  no=("Beste brenner til vintertur: 5 brennere | Nordic Trail Gear", "Beste brenner til vintertur: multifuel med pumpe for sterk kulde, gassbrenner med slange til dagsturen. Effekt, vekt og koketid for fem brennere."),
  en=("Best stove for winter camping: 5 stoves | Nordic Trail Gear", "Best stove for winter camping: multi-fuel with a pump for deep cold, a remote-canister gas stove for day trips. Output, weight and boil time for five stoves.")),
"fjellski-eller-turski": dict(
  no=("Fjellski eller turski: slik velger du | Nordic Trail Gear", "Fjellski eller turski? Slik velger du etter hvor du går: bredde, innsving, stålkant, feste, spenn og lengde, og hvilken sko og binding som passer."),
  en=("Mountain or touring skis: how to choose | Nordic Trail Gear", "Mountain skis or light touring skis? How to choose by where you ski: width, sidecut, steel edges, grip, camber and length, plus the right boots and bindings.")),
"beste-liggeunderlag-vinter": dict(
  no=("R-verdi liggeunderlag: beste til vinter | Nordic Trail Gear", "R-verdi og liggeunderlag til vinter: fem underlag fra R 2 til 9,7 sammenlignet, hvor mye du trenger på snø, og hvorfor skum under madrassen lønner seg."),
  en=("Best sleeping pad for winter: 5 compared | Nordic Trail Gear", "Best sleeping pad for winter: five pads from R 2 to 9.7 compared, how much R-value you need on snow, and why a foam pad under your air mat pays off.")),
"pakkeliste-telttur-vinter": dict(
  no=("Telttur pakkeliste for vinteren | Nordic Trail Gear", "Telttur pakkeliste for vinteren: snøplugger og spade, to liggeunderlag, sovepose, brenner og drivstoff til snøsmelting, og vanene som gir en varm natt."),
  en=("Winter camping packing list | Nordic Trail Gear", "Winter camping packing list: snow stakes and a shovel, two sleeping pads, a warm bag, a stove and fuel for melting snow, and the habits that keep you warm.")),
"beste-sovepose-vinter": dict(
  no=("Beste sovepose til vinter: 4 poser | Nordic Trail Gear", "Beste sovepose til vinter: fire poser fra -10 til -17 °C komfort sammenlignet, dun mot syntetisk, en modell for kvinner, og hvor stor margin du trenger."),
  en=("Best sleeping bag for winter: 4 bags | Nordic Trail Gear", "Best sleeping bag for winter: four bags from -10 to -17 °C comfort compared, down vs synthetic, a model for women, and how much margin you need.")),
"pakkeliste-jakt": dict(
  no=("Pakkeliste jakt: dette skal i jaktsekken | Nordic Trail Gear", "Pakkeliste til jakt: jegeravgiftskort og jaktkort, klær i lag, kart, hodelykt og førstehjelp, kniv til vilthåndtering og utstyret hunden trenger."),
  en=("Hunting packing list: what to bring | Nordic Trail Gear", "Hunting packing list: hunting fee card and permit, layered clothing, map, headlamp and first aid, a knife for game care and the gear your dog needs.")),
"beste-brodder": dict(
  no=("Beste brodder til by, sti og tur | Nordic Trail Gear", "Vi sammenligner brodder til fortau, isete stier og vintertur: piggenes lengde og antall, størrelse og når du trenger stegjern i stedet."),
  en=("Best ice cleats for town and trail | Nordic Trail Gear", "We compare ice cleats for pavements, icy trails and winter hikes: spike length and number, sizing and when you need crampons instead."),
  ),
}
