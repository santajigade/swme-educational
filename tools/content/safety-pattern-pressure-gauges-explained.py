META = {
    "category": "pressure-measurement-guides",
    "title": "Safety Pattern Pressure Gauges Explained (EN 837 S3)",
    "keyword": "safety pattern pressure gauge",
    "subtitle": "The EN 837 safety codes S1, S2 and S3, when a gas service needs a solid baffle wall, how ASME B40.100 solid front cases compare, three real gauges side by side and the installation errors that defeat the blowout back",
    "meta_title": "Safety Pattern Pressure Gauges Explained (EN 837 S3)",
    "meta_description": "Safety pattern pressure gauges: EN 837 S1, S2 and S3 codes, the 25 bar gas rule, ASME solid front cases, product comparison and installation mistakes.",
    "summary": "What S1, S2 and S3 mean on a pressure gauge, when EN 837 guidance calls for S3, how a solid front case works and how to install one so the blowout back can do its job.",
    "card_title": "Safety Pattern Gauges (EN 837 S3)",
    "author": "SWME Technical Staff",
    "published": "2026-12-14",
    "status": "published",
    "sort_order": 19,
    "thumbnail": "thumbnail.webp",
}

_C = "#5f3dc4"
_BG = "#f3f0ff"
_TX = "#3b2a8c"
_SVG = (
    '<defs><marker id="sp" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto">'
    '<path d="M0,0 L10,5 L0,10 z" fill="#c92a2a"/></marker></defs>'
    # case outline
    f'<rect x="250" y="70" width="300" height="220" rx="10" fill="#fff" stroke="#495057" stroke-width="3"/>'
    # window (front, left)
    f'<rect x="236" y="80" width="14" height="200" fill="#d0ebff" stroke="#1864ab" stroke-width="2"/>'
    # dial
    f'<rect x="262" y="84" width="8" height="192" fill="#e9ecef" stroke="#868e96" stroke-width="1.5"/>'
    # pointer
    f'<line x1="256" y1="180" x2="256" y2="130" stroke="#212529" stroke-width="2"/>'
    # solid baffle wall
    f'<rect x="300" y="72" width="14" height="216" fill="{_C}"/>'
    # bourdon tube (curved shape)
    f'<path d="M 420 290 C 420 140, 340 120, 360 200" fill="none" stroke="#e67700" stroke-width="7" stroke-linecap="round"/>'
    # socket
    f'<rect x="405" y="290" width="30" height="45" fill="#adb5bd" stroke="#495057" stroke-width="2"/>'
    # blowout back
    f'<rect x="550" y="90" width="12" height="180" fill="#c92a2a"/>'
    f'<line x1="575" y1="180" x2="660" y2="180" stroke="#c92a2a" stroke-width="3" marker-end="url(#sp)"/>'
    f'<line x1="575" y1="140" x2="650" y2="115" stroke="#c92a2a" stroke-width="3" marker-end="url(#sp)"/>'
    f'<line x1="575" y1="220" x2="650" y2="245" stroke="#c92a2a" stroke-width="3" marker-end="url(#sp)"/>'
    # clearance
    f'<line x1="680" y1="70" x2="680" y2="290" stroke="#868e96" stroke-width="2" stroke-dasharray="6 5"/>'
    f'<text x="690" y="185" font-size="13" fill="#495057">at least</text>'
    f'<text x="690" y="203" font-size="13" fill="#495057">20 mm free</text>'
    # labels
    f'<text x="60" y="120" font-size="14" font-weight="600" fill="#1864ab">Safety glass</text>'
    f'<text x="60" y="138" font-size="13" fill="#495057">window</text>'
    f'<line x1="150" y1="128" x2="234" y2="128" stroke="#1864ab" stroke-width="1.5"/>'
    f'<text x="60" y="210" font-size="14" font-weight="600" fill="#495057">Dial and</text>'
    f'<text x="60" y="228" font-size="14" font-weight="600" fill="#495057">pointer</text>'
    f'<line x1="135" y1="218" x2="262" y2="218" stroke="#868e96" stroke-width="1.5"/>'
    f'<text x="307" y="50" text-anchor="middle" font-size="14" font-weight="600" fill="{_TX}">Solid baffle wall</text>'
    f'<line x1="307" y1="56" x2="307" y2="72" stroke="{_C}" stroke-width="1.5"/>'
    f'<text x="395" y="105" text-anchor="middle" font-size="14" font-weight="600" fill="#a35400">Bourdon tube</text>'
    f'<text x="556" y="50" text-anchor="middle" font-size="14" font-weight="600" fill="#c92a2a">Blowout back</text>'
    f'<line x1="556" y1="56" x2="556" y2="90" stroke="#c92a2a" stroke-width="1.5"/>'
    f'<text x="420" y="355" text-anchor="middle" font-size="13" fill="#495057">Process connection</text>'
    f'<text x="120" y="320" text-anchor="middle" font-size="14" font-weight="600" fill="{_TX}">Operator reads</text>'
    f'<text x="120" y="338" text-anchor="middle" font-size="14" font-weight="600" fill="{_TX}">from the front</text>'
)

BODY = [
    takeaways([
        "EN 837 marks the safety design of a gauge case as S1, S2 or S3. S3 has a solid baffle wall between the measuring element and the dial plus a blowout back.",
        "WIKA's reading of EN 837 2 gives S1 for gas ranges up to 25 bar and S3 above 25 bar. Liquids with no case filling need no safety version.",
        "For oxygen and acetylene, AFRISO's EN 837 2 selection guide allows only S2 and S3 gauges.",
        "ASME B40.100 calls the equivalent design a solid front case, supplied with a pressure relief back.",
        "The blowout back only works with free space behind it. ICS quotes at least 20 mm in WIKA's operating instructions.",
    ]),
    p("A Bourdon tube that splits on gas service releases its stored energy inside the case. A <strong>safety pattern pressure gauge</strong> decides where that energy goes: out through the back, away from the person reading the dial. Our " + link("/pressure-gauges", "pressure gauges") + " range includes these designs for compressed air, gas and oxygen lines."),
    h2("codes", "S1, S2 and S3 on a Gauge Case"),
    p("WIKA's " + ext("https://blog.wika.com/knowhow/stainless-steel-pressure-gauge-in-safety-version-selection-help/", "selection help for safety pressure gauges") + " explains the three codes used under EN 837 1. Each one adds protection to the one before it."),
    rows([
        ("S1", "A blowout device in the rear of the case. There is no solid partition between the element and the dial."),
        ("S2", "A blowout back, but still without a solid baffle wall."),
        ("S3", "A solid baffle wall and a blowout back. WIKA's 232.30 datasheet adds a shatterproof window to the definition."),
    ]),
    svg(_SVG, "Side section of an S3 safety pattern pressure gauge. The solid baffle wall sits between the Bourdon tube and the dial, so a rupture vents through the blowout back instead of through the window.", 370),
    p("With S1 or S2, fragments can still reach the window if the back does not release in time. The baffle wall in S3 is what keeps them out of the front."),
    h2("when", "When EN 837 Points to S3"),
    p("WIKA cites EN 837 2 for gases: S1 is enough for scale ranges up to 25 bar, and S3 is the choice above 25 bar. It says no safety version is needed for liquids when the case is not filled."),
    p("Ashcroft's " + ext("https://res.cloudinary.com/iwh/image/upload/q_auto,g_center/assets/1/7/Ashcroft_Gauge_Safety.pdf", "gauge safety notes") + " give the reason: liquids are almost incompressible and do not store anywhere near as much energy as gases. A rupture on water is far less violent than one on compressed air."),
    h3("Below 25 bar"),
    p("ICS argues in its " + ext("https://www.ics-schneider.de/sicherheitsmanometer-s3-berstwand-und-ausblasrichtung-richtig-waehlen/?lang=en", "guide to S3 baffle walls and blowout direction") + " that S3 is worth using below 25 bar for flammable or toxic gases, hydrogen, strongly pulsating gas lines and gauges in operating areas. WIKA also recommends S3 generally where a gauge cannot be protected from critical process events."),
    h3("Oxygen and acetylene"),
    p("AFRISO's " + ext("https://afriso.com/ix_pim_assets/PDF/8/78/878/AFRISO_SELECTION_PRESSURE_GAUGES_EN837-2_EN_11-16.PDF", "EN 837 2 selection guide") + " says only S2 and S3 gauges may be used on these gases. Oxygen gauges also need oil and grease free wetted parts, the word oxygen on the dial and the ISO 7000 0248 symbol for free from oil and grease."),
    h2("asme", "Solid Front Cases Under ASME B40.100"),
    p("American specifications rarely say S3. Ashcroft's " + ext("https://www.ashcroft.com/wp-content/uploads/2020/10/pi-page-pressure-gauges-general-safety-information-ash-pi-36b.pdf", "general safety information for pressure gauges") + " quotes ASME B40.100, which defines solid front cases. It says the solid front reduces the chance of parts being thrown forward, and that solid front gauges come with a pressure relief back."),
    p("The same document lists oxygen systems among hazardous services. It notes that fatigue cracks usually release the fluid slowly, so the relief back can vent the case before pressure builds up."),
    h3("Range still matters"),
    p("Range rules still apply to a safety case. Ashcroft's " + ext("https://blog.ashcroft.com/select-pressure-gauge-range", "range selection article") + " cites B40.100 for operating between 25% and 75% of scale, with no more than 50% of full scale under pulsation. Our " + link("/how-to-select-a-pressure-gauge", "pressure gauge selection guide") + " covers range and accuracy in more detail."),
    h2("compared", "Three Safety Pattern Pressure Gauges Compared"),
    p("These datasheets show how the same idea is built by three makers. All three combine a solid front or baffle wall with a blowout back."),
    table(["", "WIKA 232.30 / 233.30", "Ashcroft 1279 Duragauge", "Nuova Fima MGS40"],
          [["Safety design", "S3, laminated safety glass", "Solid front, pressure relief back", "S3, solid wall, blowout back"],
           ["Case", "Stainless steel", "Phenolic", "Stainless steel, 316L option"],
           ["Sizes", "63, 100 and 160 mm", "4½ in", "100 and 150 mm"],
           ["Ranges", "0.6 to 1,600 bar", "Up to 30,000 psi", "1 to 600 bar"],
           ["Accuracy", "Class 1.0 (100 and 160 mm), 1.6 (63 mm)", "0.5% of span, Grade 2A", "Class 1"],
           ["Liquid filling", "233.30 with glycerine", "Glycerine standard, silicone or Halocarbon optional", "Glycerine, silicone or fluorinated fluid"]]),
    p("Sources: the " + ext("https://hyfindr.com/wp-content/uploads/2021/12/232.30-datasheet.pdf", "WIKA 232.30 datasheet") + ", the " + ext("https://www.ashcroft.com/wp-content/uploads/2020/09/datasheet-ash-1279-duragauge-pressure-gauge.pdf", "Ashcroft 1279 datasheet") + " and the " + ext("https://www.im-tek.com/docs/nuovafima-mgs40-dn100-150-993343.pdf", "Nuova Fima MGS40 datasheet") + "."),
    p("The WIKA datasheet rates the 100 and 160 mm sizes for steady pressure up to full scale, fluctuating pressure up to 0.9 times full scale and short time pressure up to 1.3 times. Medium temperature is up to 200 °C unfilled and 100 °C filled. The accuracy classes are explained in our " + link("/pressure-gauge-accuracy-classes-explained", "accuracy class guide") + "."),
    h2("install", "Installing a Safety Pattern Pressure Gauge"),
    p("ICS lists the installation errors that stop the safety design from working."),
    mistakes([
        ("Blocking the back.", "Mounting against a wall, pipe, cabinet part, cable tray or panel plate stops the blowout back from opening. ICS quotes at least 20 mm clearance from WIKA's instructions."),
        ("Venting toward people.", "The back should never point at operators or an occupied area, because that is where the energy goes."),
        ("Ignoring pulsation.", "Pulsation fatigues the Bourdon tube until it cracks. The " + ext("https://www.instrumentationblog.in/liquid-filled-pressure-gauge/", "liquid filled pressure gauge tips") + " recommend a snubber and a working pressure at or below about two thirds of full scale. Our " + link("/pressure-gauge-snubbers-siphons-and-gauge-valves", "snubber and gauge valve guide") + " shows the options."),
        ("Filling an oxygen gauge.", "Glycerine or silicone fill on oxygen can ignite violently, so get the maker's approval first. Our " + link("/liquid-filled-vs-dry-pressure-gauges", "liquid filled vs dry gauge guide") + " explains when filling helps."),
    ]),
    p("Many specifications ask for a solid front or blowout back gauge above 25 bar, as the " + ext("https://www.instrumentationblog.in/pressure-gauge-selection-7-factors/", "seven factor gauge selection checklist") + " notes. Snubbers and isolation valves for these gauges are in our " + link("/gauge-accessories", "gauge accessories") + "."),
    h2("faq", "Frequently Asked Questions"),
    faq([
        ("Can an S3 gauge also be liquid filled?", "Yes. WIKA's 233.30 and the filled Nuova Fima MGS40 combine S3 with glycerine or other fills. Check the fill fluid against the medium, especially oxygen."),
        ("Is a solid front gauge the same as EN 837 S3?", "Both put a solid wall in front of the element and a relief back behind it. Gauges are certified to one standard or the other, so ask for the one your specification names."),
        ("Does a safety pattern gauge stop the leak after a rupture?", "No. It controls where the released energy and fragments go. The process still has to be isolated, which is one reason to fit a gauge valve."),
    ]),
]
