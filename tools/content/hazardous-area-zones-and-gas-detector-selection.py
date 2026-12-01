META = {
    "category": "gas-detection-guides",
    "title": "Hazardous Area Zones 0, 1 and 2 and Gas Detector Selection",
    "keyword": "hazardous area zones",
    "subtitle": "Zone definitions, equipment protection levels, gas groups, temperature classes, protection concepts, how to read an Ex marking and what to check before buying a gas detector",
    "meta_title": "Hazardous Area Zones and Gas Detector Selection",
    "meta_description": "Hazardous area zones 0, 1 and 2 explained: EPLs, gas groups IIA to IIC, T classes, Ex d and Ex i, reading Ex markings and choosing a gas detector.",
    "summary": "What Zones 0, 1 and 2 mean, how they map to equipment protection levels, and how to read an Ex marking so the gas detector suits the area.",
    "card_title": "Hazardous Area Zones and Gas Detectors",
    "author": "SWME Technical Staff",
    "published": "2026-12-01",
    "status": "published",
    "sort_order": 11,
    "thumbnail": "thumbnail.webp",
    "infographic": {
        "layout": "levels",
        "title": "Gas Zones and the Equipment They Need",
        "alt": "Infographic of hazardous area zones from Zone 0 with the highest likelihood of an explosive atmosphere down to Zone 2 and the safe area, with the equipment protection level each needs",
        "top_label": "Most likely",
        "bottom_label": "Least likely",
        "levels": [
            ["Zone 0", "Present continuously or for long periods. Needs EPL Ga, ATEX Category 1G.", 0.9],
            ["Zone 1", "Likely in normal operation occasionally. Needs EPL Gb or Ga, Category 2G or 1G.", 0.63],
            ["Zone 2", "Not likely in normal operation, short periods only. EPL Gc or better, Category 3G.", 0.36],
            ["Safe area", "Outside the classified zones.", 0.09],
        ],
    },
}

_C = "#2b8a3e"
_T = "#1f6a2f"


def _t(x, y, s, size=13, w="700", fill=_T, anchor="middle"):
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{size}" font-weight="{w}" fill="{fill}">{s}</text>'


_diag = (
    # zone 2 envelope
    '<rect x="70" y="40" width="460" height="330" rx="40" fill="#f1f8f2" stroke="#2b8a3e" stroke-width="2" stroke-dasharray="8,5"/>'
    # zone 1 around vent
    + '<circle cx="300" cy="105" r="62" fill="#c3e6cb" stroke="#2b8a3e" stroke-width="2"/>'
    # tank
    + '<rect x="190" y="150" width="220" height="200" rx="10" fill="#fff" stroke="#495057" stroke-width="3"/>'
    # vapour space zone 0
    + '<rect x="193" y="153" width="214" height="70" fill="#5fae6e"/>'
    + '<rect x="193" y="223" width="214" height="124" fill="#d0ebff"/>'
    + _t(300, 194, "Zone 0", 14, "700", "#fff")
    + _t(300, 290, "Flammable liquid", 12, "700", "#1864ab")
    # vent pipe
    + '<rect x="292" y="98" width="16" height="55" fill="#868e96"/>'
    + _t(300, 78, "Zone 1", 13, "700", _T)
    + _t(300, 90, "around vent", 11, "400", _T)
    + _t(130, 70, "Zone 2", 14, "700", _T)
    # legend
    + '<rect x="570" y="70" width="22" height="16" fill="#5fae6e"/>' + _t(602, 83, "Zone 0: inside the vapour space", 12, "700", _T, "start")
    + '<rect x="570" y="110" width="22" height="16" fill="#c3e6cb" stroke="#2b8a3e"/>' + _t(602, 123, "Zone 1: close to the vent", 12, "700", _T, "start")
    + '<rect x="570" y="150" width="22" height="16" fill="#f1f8f2" stroke="#2b8a3e" stroke-dasharray="4,3"/>' + _t(602, 163, "Zone 2: wider area", 12, "700", _T, "start")
    + _t(570, 215, "Typical indicative hours per year", 12, "700", "#495057", "start")
    + _t(570, 235, "Zone 0: over 1,000", 12, "400", "#555", "start")
    + _t(570, 253, "Zone 1: 10 to 1,000", 12, "400", "#555", "start")
    + _t(570, 271, "Zone 2: under 10", 12, "400", "#555", "start")
    + _t(400, 395, "Illustration only. Real zone extents come from the site's area classification.", 12, "400", "#868e96")
)

BODY = [
    takeaways([
        "Zone 0 has an explosive gas atmosphere continuously or for long periods, Zone 1 occasionally in normal operation, and Zone 2 rarely and only briefly.",
        "Zones map to equipment protection levels: Ga for Zone 0, Gb for Zone 1 and Gc for Zone 2. Equipment for a higher risk zone may be used in a lower one, never the reverse.",
        "A detector's marking must also match the gas group (IIA, IIB or IIC) and the temperature class the site needs.",
        "In UAE heat, check the ambient rating: one flameproof detector is rated to +60 °C at T4 but only +35 °C at T6.",
    ]),
    p("<strong>Hazardous area zones</strong> describe how likely it is that a flammable gas atmosphere is present at a given place on a plant. Every gas detector, junction box and cable gland installed there has to be certified for that zone. SWME supplies certified fixed and portable " + link("/gas-detectors", "gas detectors") + " for oil and gas, petrochemical and utility sites across the UAE, and our article on " + link("/blog/pressure-measurement-in-hazardous-areas", "pressure measurement in hazardous areas") + " covers the same rules for pressure instruments."),
    toc([("zones", "Hazardous area zones defined"), ("epl", "Protection levels and categories"), ("groups", "Gas groups"),
         ("tclass", "Temperature classes"), ("concepts", "Protection concepts"), ("marking", "Reading an Ex marking"),
         ("select", "Choosing a gas detector"), ("mistakes", "Common mistakes"), ("faq", "FAQ")]),
    h2("zones", "Hazardous Area Zones Defined"),
    p("The UK HSE's page on " + ext("https://www.hse.gov.uk/ELECTRICITY/atex/classification.htm", "hazardous area classification") + " gives the definitions used under DSEAR and ATEX. In Zone 0 an explosive atmosphere of gas, vapour or mist is present continuously or for long periods. In Zone 1 it is likely to occur in normal operation occasionally. In Zone 2 it is not likely in normal operation and, if it does occur, will persist for a short period only."),
    INFOGRAPHIC,
    p("People often quote hours per year. HSE's " + ext("https://hse.gov.uk/comah/sragtech/techmeasareaclas.htm", "technical guidance on area classification") + " lists the most common values as more than 1,000 hours a year for Zone 0, 10 to 1,000 for Zone 1 and less than 10 for Zone 2. The same page says none of these have been officially adopted and that a qualitative approach is adequate in most cases. IEC 60079 Part 10.1 works from the grade of release and the ventilation, not from hours."),
    svg(_diag, "Typical zoning around a fixed roof tank: Zone 0 in the vapour space, Zone 1 near the vent and Zone 2 in the wider area", 410),
    h2("epl", "Equipment Protection Levels and ATEX Categories"),
    p("R. Stahl's " + ext("https://r-stahl.com/en/in/services-and-seminars/explosion-protection-knowledge/technical-principles/", "explosion protection basics") + " set out how each zone maps to an IEC equipment protection level (EPL) and an ATEX category:"),
    table(["Zone", "Explosive atmosphere", "EPL", "ATEX category", "Indicative hours per year"], [
        ["Zone 0", "Continuously or for long periods", "Ga", "1G", "Over 1,000"],
        ["Zone 1", "Occasionally in normal operation", "Gb", "2G", "10 to 1,000"],
        ["Zone 2", "Not likely, short periods only", "Gc", "3G", "Under 10"],
    ]),
    p("Dust areas follow the same pattern as Zones 20, 21 and 22, with categories 1D, 2D and 3D and EPLs Da, Db and Dc. Equipment rated for a higher risk zone can go in a lower risk zone, so a Ga device may be used in Zone 1 or 2, but a Gc device may not go into Zone 1."),
    h2("groups", "Gas Groups"),
    p("Gases are grouped by how easily a flame passes through a narrow gap, measured as the maximum experimental safe gap (MESG)."),
    rows([
        ("IIA", "Propane is the typical gas. MESG above 0.9 mm."),
        ("IIB", "Ethylene is the typical gas. MESG 0.5 to 0.9 mm."),
        ("IIC", "Hydrogen and acetylene. MESG below 0.5 mm."),
    ], "Gas groups"),
    p("IIC equipment also suits IIB and IIA gases, but IIB equipment cannot be used for IIC. In North America, Class I Groups A and B (acetylene and hydrogen) correspond to IIC, Group C to IIB and Group D to IIA."),
    h2("tclass", "Temperature Classes"),
    p("The hottest surface of the equipment must stay below the autoignition temperature of the gas. The T class sets that surface limit:"),
    table(["T class", "T1", "T2", "T3", "T4", "T5", "T6"], [
        ["Maximum surface temperature", "450 °C", "300 °C", "200 °C", "135 °C", "100 °C", "85 °C"],
    ]),
    p("ABB's table of " + ext("https://tnb.ca.abb.com/en/pdf-catalogues/hazlux/ignition-temperatures-and-group-classification.pdf", "ignition temperatures and gas groups") + " gives hydrogen sulphide an autoignition temperature of 260 °C, so it needs T3 or better. Methane is listed at 537 °C, propane at 450 °C and hydrogen at 520 °C. A T4 device is acceptable wherever T3 is required, because its surface stays cooler."),
    dyk("Acetylene's autoignition temperature in ABB's table is 305 °C, well below hydrogen's 520 °C, yet both sit in the same gas group IIC."),
    h2("concepts", "Protection Concepts"),
    p("The detectors in this guide use two protection concepts. This comparison of " + ext("https://www.instrumentationblog.in/explosion-proof-vs-intrinsically-safe-instruments/", "explosion proof and intrinsically safe instruments") + " explains that a flameproof (Ex d) enclosure contains an internal explosion and cools the escaping gas through its flame paths, and needs certified glands or conduit. Intrinsic safety (Ex i) limits the circuit's energy so it cannot ignite the gas, and can be serviced live."),
    twocol([
        ("Allowed in Zone 0", "bi-shield-check", ["Ex ia intrinsic safety", "Ex da flameproof", "Equipment marked EPL Ga or Category 1G"]),
        ("Zone 1 and 2 only", "bi-shield", ["Ex db flameproof and Ex eb increased safety", "Ex ib intrinsic safety", "Ex pxb or pyb pressurisation"]),
    ]),
    p("Ex ic, Ex ec, Ex dc, Ex nA and Ex pzc are for Zone 2 only. Ex ia stays safe with two faults, Ex ib with one."),
    h2("marking", "Reading an Ex Marking"),
    p("Take a portable monitor marked " + ext("https://multimedia.3m.com/mws/media/1573801O/gas-and-flame-ps200-detector.pdf", "II 2G Ex ia d IIC T4 Gb") + " under ATEX, as shown on the 3M GMI PS200 data sheet."),
    rows([
        ("II", "Surface industry, not mining."),
        ("2G", "ATEX Category 2 for gas, which suits Zones 1 and 2."),
        ("Ex ia d", "Intrinsically safe circuits with flameproof parts."),
        ("IIC", "Suitable for all gas groups."),
        ("T4", "Surface stays below 135 °C."),
        ("Gb", "Equipment protection level for Zone 1."),
    ], "II 2G Ex ia d IIC T4 Gb"),
    p("The Zone 0 version of the same monitor is marked II 1G Ex ia IIC T4 Ga, and only its low power LEL sensor is listed for Zones 0 to 2. An X suffix means special conditions of use, such as an ambient temperature range. The PS200 also carries an IECEx marking, Ex ia d IIC T4 Gb, under the " + ext("https://www.iecex.com/", "IECEx certification scheme") + " for equipment used in explosive atmospheres."),
    h2("select", "Choosing a Gas Detector for Hazardous Area Zones"),
    checklist([
        ("Zone and EPL", "Ga for Zone 0, Gb or better for Zone 1, Gc or better for Zone 2."),
        ("Gas group", "IIC if hydrogen or acetylene may be present. IIC also covers IIA and IIB."),
        ("Temperature class", "At least the T class the area classification asks for."),
        ("Ambient range", "Check the rating at the T class you need, not the headline figure."),
        ("Sensor", "Infrared, catalytic bead or electrochemical to suit the gas. See our " + link("/types-of-gas-sensors", "guide to gas sensor types") + "."),
        ("Glands and wiring", "Certified cable glands and entries that match the enclosure."),
    ]),
    p("In UAE heat, read the ambient rating closely. The " + ext("https://www.dwyeromega.com/en-us/fgd10b-flameproof-fixed-gas-detectors/p/FGD10B-Flameproof-Ex-d-Gas-Detector", "Dwyer Omega FGD10B flameproof detector") + " is certified Ex d IIC for Zones 1 and 2 and rated to +60 °C at T4, +50 °C at T5 and only +35 °C at T6. The " + ext("https://www.draeger.com/en_me/Products/PIR-7000", "Dräger PIR 7000 infrared detector") + " runs from minus 40 to +77 °C, is SIL 2 rated to IEC 61508 and carries ATEX, IECEx, UL, CSA and FM approvals. Where to put the detector is covered in our " + link("/gas-detector-placement-guide", "gas detector placement guide") + ", and alarm levels in our guide to " + link("/lel-and-uel-explained", "LEL and UEL") + "."),
    h2("mistakes", "Common Mistakes to Avoid"),
    mistakes([
        ("Buying IIB equipment for a hydrogen area.", "Hydrogen is IIC, and IIB equipment is not suitable for IIC."),
        ("Reading only the headline ambient rating.", "Some detectors lose ambient range at higher T classes."),
        ("Using uncertified glands.", "A flameproof enclosure needs certified glands or conduit to keep its rating."),
        ("Treating the hours per year as rules.", "HSE says they are common values, not officially adopted figures."),
    ]),
    h2("faq", "Frequently Asked Questions"),
    faq([
        ("Can a Zone 1 gas detector be used in Zone 2?", "Yes. Equipment for a higher risk zone can be used in a lower risk zone, but not the other way round."),
        ("What protection concept suits Zone 0?", "Ex ia intrinsic safety or Ex da, or any equipment marked EPL Ga or ATEX Category 1G."),
        ("How do Class I Divisions compare with hazardous area zones?", "Class I Division 1 covers Zones 0 and 1 together, and Division 2 corresponds to Zone 2."),
    ]),
]
