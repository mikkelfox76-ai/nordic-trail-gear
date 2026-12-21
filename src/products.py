"""Product cards with affiliate links, shown under a guide.
SHOPS: one entry per shop. "link" is the network's deeplink template with {url} (URL-encoded product address)
and {sub} (guide slug + language, so sales can be traced per guide). A shop with an empty "link" is skipped.
"langs" lists the site languages the shop may be shown on. Tradeinn is not VOEC-registered, so Norwegian
buyers pay VAT, possible duty and a clearance fee on arrival: Tradeinn shops are shown on /en/ only.
PRODUCTS: Norwegian guide slug -> list of P(...) entries: shop, path, name, description, optional review/note and source.
Texts summarise reviews in our own words; we compare, we do not test ourselves."""
from urllib.parse import quote
from html import escape

# Daisycon deeplinks (Material -> Deeplinks, media 450174). Tradeinn's "dl" is the path after www.tradeinn.com/,
# so {url} is the URL-encoded path. Each Tradeinn shop is its own Daisycon campaign (si) with its own link id (li).
TRADEINN = "https://partners.tradeinn.com/c/?si={si}&li={li}&wi=450174&ws={{sub}}&dl={{url}}"

# Awin deeplinks (publisher 3160360): clickref = guide slug + language, so sales show per guide in Awin.
AWIN = "https://www.awin1.com/cread.php?awinmid={mid}&awinaffid=3160360&clickref={{sub}}&ued={{url}}"

SHOPS = {
    "trekkinn": dict(name="Trekkinn", link=TRADEINN.format(si=20618, li=1874240), langs=["en"], strip="https://www.tradeinn.com/"),
    "techinn": dict(name="Techinn", link=TRADEINN.format(si=20616, li=1874238), langs=["en"], strip="https://www.tradeinn.com/"),
    # Awin shops: {url} = the full product URL, URL-encoded. Add a shop here only when it shows as "Joined" in Awin.
    "outnorth": dict(name="Outnorth", link=AWIN.format(mid=18620), langs=["no"]),
    "db": dict(name="Db", link=AWIN.format(mid=109844), langs=["no"]),
}

# Products shown only in the shop (not under a guide): key -> heading per language. Their clickref is "<key>-<lang>".
SHOP_ONLY = {"sekker": {"no": "Sekker og bagger", "en": "Backpacks and bags"},
             "nodutstyr": {"no": "Sikkerhet og nødutstyr", "en": "Safety and emergency gear"}}

T = "https://www.tradeinn.com/trekkinn/en/"
E = "https://www.tradeinn.com/techinn/en/"
OGL = "https://www.outdoorgearlab.com/reviews/"

def P(shop, path, name, desc, say=None, src=None, img=None, price=None, checked=None, pick=None, spec=None):
    """say: ("review", text) for what an independent reviewer found, ("buyers", text) for what customer reviews say,
    ("note", text) for a fact worth knowing.
    src: (site name, url) for a review. Text is our own summary, never a quote."""
    """Tradeinn shops: path = slug/id (url and image built automatically). Other shops: path = the full product URL,
    img = the product image URL from the shop's product feed (only if the programme allows feed images), price = a
    display string such as "1 299 kr", checked = the date the price was checked ("2026-11-24"). Prices older than
    14 days are hidden automatically, so a stale price never shows."""
    """Buying guides: pick = a short label per language, e.g. {"no": "Best i kulda", "en": "Best in the cold"}, and
    spec = the key figure per language, e.g. {"no": "350 lumen, 94 g", "en": "350 lumens, 94 g"}. Products with a pick
    are listed in a comparison table near the top of the guide ("Våre valg"), in the order they appear here."""
    url = path if path.startswith("http") else (T if shop == "trekkinn" else E) + path + "/p"
    return dict(shop=shop, url=url, name=name, desc=desc, say=say, src=src, img=img, price=price, checked=checked, pick=pick, spec=spec)

DBJ = "https://dbjourney.com/en-no/products/"
B = "https://www.outnorth.com/no/herre/herresko/hverdagssko-herre/hverdagstursko-herre/forede-tursko-herre/"
F = "https://www.fjellsport.no/assets/blobs/"
DBI = "https://dbjourney.com/cdn/shop/files/"

PRODUCTS = {
    "sekker": [
        P("db", DBJ + "backcountry-backpack-25l-white-noise", "Db Backcountry Backpack 25L",
          "Toppturssekk på 25 liter og 1,35 kg, med feste for ski eller brett, isøks og hjelm, og eget rom for skredutstyr.",
          ("note", "Laget av resirkulert nylon. Produsenten oppgir ikke at sekken er vanntett, så ha viktige ting i en tørrsekk."),
          img=DBI + "Backcountry_Backpack_25L_White_Noise_1000181014401_1.png?width=600", price="1 999 kr", checked="2026-11-26"),
        P("db", DBJ + "hugger-backpack-30l-black-out", "Db Hugger Backpack 30L",
          "Sekk på 30 liter og 1,23 kg til reise og hverdag, med polstret rom for PC opptil 16 tommer. Passer som håndbagasje.",
          ("note", "Tåler lett regn ifølge produsenten, men er ikke helt vanntett. Mer reisesekk enn tursekk."),
          img=DBI + "Hugger_30L_Black_Out_New_Image_11.png?width=600", price="2 299 kr", checked="2026-11-26"),
        P("db", DBJ + "ramverk-backpack-21l-black-out", "Db Ramverk Backpack 21L",
          "Kompakt sekk på 21 liter og 1,08 kg med polstret PC-rom som åpnes fra ryggsiden.",
          ("note", "Til pendling og dagsturer i byen heller enn i fjellet."),
          img=DBI + "Ramverk_Backpack_21L_Black_Out_1.png?width=600", price="2 199 kr", checked="2026-11-26"),
    ],
    "powerbank-kulde": [
        P("techinn", "anker-a1388g11-power-bank-10000mah/141770458", "Anker Power Bank 10,000 mAh (22.5 W)",
          "USB-C and USB-A ports, 22.5 W output and about 250 g. Enough for roughly two phone charges.",
          ("buyers", "Rated 4.7 of 5 by more than 300 buyers at Best Buy, mostly for its size and reliability. A few found it charges a little slower than a 20 W wall charger. Keep it inside your jacket in the cold."),
          ("Best Buy", "https://www.bestbuy.com/site/reviews/anker-power-bank-10000mah-22-5w-black/6587879"),
          pick={'en': 'Lightest'}, spec={'en': '10,000 mAh, 22.5 W'}),
        P("techinn", "samsung-eb-p3401xue-10000mah-25w-power-bank/143661434", "Samsung 10,000 mAh 25 W",
          "Two USB-C ports with 25 W fast charging when one device is connected. A good match for phones that support Samsung Super Fast Charging.",
          ("review", "Australian consumer group CHOICE recommended the previous version (P3400) with a 75% score, citing very good capacity and a recharge time of about two hours. Fast charging only applies with one device connected."),
          ("CHOICE", "https://www.choice.com.au/products/electronics-and-technology/phones/mobile-phones/samsung-10000mah-battery-pack-p3400"),
          pick={'en': 'Fastest phone charging'}, spec={'en': '25 W, two USB-C'}),
        P("outnorth", "https://www.outnorth.com/no/varemerker/biolite/biolite-charge-80-pd-grey-orange", "BioLite Charge 80 PD",
          "Powerbank på 20 000 mAh med USB-C PD og to USB-A-utganger. Nok til flere mobilladinger på en lang tur.",
          ("review", "T3 ga den sin anbefaling for robust bygg, stor kapasitet og at alle tre utgangene kan brukes samtidig. Minus for høy pris og at lampene bare viser fire nivåer, ikke prosent."),
          ("T3", "https://www.t3.com/reviews/biolite-charge-pd-80-portable-power-bank-review"),
          img="https://www.outnorth.com/assets/blobs/biolite-charge-80-pd-grey-orange-89ec71131d.jpeg", price="999 kr", checked="2026-12-21",
          pick={'no': 'Mest robust'}, spec={'no': '20 000 mAh, 3 utganger'}),
        P("outnorth", "https://www.outnorth.com/no/turutstyr/elektronikk/ladere-batterier/powerbanks-ladere/aqiila-powerbird-b20-svart-P479-5301", "Aqiila Powerbird B20+",
          "Powerbank på 20 000 mAh og 407 g med skjerm som viser gjenværende strøm, to USB-C og én USB-A, opptil 65 W, nok til mange bærbare PC-er.",
          ("note", "Skjermen gjør det lettere å se hvor mye kulda har tappet. Ha den i en innerlomme eller i soveposen om natten."),
          img="https://www.fjellsport.no/assets/blobs/powerbird-b20-4-1-8d4ddefb0b.jpeg",
          pick={'no': 'Kraftigst lading'}, spec={'no': '20 000 mAh, 65 W, skjerm'}),
        P("outnorth", "https://www.outnorth.com/no/turutstyr/elektronikk/ladere-batterier/powerbanks-ladere/urberg-solar-panel-28w-black", "Urberg Solar Panel 28W",
          "Sammenleggbart solcellepanel med fire paneler, to USB-utganger og en liten skjerm som viser hvor mye strøm det leverer. Kan festes på sekken med maljer.",
          ("note", "Lav vintersol gir lite strøm. Bruk panelet til å fylle opp en powerbank på lange turer heller enn å lade telefonen direkte."),
          img=F + "urberg-solar-panel-28w-black-3a4b7eaf36.jpeg", checked="2026-12-14"),
    ],
    "skalljakke-eller-regnjakke": [
        P("trekkinn", "columbia-pouring-adventure--iii-jacket/140985428", "Columbia Pouring Adventure III",
          "Light, packable rain jacket with Columbia's Omni-Tech waterproof and breathable membrane.",
          ("buyers", "Trekkinn buyers say it keeps the rain out, but one reports heavy condensation inside on active walks. Best for summer hikes and everyday use rather than as a full mountain shell."),
          ("Trekkinn reviews", "https://www.tradeinn.com/trekkinn/en/columbia-pouring-adventure--iii-jacket/140985425/p")),
        P("trekkinn", "columbia-watertight--ii-jacket/140983790", "Columbia Watertight II",
          "Simple, packable rain jacket at a low price, with a hood and zipped hand pockets.",
          ("review", "OutdoorGearLab found it one of the cheapest jackets in its test, with fair rain protection for the money and good use as a windbreaker."),
          ("OutdoorGearLab", OGL + "clothing-mens/rain-jacket/columbia-watertight-ii")),
        P("outnorth", "https://www.outnorth.com/no/varemerker/bergans/bergans-essentials-2-5l-shell-jacket-men-black-FS662890", "Bergans Essentials 2.5L Shell Jacket",
          "Lett og pakkbar 2,5-lags skalljakke med Bergans' egen membran og PFAS-fri impregnering. God til fotturer og hverdag.",
          ("note", "2,5-lags jakker er lettere og billigere enn 3-lags, men tåler mindre slitasje fra tung sekk og klatring over tid."),
          img="https://www.outnorth.com/assets/blobs/images2-shell2-5-0912226ade.png"),
        P("outnorth", "https://www.outnorth.com/no/varemerker/urberg/urberg-3l-shell-jacket-men-mediterranea-FS552541", "Urberg 3L Shell Jacket",
          "Tre-lags skalljakke med stretch, vanntette glidelåser og ventilasjon under armene. Til fjellturer i vind og regn.",
          ("note", "Urberg er Outnorth og Fjellsports eget merke. En 3-lags jakke er mer slitesterk enn en 2,5-lags, men gjerne litt stivere og mer støyende."),
          img="https://www.outnorth.com/assets/blobs/pl11958-pc559-urberg-3l-shell-jacket-men-mediterranea-main-6c9128a967.jpeg"),
    ],
    "lag-pa-lag": [
        P("trekkinn", "icebreaker-260-tech-merino-long-sleeve-base-layer/136879912", "Icebreaker 260 Tech merino top",
          "Midweight base layer in 100% merino wool for cold days. Icebreaker now sells the same top as 260 Oasis.",
          ("review", "OutdoorGearLab rated the 260 Tech as very warm, with merino's typical ability to regulate temperature."),
          ("OutdoorGearLab", OGL + "clothing-womens/base-layer-womens/icebreaker-tech-260-womens")),
        P("trekkinn", "icebreaker-200-oasis-merino-long-sleeve-base-layer/136879888", "Icebreaker 200 Oasis merino top",
          "Lighter 100% merino layer for active days, from spring to autumn and under a fleece in winter.",
          ("review", "Advnture called it a high-performing top for all seasons and activities, though not a cheap one."),
          ("Advnture", "https://www.advnture.com/reviews/icebreaker-200-oasis-long-sleeve-crewe-thermal-top")),
        P("trekkinn", "icebreaker-260-tech-merino-base-layer-pants/136879924", "Icebreaker 260 Tech merino leggings",
          "The matching 260 bottom layer for winter trips and cold nights in the tent.",
          ("review", "Packstack's review rates them as genuinely warm, soft rather than itchy and good at resisting odour on multi-day trips. Some owners report snags and wear after a few months."),
          ("Packstack", "https://www.packstack.io/reviews/clothing/icebreaker-merino-260-tech-thermal-leggings")),
        P("outnorth", "https://www.outnorth.com/no/varemerker/icebreaker/icebreaker-mens-200-oasis-ls-crewe-black", "Icebreaker 200 Oasis LS Crewe",
          "Ullundertrøye i 100 % merino på 200 g/m², med flate sømmer. Et lett innerste lag til aktive turer hele året.",
          ("review", "Advnture kalte den en svært god trøye til alle årstider og aktiviteter, men påpekte at den ikke er billig."),
          ("Advnture", "https://www.advnture.com/reviews/icebreaker-200-oasis-long-sleeve-crewe-thermal-top"),
          img="https://www.outnorth.com/assets/blobs/icebreaker-men-s-200-oasis-longsleeve-crewe-black-22f235935b.jpeg"),
        P("outnorth", "https://www.outnorth.com/no/varemerker/icebreaker/icebreaker-mens-260-tech-leggings-black-monsoon", "Icebreaker 260 Tech Leggings",
          "Tykkere ullongs i 100 % merino, varm nok som innerste lag på vinterturer og kalde netter i teltet.",
          ("review", "Packstack fant dem varme, myke og flinke til å holde lukt borte på flerdagsturer. Noen eiere melder om lo og slitasje etter noen måneder."),
          ("Packstack", "https://www.packstack.io/reviews/clothing/icebreaker-merino-260-tech-thermal-leggings"),
          img="https://www.outnorth.com/assets/blobs/icebreaker-men-s-merino-260-tech-thermal-leggings-black-00e888327c.jpeg"),
    ],
    "tursko-eller-fjellstovler": [
        P("trekkinn", "salomon-quest-5-gore-tex--hiking-boots/142751824", "Salomon Quest 5 GTX",
          "High, supportive Gore-Tex boot for heavy packs, scree and rough terrain.",
          ("review", "OutdoorGearLab ranked it third of 18 hiking boots for its ankle support. RunRepeat's lab test found it heavier than average and not very breathable."),
          ("OutdoorGearLab", OGL + "shoes-and-boots/hiking-boots-men/salomon-quest-5-gore-tex"),
          pick={'en': 'Most support'}, spec={'en': 'High boot, about 585 g'}),
        P("trekkinn", "salomon-x-ultra-360-mid-gore-tex--hiking-boots/140536746", "Salomon X Ultra 360 Mid GTX",
          "Lighter mid-height Gore-Tex boot for day hikes and mixed terrain.",
          ("review", "Men's Fitness tested it on mud, rock and wet trails and was impressed by how light it feels."),
          ("Men's Fitness", "https://mensfitness.co.uk/review/salomon-x-ultra-360-mid-gore-tex/"),
          pick={'en': 'Light and agile'}, spec={'en': 'Mid-height, about 395 g'}),
        P("trekkinn", "merrell-moab-3-mid-gore-tex--hiking-boots/139599810", "Merrell Moab 3 Mid GTX",
          "Popular all-round boot with a Vibram sole and Gore-Tex membrane.",
          ("review", "Advnture praised its comfort straight out of the box and roomy toe box. RunRepeat rated the toe-box durability as only average."),
          ("Advnture", "https://www.advnture.com/reviews/merrell-moab-3-mid-gtx"),
          pick={'en': 'Comfy from day one'}, spec={'en': 'Vibram sole, about 490 g'}),
        P("outnorth", "https://www.outnorth.com/no/varemerker/salomon/salomon-quest-5-gore-tex-black-deep-lichen-green-black-FS661076", "Salomon Quest 5 GTX",
          "Høy fjellstøvel med Gore-Tex og stivt chassis som gir sidestøtte med tung sekk og i ulendt terreng.",
          ("review", "OutdoorGearLab rangerte den som nummer tre av 18 turstøvler, særlig for ankelstøtten. RunRepeat målte den som tyngre enn snittet og lite pustende."),
          ("OutdoorGearLab", OGL + "shoes-and-boots/hiking-boots-men/salomon-quest-5-gore-tex"),
          img="https://www.outnorth.com/assets/blobs/png-2000px-max-72dpi-94817e6990.jpeg",
          pick={'no': 'Mest støtte'}, spec={'no': 'Høy støvel, ca. 585 g'}),
        P("outnorth", "https://www.outnorth.com/no/herre/herresko/friluftssko-turstovler-herre/fjell-tursko-herre/salomon-x-ultra-5-mid-gore-tex-black-asphalt-castlerock-FS590485", "Salomon X Ultra 5 Mid GTX",
          "Middels høy tursko med Gore-Tex og rundt 440 g per sko. Lettere og smidigere enn en fjellstøvel, men med mer støtte enn en lav sko.",
          ("review", "Advnture fant den lett og med godt grep i teknisk terreng, men mente snøringen og komforten kunne vært bedre. T3 likte den på lange turer, men syntes grepet var svakere i gjørme."),
          ("Advnture", "https://www.advnture.com/hiking/boots/salomon-x-ultra-5-mid-gtx-hiking-boots-review-light-and-grippy-for-technical-trails-but-a-few-edits-are-needed-to-improve-lacing-and-comfort"),
          img="https://www.fjellsport.no/assets/blobs/l47754200-0-gho-x-ultra-5-mid-gtxblack-asphalt-castlerock-8638cdc840.jpeg", price="1 395 kr", checked="2026-12-21",
          pick={'no': 'Lettest'}, spec={'no': 'Ca. 440 g per sko'}),
    ],
    "velge-telt": [
        P("trekkinn", "salewa-litetrek-iii-tent/136362634", "Salewa Litetrek III",
          "Freestanding three-person tent with one entrance and a vestibule for gear or cooking. Fly 3,000 mm, floor 5,000 mm, around 2.6–3 kg.",
          ("buyers", "A UKClimbing forum user who spent a month in Patagonia with it found it quick to pitch and dry in strong storms, but colder and more wind-buffeted than four-season tents in the mountains."),
          ("UKClimbing forum", "https://www.ukclimbing.com/forums/gear/salewa_litetrek_tent_advice-701779")),
        P("trekkinn", "salewa-denali-ii-tent/136362637", "Salewa Denali II",
          "Two-person, three-season dome with two entrances and two vestibules. About 2.4 kg.",
          ("review", "We Are Explorers found it robust and roomy, but at the heavier end for a two-person tent."),
          ("We Are Explorers", "https://weareexplorers.co/salewa-denali-ii-tent/")),
        P("trekkinn", "salewa-latitude-ii-tent/136473591", "Salewa Latitude II",
          "Light two-person dome that packs small, made for alpine trekking. Two entrances, about 2.7 kg, fly 3,000 mm.",
          ("review", "Swiss consumer programme Kassensturz rated it good in a test of two-person tents: waterproof, robust and with reasonable room for two."),
          ("SRF Kassensturz", "https://www.srf.ch/sendungen/kassensturz-espresso/tests/sport-freizeit-outdoor/camping-zelte-zweierzelte-im-test-undicht-und-kein-platz-fuers-gepaeck")),
        P("outnorth", "https://www.outnorth.com/no/varemerker/sydvang/sydvang-skaring-4-season-tent-haute-red", "Sydvang Skaring 4 Season",
          "Tunneltelt for tre personer, laget for bruk hele året, med stormmatter og to romslige absider.",
          ("note", "Sydvang er Outnorth og Fjellsports eget merke, og prisen er ofte lavere enn for tilsvarende telt fra kjente produsenter."),
          ("Jeger.no", "https://www.jeger.no/jaktutstyr/telt/test-av-sydvang-skaring-ultralight"),
          img="https://www.outnorth.com/assets/blobs/sydvang-skaring-4-season-tent-haute-red-3b87ad4d4c.jpeg"),
        P("outnorth", "https://www.outnorth.com/no/turutstyr/telt-sove/telt/tomannstelt/urberg-2-person-dome-tent-g4-kombu-green-P452-9585", "Urberg 2-Person Dome Tent G4",
          "Selvstående kuppeltelt for to personer på 2,9 kg, med to innganger og to absider. Duken har 3000 mm vannsøyle og gulvet 10 000 mm, og innerteltet er 230 x 140 cm.",
          ("note", "Urberg er Outnorths eget merke, og teltet har 34 kundeomtaler hos Outnorth. Produsenten oppgir ikke sesongklasse, så til vinterfjellet passer et telt laget for fire sesonger bedre."),
          img="https://www.fjellsport.no/assets/blobs/pl12191-2-person-dome-tent-g4-kombu-green-3-e8a787a0a1.jpeg", price="1 895 kr", checked="2026-12-21"),
        P("outnorth", "https://www.outnorth.com/no/varemerker/hilleberg/hilleberg-sno-og-sandplugg-6-pack", "Hilleberg Snow & Sand Peg (6 stk.)",
          "Seks brede plugger i herdet aluminium, 31 cm lange og 50 g hver, med påmontert line og krok. De kan graves ned på tvers som ankre i snø eller sand, eller brukes som vanlige plugger.",
          ("note", "I snø holder en plugg som er gravd ned på tvers og har fått fryse fast, langt bedre enn en plugg som bare er stukket rett ned."),
          img="https://www.fjellsport.no/assets/blobs/hilleberg-snow-sand-peg-gold-1b4eea9095.jpeg", price="1 050 kr", checked="2026-12-21"),
    ],
    "sovepose-temperatur": [
        P("trekkinn", "marmot-helium-m14404-sleeping-bag/139716678", "Marmot Helium",
          "Down bag with 800-fill goose down, a water-resistant shell and a lower limit around -9 °C.",
          ("review", "OutdoorGearLab praised the warmth and build quality but marked it down for an awkwardly placed second zip and a high price."),
          ("OutdoorGearLab", OGL + "camping-and-hiking/backpacking-sleeping-bag/marmot-helium-15")),
        P("trekkinn", "haglofs-tarius--18-c-sleeping-bag/137633887", "Haglöfs Tarius -18 °C",
          "Synthetic winter bag: comfort -11 °C, limit -18 °C. Weighs close to 3 kg.",
          ("review", "Villmarksbutikken tested it at a winter camp in Femundsmarka and named it the best budget pick: even warmth all night despite condensation. It is heavy and bulky, so best when you pull a sled."),
          ("Villmarksbutikken", "https://www.villmarksbutikken.net/turutstyr/vintersovepose/")),
        P("outnorth", "https://www.outnorth.com/no/varemerker/haglofs/haglofs-tarius-18-midnight-blue-tangerine", "Haglöfs Tarius -18",
          "Syntetisk vinterpose: komfort -11 °C, grense -18 °C. Veier nær 3 kg.",
          ("review", "Villmarksbutikken testet den på vinterleir i Femundsmarka og kåret den til beste budsjettvalg: jevn varme hele natten, selv med kondens i teltet."),
          ("Villmarksbutikken", "https://www.villmarksbutikken.net/turutstyr/vintersovepose/"),
          img="https://www.outnorth.com/assets/blobs/haglofs-tarius-18-midnight-blue-tangerine-0be25e8952.jpeg", price="1 659 kr", checked="2026-12-14"),
    ],
    "liggeunderlag-r-verdi": [
        P("trekkinn", "sea-to-summit-ether-light-xt-extreme-inflatable-mat/138043159", "Sea to Summit Ether Light XT Extreme",
          "10 cm thick insulated air mat with an R-value of 6.2, made for winter camping.",
          ("review", "BBC Countryfile gave it top marks for comfort and quick inflation, but noted the weight and larger pack size."),
          ("BBC Countryfile", "https://www.countryfile.com/reviews/sea-to-summit-ether-light-xt-extreme-sleeping-mat/"),
          pick={'en': 'Best for winter'}, spec={'en': 'R-value 6.2, 10 cm thick'}),
        P("trekkinn", "sea-to-summit-ultralight-inflatable-mat/137098785", "Sea to Summit Ultralight Insulated",
          "Insulated air mat with an R-value of about 3 that packs small. For spring to autumn.",
          ("review", "OutdoorsMagic liked the warmth for its weight and how quickly it inflates and deflates."),
          ("OutdoorsMagic", "https://outdoorsmagic.com/article/sea-to-summit-ul-insulated-sleeping-mat-review/"),
          pick={'en': 'Spring to autumn'}, spec={'en': 'R-value about 3'}),
        P("outnorth", "https://www.outnorth.com/no/varemerker/therm-a-rest/therm-a-rest-z-lite-sol-regular", "Therm-a-Rest Z Lite SOL",
          "Sammenleggbart skumunderlag med R-verdi 2,0. Kan ikke punktere, og veier rundt 410 g.",
          ("note", "Therm-a-Rest anbefaler det alene om sommeren og under et luftunderlag om vinteren, for ekstra varme og vern mot punktering."),
          ("Therm-a-Rest", "https://www.thermarest.com/mattresses/fast-light/z-lite"),
          img="https://www.outnorth.com/assets/blobs/thermarest-z-lite-sol-regular-limon-silver-27e19bec82.jpeg", price="829 kr", checked="2026-12-21",
          pick={'no': 'Rimeligst'}, spec={'no': 'R-verdi 2,0, ca. 410 g'}),
        P("outnorth", "https://www.outnorth.com/no/varemerker/exped/exped-ultra-8r-m-greygoose-P490-8889", "Exped Ultra 8R",
          "Isolert luftunderlag med R-verdi 8,8, laget for vinterturer og kalde netter på snø.",
          ("note", "Med så høy R-verdi trenger du normalt ikke et ekstra skumunderlag under, selv i kulde."),
          ("Exped", "https://www.expedusa.com/products/ultra-8r"),
          img="https://www.outnorth.com/assets/blobs/7640423641416-ultra-8r-m-top-ss26-613e8fc373.png",
          pick={'no': 'Best i kulda'}, spec={'no': 'R-verdi 8,8'}),
    ],
    "gps-klokke-tur": [
        P("outnorth", "https://www.outnorth.com/no/turutstyr/elektronikk/klokker/pulsklokker/suunto-suunto-vertical-solar-black-black-P438-7397", "Suunto Vertical Solar",
          "Turklokke med solcellelading, dual-band GPS og gratis offline terrengkart med høydekurver. Suunto oppgir 85–90 timer med GPS, opptil 500 timer i turmodus, og vanntett til 100 m.",
          ("review", "T3 testet titanversjonen og likte kartene, den lange batteritiden og byggekvaliteten. Minus for treg berøringsskjerm, svakt bakgrunnslys og at andre klokker gir mer smartklokke for pengene."),
          ("T3", "https://www.t3.com/reviews/suunto-vertical-review"),
          img="https://www.fjellsport.no/assets/blobs/1-ss050978000-suuntovertical-solarallblack-perspective-c14-watch-face-56e960f510.jpeg", price="4 090 kr", checked="2026-12-21"),
        P("outnorth", "https://www.outnorth.com/no/varemerker/suunto/suunto-race-s-black-P438-7402", "Suunto Race S",
          "Sportsklokke med AMOLED-skjerm, stålramme og opptil 30 timer GPS med alle satellittsystemer. Veier rundt 60 g.",
          ("review", "TechRadar ga 4 av 5 på alle punkter og trakk fram presis GPS, god byggekvalitet og lang batteritid. Klokken er stor og tykk for små håndledd, og kronen er litt klønete i bruk."),
          ("TechRadar", "https://www.techradar.com/health-fitness/fitness-trackers/suunto-race-s-review"),
          img="https://www.outnorth.com/assets/blobs/suunto-race-s-all-black-ss051013000-perspective-quarter-c36-new-year-fireworks-defc3a7c86.jpeg", price="2 690 kr", checked="2026-12-21"),
    ],
    "kikkert-tallene-forklart": [
        P("outnorth", "https://www.outnorth.com/no/varemerker/focus-optics/outdoor-ii-8x42-171280-P403-5437", "Focus Outdoor II 8x42",
          "Vanntett takprismekikkert med 8x forstørrelse og 42 mm objektiv, rundt 500 g. Synsfelt 113 m på 1000 m og skumringsfaktor 18.",
          ("note", "8x42 er et godt allroundvalg på tur: rolig bilde uten stativ og nok lys i skumring. Focus er et svensk merke."),
          img="https://www.outnorth.com/assets/blobs/focus-optics-outdoor-ii-8x42-green-77922a5f79.png", price="1 195 kr", checked="2026-12-21",
          pick={'no': 'Rimeligst'}, spec={'no': '8x42, skumringsfaktor 18'}),
        P("outnorth", "https://www.outnorth.com/no/varemerker/focus-optics/focus-optics-focus-observer-8x42-hd-nocolour-P109-9042", "Focus Observer 8x42 HD",
          "Kraftigere modell i samme 8x42-format, med HD-glass for skarpere bilde og bedre farger enn instegsmodellene.",
          ("note", "HD- eller ED-glass reduserer fargekanter rundt motiver i motlys, noe du merker mest når du ser på fugler mot himmelen."),
          img="https://www.outnorth.com/assets/blobs/800q-01-107925-4c405cd340.png",
          pick={'no': 'Skarpest bilde'}, spec={'no': '8x42 HD, synsfelt 124 m'}),
    ],
    "vinter-tursko": [
        P("outnorth", "https://www.outnorth.com/no/herre/herresko/hverdagssko-herre/hverdagstursko-herre/forede-tursko-herre/salomon-men-s-x-adventure-coldrush-waterproof-asphalt-black-alloy-FS627646", "Salomon X-Adventure Coldrush Waterproof",
          "Lett, fôret og vanntett vintersko med Contagrip-såle og grove knaster. Laget for aktiv bruk, ikke for å stå stille i timevis.",
          ("note", "Outnorth oppgir ikke isolasjon i gram. Velg denne typen når du går mye og lager varme selv."),
          img="https://www.fjellsport.no/assets/blobs/l47856000-0-gho-x-adventure-coldrush-7a4899e813.jpeg",
          pick={'no': 'Best til aktiv tur'}, spec={'no': 'Vanntett, ca. 450 g per sko'}),
        P("outnorth", "https://www.outnorth.com/no/herre/herresko/hverdagssko-herre/hverdagstursko-herre/forede-tursko-herre/salomon-toundra-pro-cswp-black-black-magnet-12", "Salomon Toundra Pro CSWP",
          "Høy, varm vinterstøvel med Aerogel-isolasjon. Salomon oppgir at den holder varmen ned mot -40 °C.",
          ("note", "Passer når du står mye i ro, for eksempel på isfiske eller lange pauser i sterk kulde."),
          img="https://www.fjellsport.no/assets/blobs/salomon-men-s-toundra-pro-cswp-black-d0d6eed9ac.jpeg",
          pick={'no': 'Varmest'}, spec={'no': 'Aerogel, oppgitt til -40 °C'}),
        P("outnorth", "https://www.outnorth.com/no/varemerker/snowline/chainsen-pro-brodder-snowline-45-48-sort", "Snowline Chainsen Pro",
          "Kraftige brodder med kjetting og centimeterlange tenner under forfoten og hælen. Strikken går rundt skoen, så de passer på det meste fra joggesko til støvler.",
          ("note", "På blank is gir brodder grepet ingen såle klarer alene. Velg størrelse etter skostørrelsen."),
          img="https://www.fjellsport.no/assets/blobs/snowline-pro-result-eda631ef72.jpeg",
          pick={'no': 'Best på is'}, spec={'no': 'Kjetting, 1 cm lange tenner'}),
        P("outnorth", "https://www.outnorth.com/no/varemerker/salomon/salomon-trail-gaiters-high", "Salomon Trail Gaiters High",
          "Lette, høye gamasjer som holder snøen ute av skoen og leggene varmere. Enkle å feste og passer de fleste sko.",
          ("note", "Gamasjer er det enkleste tiltaket mot våte sokker i dyp snø."),
          img="https://www.fjellsport.no/assets/blobs/salomon-trail-gaiters-high-black-c830bf2c8d.jpeg", price="395 kr", checked="2026-12-21"),
        P("outnorth", "https://www.outnorth.com/no/varemerker/woolpower/woolpower-socks-400-black", "Woolpower Socks 400",
          "Tykke ullsokker i ullfrotté med 64 % merinoull, laget i Sverige. Gir mer isolasjon i en romslig vintersko.",
          ("note", "Sjekk at skoen fortsatt er romslig med tykke sokker. Trange sko kveler blodsirkulasjonen og blir kaldere, ikke varmere."),
          img="https://www.fjellsport.no/assets/blobs/woolpower-socks-400-black-749b863b38.jpeg", price="259 kr", checked="2026-12-21",
          pick={'no': 'Varmere føtter'}, spec={'no': 'Ullfrotté, 64 % merinoull'}),
    ],
    "beste-vintersko-dame": [
        P("outnorth", "https://www.outnorth.com/no/dame/damesko/vintersko-dame/salomon-women-s-x-adventure-coldrush-waterproof-etherea-iron-mahogany-rose-FS627649", "Salomon X-Adventure Coldrush Waterproof (dame)",
          "Lett, fôret og vanntett vintersko til dame, 385 g per sko. Syntetisk pelsfôr, vintersåle med grove knaster og støtte i sidene.",
          ("note", "Isolasjonen dekker mellomfoten og tærne. Laget for å gå, ikke for å stå stille i timevis. Får 4,0 av 5 i 12 kundeomtaler hos Outnorth."),
          img=F + "l47856500-0-gho-x-adventure-coldrush-7de3da1d63.jpeg", checked="2026-12-14",
          pick={"no": "Beste til aktiv tur", "en": "Best for active trips"}, spec={"no": "Fôret, vanntett, 385 g", "en": "Lined, waterproof, 385 g"}),
        P("outnorth", "https://www.outnorth.com/no/dame/damesko/hverdagssko-dame/hverdagstursko-dame/forede-tursko-dame/salomon-toundra-pro-cswp-w-phantom-black-amparo-blue-9", "Salomon Toundra Pro CSWP (dame)",
          "Høy vinterstøvel til dame med aerogel-isolasjon, som gir mye varme for vekten. Salomon oppgir at den holder varmen ned mot -40 °C.",
          ("note", "Temperaturanslaget forutsetter bevegelse. Får 4,4 av 5 i 176 kundeomtaler hos Outnorth."),
          img=F + "salomon-toundra-pro-cswp-women-s-phantom-68a900b880.jpeg", checked="2026-12-14",
          pick={"no": "Varm og lett", "en": "Warm and light"}, spec={"no": "Aerogel, oppgitt til -40 °C", "en": "Aerogel, rated to -40 °C"}),
        P("outnorth", "https://www.outnorth.com/no/dame/damesko/hverdagssko-dame/hverdagstursko-dame/forede-tursko-dame/women-s-reki-gore-tex-felt-boot-114285-FS391497", "Pomar Reki Gore-Tex Felt Boot (dame)",
          "Høy finsk filtstøvel til dame i ullfilt med vanntett, isolerende Gore-Tex-fôr og glidelås. Pomar oppgir at den tåler ned mot -35 °C.",
          ("note", "Uttakbar innersåle, så den tørker lettere over natta. Får 4,6 av 5 i 112 kundeomtaler hos Outnorth."),
          img=F + "pomar-women-s-reki-gore-tex-felt-boot-granit-felt-black-waxy-leather-fc62d38896.jpeg", checked="2026-12-14",
          pick={"no": "Best til stillesitting", "en": "Best for sitting still"}, spec={"no": "Ullfilt, oppgitt til -35 °C", "en": "Wool felt, rated to -35 °C"}),
        P("outnorth", "https://www.outnorth.com/no/dame/damesko/hverdagssko-dame/hverdagstursko-dame/forede-tursko-dame/icebug-metro2-w-bugrip-black", "Icebug Metro2 BUGrip (dame)",
          "Vintersko til dame med 16 innebygde pigger i karbidstål, bred lest og glidelås på innsiden. Overdel i vannavvisende semsket skinn.",
          ("note", "Ikke vanntett, og piggene sliter på gulv og bilmatter. Til glatte veier og stier. Får 4,7 av 5 i 361 kundeomtaler hos Outnorth."),
          img=F + "icebug-metro2-women-s-bugrip-black-3bd53f6ecc.jpeg", price="2 459 kr", checked="2026-12-21",
          pick={"no": "Best på is", "en": "Best on ice"}, spec={"no": "16 karbidstålpigger", "en": "16 carbide steel studs"}),
        P("outnorth", "https://www.outnorth.com/no/dame/damesko/hverdagssko-dame/hverdagstursko-dame/forede-tursko-dame/salomon-outsnap-cswp-w-black-ebony-black-8", "Salomon Outsnap CSWP (dame)",
          "Lett og vanntett vintersko til dame, 310 g per sko, med microfleece-fôr, vinterinnersåle og vanntett innersko.",
          ("note", "Lite isolasjon, og Outnorth oppgir at den er liten i størrelsen. Passer til milde vinterdager, byen og korte turer. Får 4,5 av 5 i 216 kundeomtaler."),
          img=F + "salomon-women-s-outsnap-cswp-black-4cdbb9cc42.jpeg", price="1 195 kr", checked="2026-12-21",
          pick={"no": "Lettest", "en": "Lightest"}, spec={"no": "310 g, microfleece", "en": "310 g, microfleece"}),
        P("outnorth", "https://www.outnorth.com/no/dame/damesko/hverdagssko-dame/hverdagstursko-dame/forede-tursko-dame/lundhags-tived-insulated-boot-black-FS695374", "Lundhags Tived Insulated Boot (unisex)",
          "Mellomhøy vinterstøvel i kraftig semsket skinn til vintervandring, isolert med PrimaLoft rundt hele foten og filtfôret innersåle. Rundt 560 g per støvel.",
          ("note", "Unisexmodell med romslig forfot. Overdelen kan repareres og sålen byttes hos skomaker."),
          img=F + "40027-262-10000-1-c250c80a3c.jpeg", checked="2026-12-14",
          pick={"no": "Best i ulendt terreng", "en": "Best on rough trails"}, spec={"no": "PrimaLoft, 560 g", "en": "PrimaLoft, 560 g"}),
    ],
    "beste-vintertursko": [
        P("outnorth", B + "salomon-men-s-x-adventure-coldrush-waterproof-asphalt-black-alloy-FS627646", "Salomon X-Adventure Coldrush Waterproof",
          "Lett, fôret og vanntett vintersko til aktiv bruk, rundt 450 g per sko. Vintersåle med grove knaster og støtte i sidene.",
          ("note", "Isolasjonen dekker mellomfoten og tærne. Laget for å gå, ikke for å stå stille i timevis."),
          img=F + "l47856000-0-gho-x-adventure-coldrush-7a4899e813.jpeg", checked="2026-12-14",
          pick={"no": "Beste til aktiv tur", "en": "Best for active trips"}, spec={"no": "Fôret, vanntett, 450 g", "en": "Lined, waterproof, 450 g"}),
        P("outnorth", B + "salomon-toundra-pro-cswp-black-black-magnet-12", "Salomon Toundra Pro CSWP",
          "Høy vinterstøvel med aerogel-isolasjon, som gir mye varme for vekten. Salomon oppgir at den holder varmen ned mot -40 °C.",
          ("note", "Temperaturanslaget forutsetter bevegelse. Til helt stillestående bruk i sterk kulde er en støvel med innerstøvel varmere."),
          img=F + "salomon-men-s-toundra-pro-cswp-black-d0d6eed9ac.jpeg", checked="2026-12-14",
          pick={"no": "Varm og lett", "en": "Warm and light"}, spec={"no": "Aerogel, oppgitt til -40 °C", "en": "Aerogel, rated to -40 °C"}),
        P("outnorth", B + "sorel-men-s-caribou-boot-buff", "Sorel Caribou",
          "Klassisk vinterstøvel med vanntett gummibunn, skaft i nubuck og uttakbar innerstøvel på 9 mm. Rundt 1 kg per støvel.",
          ("note", "Ta ut innerstøvelen og tørk den luftig over natta, ikke på ovnen."),
          img=F + "sorel-men-s-caribou-bruno-a7fcaac953.jpeg", checked="2026-12-14",
          pick={"no": "Best til stillesitting", "en": "Best for sitting still"}, spec={"no": "Innerstøvel 9 mm, 1 048 g", "en": "9 mm liner, 1,048 g"}),
        P("outnorth", B + "icebug-metro2-m-bugrip-black-14", "Icebug Metro2 BUGrip",
          "Vintersko med 16 innebygde pigger i karbidstål, fleecefôr og glidelås på siden. Rundt 483 g per sko.",
          ("note", "Piggene sliter på gulv og bilmatter. Til glatte veier og stier heller enn dyp snø."),
          img=F + "Icebug-Metro2-M-Bugrip-Black-F13003-9-1-7bc3971b2b.jpeg", price="2 459 kr", checked="2026-12-14",
          pick={"no": "Best på is", "en": "Best on ice"}, spec={"no": "16 stålpigger, 483 g", "en": "16 steel studs, 483 g"}),
        P("outnorth", B + "salomon-outsnap-cswp-black-ebony-gum1a-12", "Salomon Outsnap CSWP",
          "Lett og vanntett sko med microfleece-fôr og vinterinnersåle, rundt 360 g per sko. Contagrip-såle med demping.",
          ("note", "Lite isolasjon. Passer til milde vinterdager, byen og korte turer."),
          img=F + "salomon-men-s-outsnap-cswp-black-ebony-gum-342aebaa0a.jpeg", price="1 195 kr", checked="2026-12-14",
          pick={"no": "Lettest", "en": "Lightest"}, spec={"no": "360 g, microfleece", "en": "360 g, microfleece"}),
        P("outnorth", B + "viking-constrictor-iii-boa-black-silver", "Viking Constrictor III Boa",
          "Vanntett vinterstøvel med PrimaLoft Gold-isolasjon, aerogel-innersåle og BOA-hjul i stedet for lisser.",
          ("note", "BOA-hjulet kan strammes med votter på. Unisex-størrelser."),
          img=F + "viking-footwear-constrictor-iii-boa-black-silver-7b565f9710.png", checked="2026-12-14",
          pick={"no": "Enklest med votter", "en": "Easiest with mittens"}, spec={"no": "PrimaLoft Gold, fôr 30 % ull", "en": "PrimaLoft Gold, 30% wool lining"}),
    ],
    "fiskevettreglene-forklart": [
        P("outnorth", "https://www.outnorth.com/no/varemerker/lundhags/lundhags-grip-ice-claw-pro-standard-P401-3189", "Lundhags Grip Ice Claw Pro",
          "Ispigger med håndtak i plast og gummi, holder med justerbar nakkestropp og fløyte.",
          ("note", "Bær ispiggene rundt halsen, utenpå jakka, så du når dem med en gang hvis du går gjennom."),
          img="https://www.fjellsport.no/assets/blobs/1357020-000-main01-c07b2115c7.jpeg"),
        P("outnorth", "https://www.outnorth.com/no/turutstyr/fiskeutstyr/isfiske/viking-ispigger-isdubber", "iFish Isdubb Viking",
          "CE-godkjente ispigger med fløyte og godt grep. Rimelig sikkerhet på isfiske og skøytetur.",
          ("note", "Ispigger er billige. Ha et par til hver person i følget, også barna."),
          img="https://www.fjellsport.no/assets/blobs/ifish-isdubb-viking-onecolour-eb15309674.jpeg"),
        P("outnorth", "https://www.outnorth.com/no/turutstyr/fiskeutstyr/fisketilbehor/royal-viking-130mm-70814-P206-5321", "iFish Royal Viking 130 mm",
          "Manuelt isbor på 3,2 kg med håndtak som kan justeres i fem posisjoner. 130 mm er laget for pilking.",
          ("note", "Boret er også det beste verktøyet for å sjekke istykkelsen før du går videre utover."),
          img="https://www.fjellsport.no/assets/blobs/ifish-royal-viking-130mm-onecolour-c7509e0e36.jpeg"),
        P("outnorth", "https://www.outnorth.com/no/varemerker/lundhags/lundhags-skare-expedition-ms-brown-50", "Lundhags Skare Expedition",
          "Lundhags varmeste vinterstøvel, med gummibunn, skaft i skinn og en uttakbar innerstøvel i ullfilt med Aerogel-såle. Laget for vintertur og isfiske.",
          ("note", "Når du sitter stille ved hullet i timevis, er det føttene som blir kalde først. Her trengs langt mer isolasjon enn i en tursko."),
          img="https://www.fjellsport.no/assets/blobs/lundhags-skare-expedition-men-s-brown-b45b87e7e4.jpeg"),
        P("outnorth", "https://www.outnorth.com/no/varemerker/snowline/chainsen-pro-brodder-snowline-45-48-sort", "Snowline Chainsen Pro",
          "Kraftige brodder som gir feste på blank is. Passer de fleste sko og støvler.",
          ("note", "Blank stålis uten snø er sterk, men glatt. Brodder gjør det tryggere å gå og bore."),
          img="https://www.fjellsport.no/assets/blobs/snowline-pro-result-eda631ef72.jpeg"),
    ],
    "hodelykt-vinter": [
        P("outnorth", "https://www.outnorth.com/no/turutstyr/lykter-lamper/hodelykter/tikka-230017-214864-P481-3895", "Petzl Tikka",
          "Klassisk, kompakt hodelykt på 350 lumen med bred, jevn stråle. Leveres med tre AAA-batterier og passer også Petzls oppladbare CORE-batteri.",
          ("note", "Bruk litiumbatterier eller hold reservebatteriet varmt i en innerlomme når det er kaldt."),
          img="https://www.fjellsport.no/assets/blobs/e061ab00-tikka-highres-42daec6e7d.jpeg", price="425 kr", checked="2026-12-21",
          pick={'no': 'Beste allround'}, spec={'no': '350 lumen, 3 x AAA'}),
        P("outnorth", "https://www.outnorth.com/no/turutstyr/lykter-lamper/hodelykter/black-diamond-spot-headlamp-black-P524-8828", "Black Diamond Spot",
          "Opptil 450 lumen, flere lysmoduser og rødt lys. Går på AAA-batterier eller et oppladbart BD 1500-batteri som lades med USB-C (selges separat).",
          ("note", "Dual-Fuel gjør at du kan bytte til vanlige batterier når det oppladbare er tomt."),
          img="https://www.fjellsport.no/assets/blobs/620728-0002-spot-headlamp-black-01-d80514b82f.png",
          pick={'no': 'Sterkest'}, spec={'no': '450 lumen, batteri eller AAA'}),
        P("outnorth", "https://www.outnorth.com/no/turutstyr/lykter-lamper/hodelykter/silva-seek-420-stormy-sky-no-color-P478-2091", "Silva Seek 420",
          "Kompakt hodelykt på 420 lumen med tre lysstyrkenivåer, en ekstra lav modus for lang brenntid og rødt lys.",
          ("note", "Rimelig reservelykt eller lykt til hverdagsbruk."),
          img="https://www.fjellsport.no/assets/blobs/seek-420-stormy-sky-38550-main-6abce77628.jpeg",
          pick={'no': 'Rimeligst'}, spec={'no': '420 lumen, rødt lys'}, checked="2026-12-21", price="399 kr"),
    ],
    "nodutstyr": [
        P("outnorth", "https://www.outnorth.com/no/turutstyr/telt-sove/telt/bivibag-poseovertrekk/hilleberg-vindsack-2-rod", "Hilleberg Windsack 2",
          "Vindsekk for to til tre personer med vanntett, silikonbelagt rygg og pustende, vannavvisende front. Kan også settes opp som vindskjerm i pauser.",
          ("note", "Vindsekken er det viktigste nødutstyret når du må vente på hjelp eller været snur."),
          img="https://www.fjellsport.no/assets/blobs/hilleberg-windsack-2-red-1ec85a6b79.jpeg", price="1 900 kr", checked="2026-12-21"),
        P("outnorth", "https://www.outnorth.com/no/turutstyr/telt-sove/telt/bivibag-poseovertrekk/pieps-bivy-solo-nocolour-P175-7902", "PIEPS Bivy Solo",
          "Lett og kompakt nødoverpose for én person, i synlig gul farge.",
          ("note", "Ligger fast i sekken og tar liten plass."),
          img="https://www.fjellsport.no/assets/blobs/Bivy_Solo-4593556a00.png"),
        P("outnorth", "https://www.outnorth.com/no/turutstyr/sikkerhet-beskyttelse/forstehjelp/urberg-first-aid-kit-wp-medium-red-P504-4191", "Urberg First Aid Kit WP Medium",
          "Førstehjelpssett i vanntett pose med blant annet nødfolie, fløyte med kompass, flåttfjerner og multiverktøy.",
          ("note", "Gå gjennom innholdet før turen og fyll på det du bruker."),
          img="https://www.fjellsport.no/assets/blobs/pl12418-pc402-urberg-first-aid-kit-wp-medium-red-main-db5f725a1e.jpeg"),
        P("outnorth", "https://www.outnorth.com/no/turutstyr/sikkerhet-beskyttelse/forstehjelp/urberg-heat-blanket-silver-P478-1949", "Urberg Heat Blanket",
          "Isolerende teppe på 150 x 210 cm med aluminiumsfilm på den ene siden og festepunkt i hvert hjørne. Vekt 380 g.",
          ("note", "Kraftigere enn en tynn nødfolie og kan også brukes som underlag i teltet."),
          img="https://www.fjellsport.no/assets/blobs/pl12264-pc121-urberg-heat-blanket-silver-03-ce3d2bb5b5.jpeg"),
        P("outnorth", "https://www.outnorth.com/no/turutstyr/sikkerhet-beskyttelse/skredutstyr/urberg-snow-shovelg2-navy-blazer-P500-8103", "Urberg Snow Shovel G2",
          "Liten snøspade med avtagbart og justerbart skaft og T-håndtak.",
          ("note", "Uten spade er det nesten umulig å grave snøhule eller le i snøen."),
          img="https://www.fjellsport.no/assets/blobs/pl12332-pc537-urberg-snow-shovel-g2-navy-03-a39c9aac9f.jpeg"),
        P("outnorth", "https://www.outnorth.com/no/turutstyr/lage-mat-spise/termoser/termos/stanley-the-legendary-classic-bottle-0-94-l-black-2-0-P481-7602", "Stanley Legendary Classic 0,94 l",
          "Robust termos med lekkasjesikker vri-og-hell-kork og isolert lokk som fungerer som kopp.",
          ("note", "Varm drikke er noe av det første som hjelper når kroppen blir kald."),
          img="https://www.fjellsport.no/assets/blobs/web-png-square-thelegendaryclassicbottle1qt-black2-0-front-001e4a1ddf.png", price="599 kr", checked="2026-12-21"),
        P("outnorth", "https://www.outnorth.com/no/turutstyr/lage-mat-spise/termoser/termos/travel-pro-0-4l-41216-FS314892", "Thermos Travel Pro 0,4 l",
          "Lett termos på 0,4 liter og 190 g i rustfritt stål, med trykknapplokk som kan åpnes med én hånd.",
          ("note", "Lett nok til å ligge i sekken på hver tur."),
          img="https://www.fjellsport.no/assets/blobs/thermos-travel-pro-0-4l-matt-black-406637ba8f.jpeg", price="359 kr", checked="2026-12-21"),
    ],
    "julegaver-til-turfolk": [
        P("outnorth", "https://www.outnorth.com/no/varemerker/woolpower/woolpower-socks-400-black", "Woolpower Socks 400",
          "Ullsokker med frotté i foten, 50 % merinoull. Middels skaft, laget i Sverige.",
          ("note", "Merinoull holder på varmen selv når sokken blir litt fuktig. Ta en størrelse som passer tursko eller skistøvler."),
          img="https://www.fjellsport.no/assets/blobs/woolpower-socks-400-black-749b863b38.jpeg", price="259 kr", checked="2026-12-21",
          pick={"no": "Under 300 kr"}, spec={"no": "50 % merinoull, frotté"}),
        P("outnorth", "https://www.outnorth.com/no/varemerker/petzl/tikka-230017-214864-P481-3893", "Petzl Tikka",
          "Hodelykt på 350 lumen og 94 gram, med opptil 110 timers brenntid på tre AAA-batterier eller Petzls oppladbare CORE-batteri.",
          ("note", "Litiumbatterier i AAA-størrelse tåler kulde bedre enn alkaliske og er en fin ekstra liten gave."),
          img="https://www.fjellsport.no/assets/blobs/e061ab02-tikka-highres-822649dc59.jpeg", price="425 kr", checked="2026-12-21",
          pick={"no": "300–700 kr"}, spec={"no": "350 lumen, 94 g"}),
        P("outnorth", "https://www.outnorth.com/no/turutstyr/lage-mat-spise/termoser/mattermos/stanley-the-legendary-classic-food-jar-0-71l-black-2-0-P532-4954", "Stanley Legendary Classic Food Jar 0,71 L",
          "Mattermos på 0,71 liter i rustfritt stål med vid åpning og lokk som fungerer som kopp. Stanley oppgir opptil 15 timer varmt.",
          ("note", "Forvarm mattermosen med kokende vann i noen minutter før du fyller den, så holder den varmen lenger. 0,7 liter holder til en god lunsj for to."),
          img="https://www.fjellsport.no/assets/blobs/thelegendaryclassicfoodjar24oz-black2-0-front-9c3a4f1c4a.png"),
        P("outnorth", "https://www.outnorth.com/no/varemerker/woolpower/woolpower-mittens-pine-green", "Woolpower Mittens 400",
          "Ullvotter i 70 % merinoull med frotté. Kan brukes alene eller som innervott under en vindtett skallvott.",
          ("note", "Votter er varmere enn fingerhansker fordi fingrene deler på varmen."),
          img="https://www.fjellsport.no/assets/blobs/woolpower-mittens-400-pine-green-44172cc81e.jpeg", price="499 kr", checked="2026-12-21",
          pick={"no": "300–700 kr"}, spec={"no": "70 % merinoull"}),
        P("outnorth", "https://www.outnorth.com/no/varemerker/stanley/stanley-the-legendary-classic-bottle-0-94-l-hammertone-green-P481-7601", "Stanley Legendary Classic Bottle 0,94 L",
          "Klassisk ståltermos på 940 ml og 639 gram. Holder drikken varm i opptil et døgn.",
          ("note", "En termos på rundt en liter passer for to personer på dagstur."),
          img="https://www.fjellsport.no/assets/blobs/web-png-square-theclassiclegendaryvacuumbottle1qt-hammertonegreen-front-65f04414aa.png", price="599 kr", checked="2026-12-21",
          pick={"no": "300–700 kr"}, spec={"no": "0,94 L, 24 t varm"}),
        P("outnorth", "https://www.outnorth.com/no/varemerker/primus/primus-essential-trail-kit", "Primus Essential Trail Kit",
          "Gassbrenner og 1-liters aluminiumskjele med lokk som også er stekepanne, 382 gram til sammen. Kjelen rommer en liten gasspatron når den pakkes.",
          ("note", "Gass er ikke inkludert. Til vinterbruk bør du velge en gassblanding beregnet for kulde."),
          img="https://www.fjellsport.no/assets/blobs/primus-essential-trail-kit-nocolour-009f32d2f0.jpeg",
          pick={"no": "700–1500 kr"}, spec={"no": "382 g, 1 L kjele"}),
        P("outnorth", "https://www.outnorth.com/no/varemerker/biolite/biolite-charge-80-pd-grey-orange", "BioLite Charge 80 PD",
          "Powerbank på 20 000 mAh med USB-C PD og to USB-A-utganger, rundt 450 gram.",
          ("review", "T3 ga den sin anbefaling for robust bygg, stor kapasitet og at alle tre utgangene kan brukes samtidig. Minus for høy pris og at lampene bare viser fire nivåer."),
          ("T3", "https://www.t3.com/reviews/biolite-charge-pd-80-portable-power-bank-review"),
          img="https://www.outnorth.com/assets/blobs/biolite-charge-80-pd-grey-orange-89ec71131d.jpeg", price="999 kr", checked="2026-12-21",
          pick={"no": "700–1500 kr"}, spec={"no": "20 000 mAh, ca. 450 g"}),
        P("outnorth", "https://www.outnorth.com/no/varemerker/woolpower/woolpower-full-zip-jacket-400-forest-green", "Woolpower Full Zip Jacket 400",
          "Ullgenser med hel glidelås i 400 g/m² ullfrotté, tommelhull og elastisk passform. Laget i Sverige.",
          ("note", "Den er ikke vindtett, så den fungerer best som mellomlag under en skalljakke."),
          img="https://www.fjellsport.no/assets/blobs/woolpower-full-zip-jacket-400-forest-green-1-eac35eaa00.jpeg", price="2 199 kr", checked="2026-12-21",
          pick={"no": "Over 1500 kr"}, spec={"no": "400 g/m² ullfrotté"}),
    ],
    "ullundertoy-forklart": [
        P("outnorth", "https://www.outnorth.com/no/varemerker/devold/devold-men-s-breeze-plus-merino-200-zip-neck-ink-FS716193", "Devold Breeze Plus Merino 200 Zip Neck",
          "Undertrøye til herre i 100 % merinoull på 200 g/m², med høy krage og glidelås i halsen. Et lett innerste lag til aktive turer hele året.",
          ("note", "Avslappet passform ifølge Outnorth. Vil du ha den tettsittende som innerste lag, kan det lønne seg å gå ned en størrelse."),
          img=F + "go-183-240-b-950a-4c5d3d981f.jpeg",
          pick={"no": "Aktiv tur"}, spec={"no": "100 % merino, 200 g/m²"}),
        P("outnorth", "https://www.outnorth.com/no/varemerker/kari-traa/kari-traa-akle-ls-dgrey-245971", "Kari Traa Åkle LS",
          "Langermet ulltrøye til dame i 100 % merinoull på 210 g/m² og 19,5 mikron, med jacquardstrikk og strekksoner for bevegelse.",
          ("note", "Ren merino uten polyamid: myk og varm, men ta vare på den der sekkestroppene ligger."),
          img=F + "Produktbilde-Kari-Traa-Akle-Dgrey-3961c86697.jpeg",
          pick={"no": "Trøye dame"}, spec={"no": "100 % merino, 210 g/m²"}),
        P("outnorth", "https://www.outnorth.com/no/varemerker/brynje/brynje-classic-longs-sort", "Brynje Classic Longs",
          "Unisex ullongs i 80 % merinoull og 20 % polyamid, 190 g/m² og 17,5 mikron. Polyamiden gir bedre slitestyrke enn ren ull.",
          ("note", "Kan brukes både som innerste lag og som mellomlag. Laget i Europa."),
          img=F + "brynje-men-s-classic-longs-black-0ad16065ec.jpeg",
          pick={"no": "Mest slitesterk"}, spec={"no": "80 % merino, 190 g/m²"}),
        P("outnorth", "https://www.outnorth.com/no/varemerker/devold/devold-duo-active-merino-205-longs-wmn-raw-white-FS528230", "Devold Duo Active Merino 205 Longs",
          "Ullongs til dame i to-lagsstrikk på 205 g/m²: merinoull med polyamid på utsiden og syntetisk Thermolite på innsiden, som flytter fukt bort fra huden.",
          ("note", "Tåler maskinvask og tørketrommel ifølge Outnorth. Innsiden passer for deg som synes ull mot huden klør."),
          img=F + "go-328-110-a-427a-28e4134e13.jpeg",
          pick={"no": "Mye svette"}, spec={"no": "To-lags, 205 g/m²"}),
        P("outnorth", "https://www.outnorth.com/no/varemerker/woolpower/woolpower-kids-crewneck-200-lake-green", "Woolpower Kids' Crewneck 200",
          "Ulltrøye til barn i ullfrotté på 200 g/m² med 60 % merinoull. Rundstrikket uten langsgående sømmer, og ryggen er litt lengre så den ikke glipper når barnet aker.",
          ("note", "Woolpower lager også longs i samme stoff til barn. Ull blandet med polyester og polyamid tåler mer slitasje enn ren merino, noe som er greit på barneklær."),
          img=F + "woolpower-kids-crewneck-200-lake-green-58ab055a68.jpeg", price="719 kr", checked="2026-12-21",
          pick={"no": "Til barn"}, spec={"no": "60 % merino, 200 g/m²"}),
        P("outnorth", "https://www.outnorth.com/no/varemerker/icebreaker/icebreaker-m-260-tech-ls-half-zip-midnight-navy-FS602931", "Icebreaker 260 Tech LS Half Zip (herre)",
          "Tykk ulltrøye til herre i 100 % merinoull på 260 g/m², med kort glidelås i halsen. Varm nok til kalde dager i rolig tempo, og kan også brukes som mellomlag.",
          ("review", "OutdoorGearLab fant 260 Tech-stoffet svært varmt og flinkt til å regulere temperaturen. Testen gjaldt dametrøya i samme stoff."),
          ("OutdoorGearLab", OGL + "clothing-womens/base-layer-womens/icebreaker-tech-260-womens"),
          img=F + "FW18-MEN-260-TECH-LS-HALF-ZIP--104372401_1-325748a90b.jpeg", checked="2026-12-14",
          pick={"no": "Varmest"}, spec={"no": "100 % merino, 260 g/m²"}),
    ],
    "isfiskeutstyr-nybegynnere": [
        P("outnorth", "https://www.outnorth.com/no/turutstyr/fiskeutstyr/fisketilbehor/royal-viking-130mm-70814-P206-5321", "iFish Royal Viking 130 mm",
          "Manuelt isbor laget for pimpelfiske. Veier 3,2 kg, og håndtaket kan stilles i fem posisjoner, så boredybden går fra rundt 82 til 121 cm.",
          ("note", "Boret er også det beste verktøyet for å sjekke istykkelsen. Hold beskyttelseshetta på skjærene i sekken."),
          img=F + "ifish-royal-viking-130mm-onecolour-c7509e0e36.jpeg", checked="2026-12-14",
          pick={"no": "Beste isbor", "en": "Best auger"}, spec={"no": "130 mm, 3,2 kg", "en": "130 mm, 3.2 kg"}),
        P("outnorth", "https://www.outnorth.com/no/turutstyr/fiskeutstyr/fiskestenger/viking-pimpelsett-roye", "iFish Viking pimpelsett røye",
          "Ferdig isfiskesett for røye: snøret er spolt på og røyeblinken er knyttet på, så du trenger bare agn.",
          ("note", "Røye tar ofte rød maggot. Fisket er gjerne best tidlig om morgenen og mot kvelden."),
          img=F + "ifish-viking-roding-pimpelset-onecolour-df322086e4.jpeg", checked="2026-12-14",
          pick={"no": "Enkleste start", "en": "Easiest start"}, spec={"no": "Ferdig rigget, 1 røyeblink", "en": "Pre-rigged, 1 char spoon"}),
        P("outnorth", "https://www.outnorth.com/no/turutstyr/fiskeutstyr/isfiske/balanspirk-2-pack-57413-P202-4050", "iFish Balanspirk 2-pack",
          "To balansepilker i ulike farger, laget særlig for abbor, men de tas også av røye og ørret. 65 mm lange og 21 g.",
          ("note", "Bytt farge når fisken er treg. Den ekstra pilken er greit å ha hvis du mister en."),
          img=F + "ifish-balanspirk-2-pack-onecolour-90cc8dc76c.jpeg", price="121 kr", checked="2026-12-21",
          pick={"no": "Best til abbor", "en": "Best for perch"}, spec={"no": "2 stk, 65 mm, 21 g", "en": "2 pcs, 65 mm, 21 g"}),
        P("outnorth", "https://www.outnorth.com/no/turutstyr/fiskeutstyr/isfiske/viking-ispigger-isdubber", "iFish Isdubb Viking",
          "Ispigger med fløyte, som henges rundt halsen. Hjelper deg opp på isen igjen hvis du går gjennom.",
          ("note", "Ha et par til hver person i følget, også barna."),
          img=F + "ifish-isdubb-viking-onecolour-eb15309674.jpeg", checked="2026-12-14",
          pick={"no": "Viktigst for sikkerheten", "en": "Most important for safety"}, spec={"no": "Fløyte, 4,2/5 i 13 omtaler", "en": "Whistle, 4.2/5 from 13 reviews"}),
        P("outnorth", "https://www.outnorth.com/no/turutstyr/fiskeutstyr/fisketilbehor/telescopic-ice-skimmer-metal-86394-P210-8047", "iFish Telescopic Ice Skimmer Metal",
          "Teleskopisk isøse i metall som fjerner sørpe og isbiter fra hullet. Skaftet kan skyves sammen, så den er lett å ha i sekken.",
          ("note", "Tøm hullet jevnlig, så det ikke fryser igjen mens du fisker."),
          img=F + "ifish-telescopic-ice-skimmer-metal-red-fc6aa7a8aa.jpeg", price="151 kr", checked="2026-12-21"),
        P("outnorth", "https://www.outnorth.com/no/turutstyr/telt-sove/campingmobler/seteunderlag/therm-a-rest-z-seat-coyote-gray", "Therm-a-Rest Z Seat",
          "Sammenleggbart sitteunderlag i skum med lukkede celler og R-verdi 2,2. Det kan ikke punktere og foldes til en liten pakke.",
          ("note", "Når du sitter stille på isen, trekker kulda opp nedenfra. Et skumunderlag på isen eller på bøtta gjør stor forskjell etter noen timer."),
          img=F + "thermarest-z-seat-coyote-grey-fcd9a164e6.jpeg", price="349 kr", checked="2026-12-21"),
    ],
    "dunjakke-forklart": [
        P("outnorth", "https://www.outnorth.com/no/herre/herreklaer/herrejakker/dunjakker-herre/lette-dunjakker-herre/patagonia-ms-down-sweater-black-235511", "Patagonia Down Sweater (herre)",
          "Lett dunjakke til herre med 800 fyllkraft RDS-sertifisert dun og ytterstoff i resirkulert ripstop-nylon. Veier 369 g og kan pakkes i sin egen lomme.",
          ("note", "Fungerer både som mellomlag under skall og som ytterjakke på tørre dager."),
          img="https://www.fjellsport.no/assets/blobs/patagonia-men-s-down-sweater-black-3543701871.jpeg", price="3 289 kr", checked="2026-12-21",
          pick={"no": "Lett og pakkbar"}, spec={"no": "800 FP, 369 g"}),
        P("outnorth", "https://www.outnorth.com/no/herre/herreklaer/herrejakker/vinterjakker-herre/norrona-men-s-femund-down700-zip-hood-m-s-caviar-black-FS616506", "Norrøna Femund Down700 Zip Hood (herre)",
          "Mellomtykk dunjakke til herre med 700 fyllkraft resirkulert dun, isolert hette og litt lengre bakstykke. Veier 558 g.",
          ("note", "Norrøna kaller den sin varmeste dunjakke til fottur og hverdag. Hetten justeres med én hånd."),
          img="https://www.fjellsport.no/assets/blobs/2650-25-7718-packshot-f-c7dd87d832.jpeg", price="4 499 kr", checked="2026-12-21",
          pick={"no": "Varmest herre"}, spec={"no": "700 FP, 558 g"}),
        P("outnorth", "https://www.outnorth.com/no/dame/dameklaer/damejakker/vinterjakker-dame/rab-microlight-pro-jacket-wmns-black-FS531018", "Rab Microlight Alpine Pro Jacket (dame)",
          "Lett dunjakke til dame med 700 fyllkraft resirkulert dun som er vannavvisende behandlet, og ytterstoff i Pertex Quantum Pro.",
          ("note", "Behandlet dun og et tett ytterstoff tåler litt fukt, men jakka er ikke vanntett. Ha et skall over i sludd og regn."),
          img="https://www.fjellsport.no/assets/blobs/womens-alpine-pro-jacket-black-qdb-72-blk-9d16a549c1.jpeg",
          pick={"no": "Lett dame"}, spec={"no": "700 FP, vannavvisende dun"}),
        P("outnorth", "https://www.outnorth.com/no/dame/dameklaer/damejakker/vinterjakker-dame/kari-traa-women-s-evy-down-jacket-lily-FS710215", "Kari Traa Evy Down Jacket (dame)",
          "Varm dunjakke til dame for hverdag og vinter, med 340 g fyll av 60 % dun og 40 % fjær (450 fyllkraft), justerbar hette og høy krage.",
          ("note", "Mye fyll med lavere fyllkraft gir en varm jakke, men den blir tyngre og tar mer plass i sekken enn en lett turjakke."),
          img="https://www.fjellsport.no/assets/blobs/623927-lily-product-1-f561a1aa83.png",
          pick={"no": "Hverdag og vinter"}, spec={"no": "340 g fyll, 450 FP"}),
        P("outnorth", "https://www.outnorth.com/no/varemerker/patagonia/patagonia-men-s-nano-puff-jacket-black-FS626958", "Patagonia Nano Puff Jacket (herre)",
          "Syntetisk isolasjonsjakke med 60 g PrimaLoft Gold Eco i resirkulert polyester, rundt 337 g. Holder bedre på varmen enn dun når den blir fuktig, og kan pakkes i egen lomme.",
          ("review", "Treeline Review brukte den i over ti år og fant den lett for en syntetisk jakke, vanskelig å gjennomfukte og rask å tørke. Minus for at den ikke er varm nok alene i sterk kulde, puster dårlig i bratte motbakker, og at ytterstoffet til slutt revnet."),
          ("Treeline Review", "https://www.treelinereview.com/gearreviews/patagonia-nano-puff-jacket-insulated-jacket-review"),
          img=F + "wbf25-84213-blk-377e2eb031.jpeg", price="2 459 kr", checked="2026-12-21",
          pick={"no": "Best i fuktig vær"}, spec={"no": "60 g PrimaLoft, 337 g"}),
        P("outnorth", "https://www.outnorth.com/no/varemerker/grangers/wash-repel-down-2-in-1-120355-P316-1309", "Grangers Wash + Repel Down 2-in-1 300 ml",
          "Vaskemiddel for dunjakker og dunposer som vasker og gir ny vannavvisende behandling i samme runde.",
          ("note", "Vask dun sjelden, på lav temperatur, og tørk på lav varme med tørkeballer så dunet ikke klumper seg."),
          img=F + "grangers-wash-repel-down-2-in-1-nocolour-3333cb3f28.jpeg", checked="2026-12-14",
          pick={"no": "Vask og impregnering"}, spec={"no": "300 ml"}),
    ],
    "beste-ullundertoy-vinter": [
        P("outnorth", "https://www.outnorth.com/no/varemerker/aclima/aclima-lightwool-180-crewneck-ms-chocolate-plum-463864", "Aclima LightWool 180 Crewneck (herre)",
          "Langermet undertrøye til herre i 100 % merinoull på 180 g/m² og 19,5 mikron, litt tettere strikket enn Aclimas tynneste LightWool. Et lett innerste lag til aktive turer hele året.",
          ("note", "Ren merino er myk, men slites raskere der sekkestroppene ligger enn en ullblanding."),
          img=F + "aclima-men-s-lightwool-180-crewneck-chocolate-plum-549489a4cc.jpeg", price="1 159 kr", checked="2026-12-21",
          pick={"no": "Best til aktiv tur", "en": "Best for active trips"}, spec={"no": "180 g/m², 100 % merino", "en": "180 g/m², 100% merino"}),
        P("outnorth", "https://www.outnorth.com/no/varemerker/woolpower/woolpower-zip-turtleneck-200-black", "Woolpower Zip Turtleneck 200",
          "Unisex ullfrotté-trøye på 200 g/m² med lav polokrage og kort glidelås. Rundstrikket uten langsgående sømmer, med frotté av merino og polyamid på innsiden og polyester på utsiden.",
          ("buyers", "Kjøperne hos Outnorth gir den 4,7 av 5 i 175 omtaler."),
          img=F + "woolpower-zip-turtleneck-200-black-75b644635a.jpeg", price="1 429 kr", checked="2026-12-21",
          pick={"no": "Beste allround", "en": "Best all-rounder"}, spec={"no": "200 g/m², 60 % ull", "en": "200 g/m², 60% wool"}),
        P("outnorth", "https://www.outnorth.com/no/dame/dameklaer/ullundertoy-dame/ullundertoy-dame/devold-expedition-woman-zip-neck-black-sort-dame", "Devold Expedition Zip Neck (dame)",
          "To-lags ulltrøye til dame på 235 g/m²: 100 % merino på innsiden og 90 % merino med 10 % polyamid på utsiden. Laget for lange turer i sterk kulde. Finnes også i herremodell.",
          ("note", "Tykk nok til å være varm i rolig tempo, men kan bli for varm i motbakker. Bruk glidelåsen i halsen til å slippe ut varme."),
          img=F + "devold-expedition-woman-zip-neck-black-1b13132524.jpeg", checked="2026-12-14",
          pick={"no": "Best på kalde turer", "en": "Best for cold trips"}, spec={"no": "235 g/m², to lag", "en": "235 g/m², two layers"}),
        P("outnorth", "https://www.outnorth.com/no/varemerker/woolpower/woolpower-long-johns-400-dark-navy", "Woolpower Long Johns 400",
          "Tykke unisex ullongs i ullfrotté med 69 % ull, 29 % polyamid og 2 % elastan. Rundstrikket uten langsgående sømmer, laget for deg som må stå eller sitte stille i kulda.",
          ("buyers", "Kjøperne hos Outnorth gir dem 4,5 av 5 i 99 omtaler."),
          img=F + "woolpower-long-johns-400-dark-navy-b194d06864.jpeg", price="1 649 kr", checked="2026-12-21",
          pick={"no": "Best til stillesitting", "en": "Best for sitting still"}, spec={"no": "Ullfrotté 400, 69 % ull", "en": "Wool terry 400, 69% wool"}),
        P("outnorth", "https://www.outnorth.com/no/varemerker/brynje/brynje-classic-shirt-sort", "Brynje Classic Shirt",
          "Unisex ulltrøye i 80 % merinoull og 20 % polyamid, 190 g/m² og 220 g. Polyamiden gjør den mer slitesterk enn ren ull, og den kan brukes både innerst og som mellomlag.",
          ("note", "Laget i Europa. Passer godt under sekk på aktive turer."),
          img=F + "brynje-men-s-classic-shirt-black-a4e6f077bd.jpeg", checked="2026-12-14",
          pick={"no": "Mest slitesterk", "en": "Most durable"}, spec={"no": "80 % merino, 190 g/m²", "en": "80% merino, 190 g/m²"}),
        P("outnorth", "https://www.outnorth.com/no/herre/herreklaer/ullundertoy-herre/ull-superundertoy-sett-herre/craft-core-wool-merino-set-m-black-melange", "Craft Core Wool Merino Set (herre)",
          "Sett med langermet trøye og longs i 42 % merinoull, 47 % polyester og 11 % polyamid. Craft oppgir settet til lav til middels aktivitet fra -15 til -5 °C.",
          ("note", "Mye syntetisk fiber gjør settet slitesterkt og raskt å tørke, men det holder lukt dårligere borte enn ren ull."),
          img=F + "craft-men-s-core-wool-merino-set-black-melange-0b2ea4ccc2.jpeg", checked="2026-12-14",
          pick={"no": "Best som sett", "en": "Best set"}, spec={"no": "Trøye + longs, 42 % ull", "en": "Top + bottoms, 42% wool"}),
        P("outnorth", "https://www.outnorth.com/no/turutstyr/vedlikehold/vask-rengjoring/nikwax-wool-wash-vaskemiddel-for-ull-300ml", "Nikwax Wool Wash 300 ml",
          "Vannbasert vaskemiddel laget for ull og merino, til ullprogram eller håndvask. Fjerner svette og lukt, og Nikwax oppgir at det bevarer ullas evne til å transportere fukt.",
          ("note", "Ull trenger sjelden vask: luft plagget mellom turene, og vask på lav temperatur med et eget ullvaskemiddel når det trengs."),
          img=F + "p125420-068354eaf9.jpeg", price="90 kr", checked="2026-12-21"),
    ],
    "votter-eller-hansker": [
        P("outnorth", "https://www.outnorth.com/no/herre/herreklaer/hansker-votter-og-vanter-herre/skihansker-herre/hestra-army-leather-heli-ski-mitt-rod-12", "Hestra Army Leather Heli Ski Mitt",
          "Varm vott med lang mansjett, avtakbar innervott og håndflate i geiteskinn for godt grep. Oversiden er i et pustende trelags materiale, og vottene strammes med borrelås.",
          ("note", "Innervotten kan tas ut og tørker raskere for seg. Får 4,8 av 5 i 113 kundeomtaler hos Outnorth."),
          img="https://www.fjellsport.no/assets/blobs/hestra-army-leather-heli-ski-mitt-red-a7eea8be84.png", checked="2026-12-21", price="1 600 kr"),
        P("outnorth", "https://www.outnorth.com/no/herre/herreklaer/hansker-votter-og-vanter-herre/skihansker-herre/hestra-army-leather-heli-ski-5-finger-svart", "Hestra Army Leather Heli Ski 5-finger",
          "Femfingerversjonen av samme klassiker: lang mansjett, vindtett og vannavvisende overside, syntetisk fôr som kan tas ut, og geiteskinn i håndflaten.",
          ("note", "Velg hansken når du trenger fingrene til bindinger og glidelåser, og votten når du står mye stille. 4,7 av 5 i 120 kundeomtaler hos Outnorth."),
          img="https://www.fjellsport.no/assets/blobs/hestra-army-leather-heli-ski-black-70ef5b68de.jpeg", checked="2026-12-21", price="1 600 kr"),
        P("outnorth", "https://www.outnorth.com/no/herre/herreklaer/hansker-votter-og-vanter-herre/friluftshansker-herre/hestra-merino-wool-liner-active-5-finger-koks-12", "Hestra Merino Wool Liner Active",
          "Tynn innerhanske i merinoull og polyamid, til bruk alene i motbakken eller under en varmere vott.",
          ("note", "Ikke vind- eller vanntett, så den trenger en yttervott i vind og snø. 4,4 av 5 i 73 kundeomtaler hos Outnorth."),
          img="https://www.fjellsport.no/assets/blobs/Hestra7244321c4aa9350b17afa8819474a7962712b385-004b1043e6.jpeg", checked="2026-12-21", price="395 kr"),
        P("outnorth", "https://www.outnorth.com/no/herre/herreklaer/hansker-votter-og-vanter-herre/hverdagshansker-herre/black-diamond-waterproof-overmitts-smoke-FS526901", "Black Diamond Waterproof Overmitts",
          "Lette overtrekksvotter med tapede sømmer og trelags vanntett, pustende skallstoff (BD.Dry). Passer utenpå de fleste hansker og veier 94 g.",
          ("note", "Gjør en ullvott eller fleecehanske om til et vanntett lagsystem. Unisex."),
          img="https://www.fjellsport.no/assets/blobs/8b3038cff51992997c0260184240fb1cf2fe6ed2__02815-1d5a325fee.jpeg", checked="2026-12-14"),
        P("outnorth", "https://www.outnorth.com/no/turutstyr/annet-utstyr/magic-heat-rechargeable-warme-105210-P217-9976", "Relags Magic Heat (par)",
          "Gjenbrukbare håndvarmere med gel som blir varm når du knekker en liten metallbrikke inni. Lades opp igjen ved å koke dem i vann i rundt 15 minutter. Selges i par.",
          ("note", "Gelvarmere gir varme raskt, men holder kortere enn engangsvarmere med jernpulver. Fint i pausen eller på isen, legg dem i votten eller lomma."),
          img=F + "relags-magic-heat-rechargeable-warme-nocolour-86ccda86d7.jpeg", checked="2026-12-14"),
    ],
    "kjekt-a-ha-pa-hytta-vinter": [
        P("outnorth", "https://www.outnorth.com/no/turutstyr/lykter-lamper/lykter/urberg-lantern-classic-300-lm-black-P431-6531", "Urberg Lantern Classic 300 Lm",
          "Lanterne med opptil 320 lumen, dimmer, hvitt og oransje lys og innebygd oppladbart batteri. Tåler regn (IPX5).",
          ("note", "Oransje stemningslys varer i 23 til 196 timer, fullt hvitt lys i 4 til 15 timer. Batteriet gir mindre i kulde, så lad den i den varme delen av hytta."),
          img="https://www.fjellsport.no/assets/blobs/pl12116-pc294-urberg-lantern-classic-300-lm-black-04-cc31486a45.jpeg", checked="2026-12-14",
          pick={"no": "Mest lys", "en": "Most light"}, spec={"no": "320 lumen, opptil 196 t", "en": "320 lumens, up to 196 h"}),
        P("outnorth", "https://www.outnorth.com/no/turutstyr/lykter-lamper/lykter/black-diamond-moji-lantern-graphite", "Black Diamond Moji Lantern",
          "Liten lanterne med frostet glass, dimmer og dobbel krok til å henge den opp. 150 lumen og 72,5 gram uten batterier, IPX4.",
          ("buyers", "Kjøperne gir den 4,6 av 5 i 58 omtaler og trekker fram jevnt lys og liten størrelse."),
          img="https://www.fjellsport.no/assets/blobs/black-diamond-moji-lantern-graphite-ce3f32459a.jpeg", checked="2026-12-14",
          pick={"no": "Minst og lettest", "en": "Smallest and lightest"}, spec={"no": "150 lumen, 72,5 g", "en": "150 lumens, 72.5 g"}),
        P("outnorth", "https://www.outnorth.com/no/turutstyr/verktoy-redskap/okser/granfors-liten-klyvyxa", "Gränsfors Small Splitting Axe",
          "Smidd kløyvøks fra Sverige med 60 cm skaft og eggbeskytter i skinn, 1,6 kg. Til mellomstor ved.",
          ("note", "Kløyvøksen skal ikke brukes til å slå på en vedkile, og heller ikke som kile."),
          img="https://www.fjellsport.no/assets/blobs/151-6265b742b8-441-liten-klyv-full-e40749d16b.png", price="1 979 kr", checked="2026-12-21",
          pick={"no": "Best til ved", "en": "Best for firewood"}, spec={"no": "60 cm skaft, 1,6 kg", "en": "60 cm handle, 1.6 kg"}),
        P("outnorth", "https://www.outnorth.com/no/turutstyr/verktoy-redskap/sag/nordic-pocket-saw-orange", "Nordic Pocket Saw Original",
          "Lommesag med 65 cm sagkjede i varmebehandlet høykarbonstål og håndtak i nylon, 132 gram. Futteral til beltet følger med.",
          ("buyers", "Kjøperne gir den 4,2 av 5 i 24 omtaler."),
          img="https://www.fjellsport.no/assets/blobs/nordic-pocket-saw-11003-original-orange-9009c2e087.png", checked="2026-12-14",
          pick={"no": "Lettest verktøy", "en": "Lightest tool"}, spec={"no": "65 cm kjede, 132 g", "en": "65 cm chain, 132 g"}),
        P("outnorth", "https://www.outnorth.com/no/turutstyr/sikkerhet-beskyttelse/skredutstyr/skredspader/black-diamond-evac-7-shovel-ultra-blue", "Black Diamond Evac 7 Shovel",
          "Sammenleggbar spade med blad på 2,65 liter og teleskopskaft, 66,5 cm sammenslått og 94 cm utslått, 794 gram. Kan også brukes i hakkemodus.",
          ("note", "Laget som skredspade, men passer like godt til å måke fram døra og pipa når hyttespaden står fast i en fonn."),
          img="https://www.fjellsport.no/assets/blobs/black-diamond-evac-7-shovel-ultra-blue-e6056bda89.jpeg", checked="2026-12-14",
          pick={"no": "Best til snø", "en": "Best for snow"}, spec={"no": "2,65 L blad, 794 g", "en": "2.65 L blade, 794 g"}),
        P("outnorth", "https://www.outnorth.com/no/herre/herresko/tofler-herre/baffin-base-camp-toffel-sort", "Baffin Men's Base Camp",
          "Høy, isolert hyttetøffel med vanntett overdel, slitesterk såle og hurtigstramming. Rundt 150 gram per tøffel i størrelse XL.",
          ("note", "Holder varmen også på en kjapp tur ut etter ved. Ullsokker inni gjør den enda varmere."),
          img="https://www.fjellsport.no/assets/blobs/61310000-001-1-433991fa02.jpeg", checked="2026-12-14",
          pick={"no": "Varme føtter", "en": "Warm feet"}, spec={"no": "Ca. 150 g per tøffel", "en": "About 150 g per bootie"}),
    ],
    "beste-dunjakke-tur": [
        P("outnorth", "https://www.outnorth.com/no/herre/herreklaer/herrejakker/vinterjakker-herre/mountain-equipment-earthrise-hooded-mens-jacket-black-black-FS702072", "Mountain Equipment Earthrise Hooded Jacket (herre)",
          "Lett dunjakke med 155 g resirkulert dun på 700 fyllkraft og vannavvisende 20D-ytterstoff. Veier 390 g, har hjelmkompatibel hette og pakkes i en av håndlommene.",
          ("note", "Dunet utgjør rundt 40 prosent av vekta, mye for en så lett jakke. Smale gjennomsydde kamre holder vekta nede."),
          img=F + "skjermbilde-2026-09-22-kl-09-25-05-7671c42135.png", price="3 029 kr", checked="2026-12-21",
          pick={"no": "Beste allround", "en": "Best all-round"}, spec={"no": "155 g dun, 390 g", "en": "155 g down, 390 g"}),
        P("outnorth", "https://www.outnorth.com/no/dame/dameklaer/damejakker/dunjakker-dame/lette-dunjakker-dame/norrona-lyngen-down850-hood-w-s-indigo-night", "Norrøna Lyngen Down850 Hood (dame)",
          "Svært lett dunjakke til dame med dun på 850 fyllkraft. Veier 338 g, har hette med enhåndsjustering og plass til hjelm, og pakkes ned i en lomme.",
          ("note", "Norrøna kaller den sin letteste dunjakke med hette. Laget som isolasjonslag til skiturer og toppturer."),
          img=F + "norrona-women-s-lyngen-down850-hood-indigo-night-2512e5c929.jpeg", checked="2026-12-14",
          pick={"no": "Lettest", "en": "Lightest"}, spec={"no": "850 FP, 338 g", "en": "850 FP, 338 g"}),
        P("outnorth", "https://www.outnorth.com/no/herre/herreklaer/herrejakker/dunjakker-herre/lette-dunjakker-herre/fjallraven-expedition-pack-down-hoodie-m-navy", "Fjällräven Expedition Pack Down Hoodie (herre)",
          "Lett dunjakke med 90/10 gåsedun på 700 fyllkraft i gjennomsydde kanaler og syntetisk isolasjon over skuldrene. Veier 490 g og pakkes i egen lomme.",
          ("buyers", "Kjøperne gir den 4,7 av 5 i 55 omtaler."),
          img=F + "fjallraven-expedition-pack-down-hoodie-men-s-navy-44f25a06e2.jpeg", price="4 799 kr", checked="2026-12-21",
          pick={"no": "Best med sekk", "en": "Best with a pack"}, spec={"no": "700 FP, 490 g", "en": "700 FP, 490 g"}),
        P("outnorth", "https://www.outnorth.com/no/herre/herreklaer/herrejakker/vinterjakker-herre/mountain-equipment-lightline-mens-jacket-black-FS628162", "Mountain Equipment Lightline Jacket (herre)",
          "Varm dunjakke med 296 g andedun på 700 fyllkraft under et vindtett og vannavstøtende ytterstoff. Isolert, avtagbar hette og toveis glidelås med isolert klaff. Veier 740 g.",
          ("buyers", "Kjøperne gir den 4,9 av 5 i 12 omtaler."),
          img=F + "1952x1000-1-6b159f692f.jpeg", price="4 539 kr", checked="2026-12-21",
          pick={"no": "Best i kulda", "en": "Best in the cold"}, spec={"no": "296 g dun, 740 g", "en": "296 g down, 740 g"}),
        P("outnorth", "https://www.outnorth.com/no/dame/dameklaer/damejakker/vinterjakker-dame/haglofs-rosson-down-hood-women-chalk-beige-616770", "Haglöfs Rosson Down Hood (dame)",
          "Varm jakke til dame med dun på 600 fyllkraft og syntetisk isolasjon (MIMIC Silver), under slitesterkt Pertex Quantum ripstop. Løs passform med raglanermer, 886 g.",
          ("buyers", "Kjøperne gir den 4,9 av 5 i 21 omtaler."),
          img=F + "6074685s9-st-nm-fr-1-w1-own-d9909bea10.jpeg", checked="2026-12-14",
          pick={"no": "Best i fuktig vær", "en": "Best in damp weather"}, spec={"no": "600 FP + syntetisk, 886 g", "en": "600 FP + synthetic, 886 g"}),
        P("outnorth", "https://www.outnorth.com/no/dame/dameklaer/damejakker/dunjakker-dame/lette-dunjakker-dame/mammut-women-s-trovat-down-in-hooded-jacket-black-FS681432", "Mammut Trovat Down IN Hooded Jacket (dame)",
          "Lett dunjakke til dame med 118 g 80/20 andedun på 700 fyllkraft og vind- og vannavvisende Pertex Quantum. Høy krage og fleecefôrede lommer, 393 g.",
          ("note", "Fast hette og ingen stramming i nederkanten, så den skjermer mindre i sterk vind enn de dyreste jakkene."),
          img=F + "1013-03380-0001-main-f8c32cfb70.jpeg", checked="2026-12-14",
          pick={"no": "Rimeligst", "en": "Best value"}, spec={"no": "700 FP, 393 g", "en": "700 FP, 393 g"}),
    ],
    "fjellvettreglene-forklart": [
        P("outnorth", "https://www.outnorth.com/no/turutstyr/annet-utstyr/kompass/silva-compass-expedition-619833", "Silva Expedition",
          "Klassisk platekompass med kartskalaer for 1:25 000, 1:40 000 og 1:50 000, forstørrelsesglass, selvlysende markeringer og justering for misvisning. Helningskortet kan brukes til å vurdere bratthet i skredterreng.",
          ("review", "Advnture kalte Expedition originalen blant platekompassene og fortsatt et av de beste, med en nål som roer seg raskt og praktiske skalaer. Minus for en enkel snor og en ring som ikke er den letteste å gripe."),
          ("Advnture", "https://www.advnture.com/reviews/silva-expedition-type-4"),
          img=F + "silva-compass-expedition-nocolour-44ca077352.jpeg", checked="2026-12-21", price="599 kr"),
    ],
    "hvor-tykk-ma-isen-vaere": [
        P("outnorth", "https://www.outnorth.com/no/turutstyr/fiskeutstyr/fisketilbehor/royal-viking-x-150mm-70817-P206-5324", "iFish Royal Viking X 150mm",
          "Manuelt isbor med 150 mm kutter og 60 cm spiral. Håndtaket justeres i fem posisjoner og gir en boredybde på 82 til 121 cm.",
          ("note", "Et isbor er den sikreste måten å få et tall på istykkelsen. Bor prøvehull jevnlig utover, særlig ved skillelinjer."),
          img="https://www.fjellsport.no/assets/blobs/ifish-royal-viking-x-150mm-onecolour-276b1d0126.jpeg", price="631 kr", checked="2026-12-21",
          pick={"no": "Måle istykkelse"}, spec={"no": "150 mm bor, 82–121 cm"}),
        P("outnorth", "https://www.outnorth.com/no/turutstyr/fiskeutstyr/isfiske/isdubb-48921-P201-0040", "Isvidda Isdubb",
          "Ispigger med kraftige gummihåndtak som gir godt grep også når de er våte, justerbar nakkerem og fløyte.",
          ("buyers", "Snitt 3,8 av 5 i 33 kundeomtaler hos Outnorth."),
          img="https://www.fjellsport.no/assets/blobs/isvidda-isdubb-black-red-a8f6df1236.jpeg", checked="2026-12-14"),
        P("outnorth", "https://www.outnorth.com/no/varemerker/snowline/chainsen-pro-brodder-snowline-45-48-sort", "Snowline Chainsen Pro",
          "Kraftige brodder med kjetting og tenner under forfot og hæl. Strikken går rundt skoen, så de passer på det meste fra joggesko til støvler.",
          ("note", "Blank stålis er den sterkeste isen, men også den glatteste. Brodder gjør det tryggere å gå, bore og måle."),
          img="https://www.fjellsport.no/assets/blobs/snowline-pro-result-eda631ef72.jpeg", checked="2026-12-14",
          pick={"no": "Godt feste"}, spec={"no": "Kjetting, 1 cm lange tenner"}),
        P("outnorth", "https://www.outnorth.com/no/turutstyr/skoyter-tilbehor/skoytetilbehor/ice-prod-112716-P308-6874", "Zandstra Ice Prod",
          "Isstav med skaft i tre, spiss av herdet stål og justerbar håndleddsreim. Treskaftet flyter hvis det havner i vannet.",
          ("note", "Slå hardt i isen foran deg der du er usikker. Går spissen gjennom, er isen for svak. Skistaver gir ikke samme svar."),
          img=F + "zandstra-ice-prod-green-b526bc6b86.jpeg", checked="2026-12-14"),
        P("outnorth", "https://www.outnorth.com/no/turutstyr/skoyter-tilbehor/skoytetilbehor/zandstra-rednings-kasteline-25-meter-med-lodd", "Zandstra Safety Line",
          "Redningsline på 23 meter med lodd i enden, så den er lett å kaste til noen som har gått gjennom isen. Veier 750 g.",
          ("note", "Øv på kastet hjemme før turen. Den som er i vannet, bør få lina over seg, ikke foran seg."),
          img=F + "zandstra-saftey-line-nocolour-6d56357eed.jpeg", checked="2026-12-14",
          pick={"no": "Redde andre"}, spec={"no": "23 m line, 750 g"}),
    ],
    "brenner-i-kulda": [
        P("outnorth", "https://www.outnorth.com/no/turutstyr/lage-mat-spise/stormkjokken/multifuelbrenner/primus-omnifuel-ii-with-fuel-bottle", "Primus OmniFuel II med brenselflaske",
          "Multifuelbrenner som går på gass, bensin, parafin og diesel, med 3000 W effekt. Leveres med brenselflaske, pumpe, vindskjerm, varmereflektor og multiverktøy med rensenål. Flammen reguleres med et eget håndtak som kan brukes med hansker.",
          ("note", "Bygget for fire sesonger og en trygg vinterbrenner fordi pumpen gir trykk uansett temperatur. Får 4,5 av 5 i 118 kundeomtaler hos Outnorth."),
          img="https://www.fjellsport.no/assets/blobs/primus-omnifuel-ii-with-bottle-pouch-nocolour-537c53c3b4.png", checked="2026-12-21", price="3 499 kr"),
        P("outnorth", "https://www.outnorth.com/no/turutstyr/lage-mat-spise/stormkjokken/gassbrenner/primus-omnilite-titan", "Primus OmniLite Ti med brenselflaske",
          "Mindre og lettere søster av OmniFuel, med vindskjerm og kjelestøtte i titan. Brenneren veier 239 g, eller 341 g med pumpe, og leveres med 0,35-liters brenselflaske og oppbevaringspose.",
          ("note", "Bruker mindre drivstoff enn OmniFuel og passer når vekta teller. Får 4,7 av 5 i 15 kundeomtaler hos Outnorth."),
          img="https://www.fjellsport.no/assets/blobs/primus-omnilite-ti-bottle-pouch-onecolour-7ac3bd97fa.jpeg", checked="2026-12-21", price="3 999 kr"),
        P("outnorth", "https://www.outnorth.com/no/turutstyr/lage-mat-spise/stormkjokken/gassbrenner/primus-express-spider-ii", "Primus Express Spider II",
          "Gassbrenner med slange, slik at brenneren står lavt og stødig og gassboksen står for seg selv. Veier 200 g, gir 2000 W og leveres med varmereflektor og pose.",
          ("note", "Outnorth oppgir den til tre sesonger. Får 4,8 av 5 i 44 kundeomtaler hos Outnorth."),
          img="https://www.fjellsport.no/assets/blobs/328485-express-spider-1-productimages-a0c7ccb9b3.png", checked="2026-12-21", price="1 149 kr"),
    ],
    "pakkeliste-skiferie": [
        P("outnorth", "https://www.outnorth.com/no/turutstyr/sikkerhet-beskyttelse/hjelmer/skihjelmer/salomon-junior-s-orka-visor-white-FS728613", "Salomon Orka Visor (junior)",
          "Alpinhjelm til barn med integrert, utskiftbart visir i kategori 2, så barnet slipper egne skibriller. Størrelse 49–53 cm, 435 g, justeres med hjul bak og har uttakbart, vaskbart fôr. Godkjent etter EN 1077.",
          ("note", "Visiret beskytter også tennene. Hjelmen har ikke rotasjonsbeskyttelse."),
          img="https://www.fjellsport.no/assets/blobs/l45433300-0-vir-orka-visor-white-b4094daf2a.png", checked="2026-12-15"),
        P("outnorth", "https://www.outnorth.com/no/turutstyr/sikkerhet-beskyttelse/hjelmer/skihjelmer/giro-spur-jr-mips-mat-black-FS724642", "Giro Spur Mips (junior)",
          "Lett alpinhjelm til barn med Mips, et lag som skal redusere rotasjonskreftene mot hodet ved et fall. Veier 360 g, har ventilasjon og justering som kan brukes med hansker, og passer med Giro-skibriller. Godkjent etter EN 1077.",
          img="https://www.fjellsport.no/assets/blobs/41159-255-2-68c00563e1.png", checked="2026-12-15"),
        P("outnorth", "https://www.outnorth.com/no/turutstyr/briller-kikkerter/skibriller/salomon-lumi-access-black-449589", "Salomon Lumi Access (barn)",
          "Skibriller til barn 6–11 år med speilglass i kategori 2 for vanlige lysforhold, 100 % UV-filter, antiduggbehandling og utskiftbart glass. Veier 110 g og kan brukes over vanlige briller.",
          ("note", "Har 25 kundeomtaler hos Outnorth."),
          img="https://www.fjellsport.no/assets/blobs/png-2000px-max-72dpi-kopiera-00746e7ff8.jpeg", price="395 kr", checked="2026-12-21"),
        P("outnorth", "https://www.outnorth.com/no/varemerker/buff/buff-hals-jr-wool-plain-solid-black", "Buff Lightweight Merino Wool Tubular (barn)",
          "Tynn hals i 100 % merinoull (125 g/m²) til barn fra 4 til 12 år. Sitter tett rundt halsen og kan trekkes opp over hake og nese, uten løse ender som kan sette seg fast i heisen.",
          ("note", "Merinoull holder på varmen selv om den blir litt fuktig av pust og snø, og halsen er tynn nok til å ligge under jakkekragen."),
          img="https://www.fjellsport.no/assets/blobs/buff-lightweight-merino-wool-tubular-junior-solid-black-e6dd096ac8.jpeg", checked="2026-12-21"),
    ],
    "beste-turdingser": [
        P("outnorth", "https://www.outnorth.com/no/varemerker/petzl/petzl-nao-rl-black", "Petzl Nao RL",
          "Oppladbar hodelykt med Reactive Lighting, der en sensor justerer lysstyrken etter hva du ser på. Gir opptil 1500 lumen, veier 145 g, har 3200 mAh-batteri som lades med USB-C på 3,5 timer, og er vannavvisende etter IPX4. Rødt baklys og reflekterende hodebånd.",
          ("note", "Varer minst 5 timer i Reactive Lighting-modus. Har 19 kundeomtaler hos Outnorth."),
          img="https://www.fjellsport.no/assets/blobs/petzl-nao-rl-black-f3ac7aee7a.jpeg", price="1 675 kr", checked="2026-12-21",
          pick={"no": "Smartest lys", "en": "Smartest light"}, spec={"no": "1500 lumen, 145 g", "en": "1,500 lumens, 145 g"}),
        P("outnorth", "https://www.outnorth.com/no/varemerker/lumonite/compass-142241-P342-7539", "Lumonite Compass",
          "Robust oppladbar hodelykt som også kan brukes som lommelykt. Gir opptil 1250 lumen (produsentens tall) med fem moduser, veier 155 g og er tett mot støv og vann etter IP69. Over 8 timer på 240 lumen, og lades med magnetlader.",
          ("note", "Oppgitt driftstemperatur fra -30 til +40 °C. Har 199 kundeomtaler hos Outnorth."),
          img="https://www.fjellsport.no/assets/blobs/lumonite-compass-black-fa112917af.jpeg", checked="2026-12-21",
          pick={"no": "Best i kulda", "en": "Best in the cold"}, spec={"no": "1250 lumen, ned til -30 °C", "en": "1,250 lumens, down to -30 °C"}, price="599 kr"),
        P("outnorth", "https://www.outnorth.com/no/varemerker/biolite/biolite-charge-80-pd-grey-orange", "BioLite Charge 80 PD",
          "Powerbank på 20 000 mAh (ifølge BioLite) med én USB-C og to USB-A, inntil 18 W. Veier knapt 0,5 kg og lades fullt på rundt 4 timer via USB-C.",
          ("note", "BioLite oppgir den til -20 °C."),
          img="https://www.fjellsport.no/assets/blobs/biolite-charge-80-pd-grey-orange-89ec71131d.jpeg", price="999 kr", checked="2026-12-21",
          pick={"no": "Beste powerbank", "en": "Best power bank"}, spec={"no": "20 000 mAh, 18 W", "en": "20,000 mAh, 18 W"}),
        P("outnorth", "https://www.outnorth.com/no/varemerker/gp-batterier/gp-powerbank-m2-10000-mah-152873-140900-P326-0131", "GP Powerbank M2 10 000 mAh",
          "Liten powerbank på 10 000 mAh med USB- og USB-C-utgang og inntil 22,5 W. Veier 320 g og måler 13,3 x 6,7 x 1,5 cm.",
          img="https://www.fjellsport.no/assets/blobs/gp-batterier-gp-powerbank-m2-10000-mah-black-cfd0485dc8.png", checked="2026-12-16",
          pick={"no": "Rimeligst", "en": "Cheapest"}, spec={"no": "10 000 mAh, 320 g", "en": "10,000 mAh, 320 g"}),
        P("outnorth", "https://www.outnorth.com/no/varemerker/urberg/urberg-solar-panel-28w-black-beauty-507-0001", "Urberg Solar Panel 28W",
          "Sammenleggbart solcellepanel med fire paneler på til sammen 28 W og to USB-utganger. Veier 572 g, brettes til 16 x 31 cm og har øyne for feste på sekken og en skjerm som viser ladeeffekten.",
          ("note", "Har 34 kundeomtaler hos Outnorth."),
          img="https://www.fjellsport.no/assets/blobs/pl10629-pc289-urberg-solar-panel-28w-black-beauty-main-19f73d832f.jpeg", checked="2026-12-16",
          pick={"no": "Strøm på langtur", "en": "Power on long trips"}, spec={"no": "28 W, 572 g", "en": "28 W, 572 g"}),
        P("outnorth", "https://www.outnorth.com/no/varemerker/suunto/suunto-race-s-black-P438-7402", "Suunto Race S",
          "Lett GPS-klokke på 60 g med AMOLED-berøringsskjerm og gratis kart du kan bruke uten dekning. Opptil 30 timer med GPS på flere frekvensbånd og opptil 120 timer i turmodus. Vanntett til 5 ATM.",
          ("note", "Har 14 kundeomtaler hos Outnorth."),
          img="https://www.fjellsport.no/assets/blobs/suunto-race-s-all-black-ss051013000-perspective-quarter-c36-new-year-fireworks-defc3a7c86.jpeg", price="2 690 kr", checked="2026-12-21",
          pick={"no": "Beste GPS-klokke", "en": "Best GPS watch"}, spec={"no": "30 t GPS, 60 g", "en": "30 h GPS, 60 g"}),
    ],
    "pakkeliste-topptur-ski": [
        P("outnorth", "https://www.outnorth.com/no/varemerker/pieps/pieps-set-powder-bt-329-3137", "PIEPS Set Powder BT",
          "Komplett skredsett med skredsøker, søkestang og spade. Søkeren har tre antenner og 60 meters søkebredde, søkestanga er 260 cm, og spaden er 94 cm lang. Hele settet veier 1155 g (søker 220 g, søkestang 295 g, spade 640 g).",
          ("note", "Leveres med bæresele og tre AAA-batterier. Har 10 kundeomtaler hos Outnorth."),
          img="https://www.fjellsport.no/assets/blobs/pieps-pieps-set-powder-bt-translucent-blue-7d931b8a1e.png", price="2 995 kr", checked="2026-12-21"),
        P("outnorth", "https://www.outnorth.com/no/varemerker/bca/bca-dozer-1t-shovel-blue-bla", "BCA Dozer 1T",
          "Skredspade med blad i varmebehandlet aluminium og skaft som kan trekkes ut fra 59 til 76 cm. Veier 545 g.",
          img="https://www.fjellsport.no/assets/blobs/bca-dozer-1t-avalanche-shovel-blue-042411e403.jpeg", checked="2026-12-17"),
        P("outnorth", "https://www.outnorth.com/no/turutstyr/sikkerhet-beskyttelse/skredutstyr/sokestang/pieps-aluminium-probe-260-329-3135", "PIEPS Alu 260 Sport",
          "Søkestang i seks deler, 260 cm lang og 12,5 mm tykk. Veier 295 g og foldes sammen til sekken.",
          img="https://www.fjellsport.no/assets/blobs/pieps-pieps-alu-260-sport-black-a16ab427e4.png", checked="2026-12-17"),
        P("outnorth", "https://www.outnorth.com/no/turutstyr/ski/skitilbehor/g3-alpinist-universal-130mm-climbing-skins-red-FS728552", "G3 Alpinist Universal 130 mm",
          "Universalfeller i nylon, 130 mm brede, som skjæres til etter skiene. Tuppfestet kan vris og høydejusteres, og bak er det en justerbar gummistropp. Fire lengder dekker ski fra 150 til 199 cm.",
          ("review", "OutdoorGearLab testet den forrige versjonen og ga den 74 av 100: festene sitter godt på nesten alle ski, og fellene er slitesterke. Ulempene var dårligere glid enn mohair- og blandingsfeller, vekt over snittet og at det satte seg mye snø under dem i testen."),
          ("OutdoorGearLab", "https://www.outdoorgearlab.com/reviews/snow-sports/climbing-skins/g3-alpinist"),
          img="https://www.fjellsport.no/assets/blobs/alpinist-universal-climbing-skins-skins-5953699-1800x1800-a53d67635b.jpeg", price="2 199 kr", checked="2026-12-21"),
        P("outnorth", "https://www.outnorth.com/no/turutstyr/sikkerhet-beskyttelse/skredutstyr/skredsekker/black-diamond-jetforce-pro-pack-25l-red", "Black Diamond JetForce Pro 25 L",
          "Skredsekk på 25 liter med elektrisk vifte i stedet for gasspatron. Batteriet gir fire utløsninger per lading og virker ned til -30 °C, så du kan øve med ekte utløsning. Veier 2,9–3,0 kg og har eget rom for spade og søkestang.",
          ("review", "Switchback Travel satte den øverst blant skredsekkene: lett å øve med, flere utløsninger per lading, god bæring og gjennomtenkt oppbevaring. Minusene er høy pris og vekt, lang ladetid, og at glidelåsen rundt ballongen kan gå opp når sekken er overfylt."),
          ("Switchback Travel", "https://www.switchbacktravel.com/reviews/black-diamond-jetforce-pro"),
          img="https://www.fjellsport.no/assets/blobs/681322-red0-jetforce-pro-pack-25l-red-01-set1-a3fa0dbaec.png", checked="2026-12-21"),
    ],
    "beste-votter-vinter": [
        P("outnorth", "https://www.outnorth.com/no/herre/herreklaer/hansker-votter-og-vanter-herre/skihansker-herre/hestra-army-leather-heli-ski-mitt-rod-12", "Hestra Army Leather Heli Ski Mitt",
          "Skivott med håndflate i geiteskinn (Army Leather), ytterstoff i tre lag polyester og avtagbar innervott med G-Loft-isolasjon. Lang mansjett som går utenpå jakka.",
          ("review", "Fikk toppkarakter for varme og slitestyrke, men håndflaten kan trekke fuktighet etter lang tid i vått vær."), ("OutdoorGearLab", "https://outdoorgearlab.com/reviews/snow-sports/ski-gloves/hestra-army-leather-heli-ski-mitt"),
          img="https://www.fjellsport.no/assets/blobs/hestra-army-leather-heli-ski-mitt-red-a7eea8be84.png", price="1 600 kr", checked="2026-12-21",
          pick={"no": "Beste totalt", "en": "Best overall"}, spec={"no": "10 av 10 for varme hos OutdoorGearLab", "en": "10 of 10 for warmth at OutdoorGearLab"}),
        P("outnorth", "https://www.outnorth.com/no/varemerker/black-diamond/black-diamond-w-mercury-mitts-black-FS526900", "Black Diamond Mercury Mitts (dame)",
          "Varm skinnvott med avtagbar innervott med 170 g PrimaLoft Gold på håndbaken, håndflate i geiteskinn, vanntett BD.Dry-innlegg og fleecefôr. Veier 243 g.",
          ("note", "Black Diamond oppgir et temperaturområde fra -18 ned mot -26 °C."),
          img="https://www.fjellsport.no/assets/blobs/801024_0002_W%20MERCURY%20MITTS_BLACK_01_-c20e63bcca.jpeg", checked="2026-12-18",
          pick={"no": "Best i sterk kulde", "en": "Best in hard cold"}, spec={"no": "170 g PrimaLoft, ned mot -26 °C", "en": "170 g PrimaLoft, down to -26 °C"}),
        P("outnorth", "https://www.outnorth.com/no/varemerker/hestra/hestra-moon-light-mitt-svart-12", "Hestra Moon Light Mitt",
          "Lett, varm vott med PrimaLoft Gold-isolasjon, skinn på slitestedene og ytterstoff i ripstop-polyamid. Børstet polyesterfôr.",
          ("note", "Hestra gir den varmenivå 7 av 8 og oppgir at den ikke er vanntett. Har 19 kundeomtaler hos Outnorth."),
          img="https://www.fjellsport.no/assets/blobs/hestra-moon-light-mitt-black-662707869b.jpeg", price="895 kr", checked="2026-12-21",
          pick={"no": "Lett og varm", "en": "Light and warm"}, spec={"no": "Varmenivå 7 av 8 (Hestra)", "en": "Warmth level 7 of 8 (Hestra)"}),
        P("outnorth", "https://www.outnorth.com/no/varemerker/kari-traa/kari-traa-women-s-rilda-down-mitten-black-FS190746", "Kari Traa Rilda Down Mitten (dame)",
          "Dunvott til dame fylt med 90 % dun og 10 % fjær, med ytterstoff i polyester og vannavvisende behandling uten fluorkarboner.",
          img="https://www.fjellsport.no/assets/blobs/611341_black_product_1-7129091b3f.jpeg", price="449 kr", checked="2026-12-21",
          pick={"no": "Rimeligst", "en": "Cheapest"}, spec={"no": "90 % dun", "en": "90% down"}),
        P("outnorth", "https://www.outnorth.com/no/varemerker/varg/unisex-vargon-wool-mittens-138155-FS424908", "Varg Vargön Wool Mittens",
          "Strikket unisexvott i 60 % resirkulert ull, uten fôr. Varm også når den er litt fuktig, og fin som innervott under en vindtett overvott.",
          img="https://www.fjellsport.no/assets/blobs/varg-unisex-vargon-wool-mittens-off-white-cd5fadf19f.jpeg", checked="2026-12-18",
          pick={"no": "Best i ull", "en": "Best in wool"}, spec={"no": "60 % resirkulert ull", "en": "60% recycled wool"}),
    ],
}


def img(p):
    """The card image: the entry's own img, else the Tradeinn image built from the URL, else none."""
    if p.get("img"):
        return p["img"]
    url = p["url"]
    if "tradeinn.com/" not in url:
        return None
    parts = url.rstrip("/").split("/")
    slug, pid = parts[-3], parts[-2]
    return f"https://www.tradeinn.com/f/{pid[:5]}/{pid}/{slug}.webp"


L = {
    "en": dict(pk_h="Our picks", pk_cols=("Pick", "Product", "Key figures", "Price", ""), pk_btn="See price", pk_more="More about each product further down.",
               h="Where to buy", btn="See price at {shop}", ad="Affiliate link", review="What reviewers say", notel="Good to know", buyers="What buyers say", price="About {price} (checked {date})",
               note="Affiliate links: we may earn a commission. Prices include VAT for buyers in the EU. Buyers outside the EU, including Norway, may pay VAT, duty and fees on delivery."),
    "no": dict(pk_h="Våre valg", pk_cols=("Valg", "Produkt", "Nøkkeltall", "Pris", ""), pk_btn="Se pris", pk_more="Mer om hvert produkt lenger ned.",
               h="Hvor kan du kjøpe", btn="Se pris hos {shop}", ad="Annonselenke", review="Dette sier testene", notel="Verdt å vite", buyers="Dette sier kjøperne",
               note="Annonselenker: vi kan få provisjon. Du betaler det samme.", price="Ca. {price} (sjekket {date})"),
}


def _items(lang, slug_no):
    return [p for p in PRODUCTS.get(slug_no, []) if SHOPS[p["shop"]]["link"] and lang in SHOPS[p["shop"]]["langs"]]


def _href(p, slug_no, lang):
    s = SHOPS[p["shop"]]
    url = p["url"]
    target = url[len(s["strip"]):] if s.get("strip") and url.startswith(s["strip"]) else url
    return s["link"].format(url=quote(target, safe=""), sub=f"{slug_no}-{lang}")


def _fresh_price(p):
    """(price, date) when the price was checked within 14 days, else None."""
    if p.get("price") and p.get("checked"):
        import datetime as _d
        d = _d.date.fromisoformat(p["checked"])
        if (_d.date.today() - d).days <= 14:
            return p["price"], d
    return None


def picks(lang, slug_no, prefix=""):
    """Comparison table of the products that have a pick label, shown near the top of a buying guide."""
    items = [p for p in _items(lang, slug_no) if p.get("pick") and lang in p["pick"]]
    if not items:
        return ""
    t = L[lang]
    rows = []
    for p in items:
        fp = _fresh_price(p)
        price = escape(fp[0]) if fp else "–"
        spec = escape((p.get("spec") or {}).get(lang, ""))
        rows.append(f'<tr><td class="pk-pick">{escape(p["pick"][lang])}</td><td class="pk-name">{escape(p["name"])}</td>'
                    f'<td>{spec}</td><td class="pk-price">{price}</td>'
                    f'<td><a class="pk-btn" href="{escape(_href(p, slug_no, lang))}" rel="sponsored nofollow noopener" target="_blank">{t["pk_btn"]}</a>'
                    f'<span class="adlabel">{t["ad"]}</span></td></tr>')
    head = "".join(f"<th>{c}</th>" for c in t["pk_cols"])
    return (f'<section class="picks"><h2>{t["pk_h"]}</h2><div class="pk-wrap"><table><thead><tr>{head}</tr></thead>'
            f'<tbody>{"".join(rows)}</tbody></table></div><p class="pnote">{t["pk_more"]}</p></section>')


def _card(p, slug_no, lang):
    t, s = L[lang], SHOPS[p["shop"]]
    href = _href(p, slug_no, lang)
    im = img(p)
    pic = f'<img class="pimg" src="{escape(im)}" alt="{escape(p["name"])}" loading="lazy" width="400" height="400">' if im else ""
    pr = ""
    fp = _fresh_price(p)
    if fp:
        pr = f'<p class="pprice">{escape(t["price"].format(price=fp[0], date=f"{fp[1].day}.{fp[1].month}."))}</p>'
    say = ""
    if p["say"]:
        kind, text = p["say"]
        srcl = f' <a href="{escape(p["src"][1])}" target="_blank" rel="noopener">{escape(p["src"][0])}</a>' if p["src"] else ""
        say = f'<p class="psay"><strong>{t[{"review": "review", "buyers": "buyers"}.get(kind, "notel")]}:</strong> {escape(text)}{srcl}</p>'
    return (f'<div class="pcard">{pic}'
            f'<h3>{escape(p["name"])}</h3><p class="pdesc">{escape(p["desc"])}</p>{pr}{say}'
            f'<a class="pbtn" href="{escape(href)}" rel="sponsored nofollow noopener" target="_blank">{t["btn"].format(shop=s["name"])}</a>'
            f'<span class="adlabel">{t["ad"]}</span></div>')


def cards(lang, slug_no, prefix=""):
    items = _items(lang, slug_no)
    if not items:
        return ""
    t = L[lang]
    out = [_card(p, slug_no, lang) for p in items]
    return f'<section class="products"><h2>{t["h"]}</h2><div class="pgrid">{"".join(out)}</div><p class="pnote">{t["note"]}</p></section>'

SHOP_L = {
    "no": dict(lead="Utvalgte produkter fra guidene våre, samlet på ett sted. Du handler direkte hos nettbutikken.",
               resp_h="Hvem du handler hos",
               resp="Nordic Trail Gear selger ikke varer selv. Når du klikker «Se pris», kommer du til nettbutikken, og det er nettbutikken som er selger. "
                    "Bestilling, betaling, levering, angrerett, retur og reklamasjon avtaler du med butikken, og spørsmål om et kjøp sendes dit.",
               shops="Butikker", count="{n} produkter"),
    "en": dict(lead="Selected products from our guides, gathered in one place. You buy directly from the store.",
               resp_h="Who you buy from",
               resp="Nordic Trail Gear does not sell anything itself. When you click “See price”, you go to the store, and the store is the seller. "
                    "Ordering, payment, delivery, cancellation, returns and complaints are between you and the store, so send any questions about a purchase there.",
               shops="Stores", count="{n} products"),
}


def shop(lang, groups):
    """The shop page: every product from the guides, grouped. groups = [(heading, [guide slugs])]. Each product appears once."""
    t, s = L[lang], SHOP_L[lang]
    seen, secs, names = set(), [], set()
    for heading, slugs in groups:
        out = []
        for slug in slugs:
            for p in _items(lang, slug):
                if p["url"] in seen:
                    continue
                seen.add(p["url"]); names.add(SHOPS[p["shop"]]["name"])
                out.append(_card(p, slug, lang))
        if out:
            secs.append(f'<section class="products shopgrp"><h2>{escape(heading)}</h2><div class="pgrid">{"".join(out)}</div></section>')
    intro = (f'<p class="lede">{s["lead"]}</p><div class="shopinfo"><h2>{s["resp_h"]}</h2><p>{s["resp"]}</p>'
             f'<p><strong>{s["shops"]}:</strong> {escape(", ".join(sorted(names)))} · {s["count"].format(n=len(seen))}</p>'
             f'<p class="pnote">{t["note"]}</p></div>')
    return intro + "".join(secs)
