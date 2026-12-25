META = {
    "category": "temperature-measurement-guides",
    "title": "Thermowell Material Selection",
    "keyword": "thermowell material",
    "subtitle": "Temperature limits, corrosion choices by fluid, sulphur and carburizing atmospheres, strength at temperature, coatings and NACE options, with the data behind each choice",
    "meta_title": "Thermowell Material Selection: Limits and Corrosion",
    "meta_description": "Choose a thermowell material by temperature limit, fluid and strength: 316, 310, 446, Inconel 600, Monel, Hastelloy, tantalum, coatings and NACE MR0175.",
    "summary": "How to choose a thermowell material: maximum temperatures, corrosion picks by fluid, sulphur and carburizing service, strength at temperature, coatings and NACE options.",
    "card_title": "Thermowell Material Selection",
    "author": "SWME Technical Staff",
    "published": "2026-12-25",
    "status": "published",
    "sort_order": 24,
    "thumbnail": "thumbnail.webp",
}

_C = "#d9480f"
_TX = "#a33608"

_BARS = [
    ("Duplex", 315), ("Carbon steel", 530), ("Monel 400", 538), ("Hastelloy B3", 538),
    ("304 / 316 SS", 900), ("Hastelloy C276", 1093), ("Incoloy 800", 1093),
    ("310 SS", 1150), ("446 SS", 1150), ("Inconel 600", 1212),
]


def _chart():
    x0, y0, scale, bh, gap = 170, 30, 0.42, 22, 8
    out = ""
    for t in (0, 200, 400, 600, 800, 1000, 1200):
        x = x0 + t * scale
        out += f'<line x1="{x:.0f}" y1="{y0 - 6}" x2="{x:.0f}" y2="{y0 + len(_BARS)*(bh+gap)}" stroke="#e9ecef"/>'
        out += f'<text x="{x:.0f}" y="{y0 + len(_BARS)*(bh+gap) + 18}" text-anchor="middle" font-size="12" fill="#495057">{t}</text>'
    for i, (name, v) in enumerate(_BARS):
        y = y0 + i * (bh + gap)
        out += f'<text x="{x0 - 10}" y="{y + 16}" text-anchor="end" font-size="13" fill="#212529">{name}</text>'
        out += f'<rect x="{x0}" y="{y}" width="{v*scale:.0f}" height="{bh}" rx="3" fill="{_C}" opacity="0.85"/>'
        out += f'<text x="{x0 + v*scale + 6:.0f}" y="{y + 16}" font-size="12" font-weight="600" fill="{_TX}">{v} °C</text>'
    out += f'<text x="{x0 + 600*scale:.0f}" y="{y0 + len(_BARS)*(bh+gap) + 40}" text-anchor="middle" font-size="13" fill="#495057">Maximum temperature, °C</text>'
    return out


BODY = [
    takeaways([
        "Three things decide the thermowell material: chemical compatibility with the process, temperature limit, and compatibility with the pipe material.",
        "316 stainless is the usual choice and is listed to 900 °C. 310 and 446 reach 1150 °C and Inconel 600 1212 °C.",
        "Inconel 600 is a poor choice in sulphur bearing atmospheres; 446 and Incoloy 800 handle sulphur better.",
        "Monel suits seawater, Hastelloy B hydrochloric acid, and tantalum hot concentrated nitric acid.",
    ]),
    p("A well that corrodes through puts process fluid on the outside of the pipe. An engineering article on " + ext("https://www.controleng.com/articles/taking-the-mystery-out-of-thermowell-selection/", "thermowell selection") + " puts it plainly: the wrong material often leads to premature failure. This guide covers <strong>thermowell material</strong> choice for the " + link("/thermowells", "thermowells") + " we supply."),

    h2("factors", "Start With Three Questions"),
    rows([
        ("Fluid", "What is in the pipe, at what concentration and temperature? Corrosion increases at higher concentrations and temperatures, and suspended particles add erosion."),
        ("Temperature", "What is the highest temperature the well will see, including upsets?"),
        ("Pipe", "Can the well be welded to the pipe or vessel without a corroding joint? It must conform to the design specs of the pipe or vessel."),
    ]),
    p("Carbon steel has low corrosion resistance and is limited to low temperature and pressure, according to a " + ext("https://au.omega.com/technical-learning/pdfs/ThermowellCharactersSelectionCriteria_WhitePaper.pdf", "white paper on thermowell selection") + ". The same paper calls stainless steel the most common thermowell material."),

    h2("limits", "Thermowell Material Temperature Limits"),
    svg(_chart(), "Maximum service temperature of common thermowell materials, as listed in a thermowell maker's catalogue (Duplex shown at the top of its 300 to 315 °C range).", 380),
    p("Values are from a " + ext("https://www.pyrosales.com.au/wp-content/uploads/2018/01/2._PYRO_T_WELL_3.pdf", "thermowell maker's material data") + ". Hastelloy B3 can go to 816 °C in a reducing or vacuum atmosphere, and F11 or F22 chrome moly steel to 600 °C."),
    rows([
        ("Titanium", "Good strength from 150 to 470 °C and good resistance to seawater and salt spray."),
        ("Hastelloy X", "Listed to 1204 °C and resistant in oxidising, reducing and neutral atmospheres."),
        ("Inconel 600", "The sheath guide lists it at 1175 °C, good in nitriding service and resistant to chloride ion stress corrosion cracking."),
        ("Inconel 601 and Incoloy 800", "Both can suffer intergranular attack between 540 and 760 °C. Inconel 601 should not be used in vacuum furnaces."),
    ]),
    p("Sheath data from a " + ext("https://reotemp.com/thermocouple-sheath-material/", "sensor sheath material guide") + " shows 304 and 316 suffer carbide precipitation between 482 °C and 870 °C. The guide calls this damaging, so look at that band as well as the maximum."),

    h2("fluids", "Corrosion Choices by Fluid"),
    table(["Fluid", "Condition", "Material listed"], [
        ["Seawater", "ambient", "Monel, Hastelloy C"],
        ["Hydrochloric acid", "25%, 21 to 100 °C", "Hastelloy B"],
        ["Sulphuric acid", "5%, 21 to 100 °C", "Hastelloy B, 316 SS"],
        ["Nitric acid", "concentrated, 21 °C", "304 SS, 316 SS"],
        ["Nitric acid", "concentrated, 100 °C", "Tantalum"],
        ["Chlorine", "moist, minus 7 to 100 °C", "Hastelloy C"],
        ["Ferric chloride", "5%, up to boiling", "Tantalum, Hastelloy C"],
        ["Hydrogen sulphide", "wet and dry", "316 SS"],
        ["Hydrofluoric acid", "60%, 100 °C", "Monel"],
        ["Sodium hydroxide", "30%, 100 °C", "316 SS"],
    ]),
    p("Rows are from the maker's data above, except hydrofluoric acid and sodium hydroxide, which come from a " + ext("https://tempco.com/Tempco/Resources/Engineering-Data/Thermowell-Corrosive-Service-Guide.htm", "corrosive service guide") + " that is given as a guide only. Confirm against a corrosion table for your exact concentration."),

    h2("atmospheres", "Sulphur, Carburizing and Other Hot Gases"),
    h3("Sulphur"),
    p("Inconel 600 is highly vulnerable in sulphurous atmospheres above 500 °C. 446 stainless has excellent resistance to them, and Incoloy 800 is described as superior to alloy 600 with sulphur, cyanide salts and neutral salts."),
    h3("Carburizing and chlorine"),
    p("Inconel 601 is good in carburizing environments. Haynes alloys are most often used in sulphidising, carburising and chlorine bearing environments."),
    h3("Mounting weak alloys"),
    p("446 has low strength at temperature, so wells in it should be mounted vertically. Tantalum belongs only in inert atmospheres or good vacuum, since hydrogen and nitrogen react with it above 400 °C."),
    dyk("Tantalum is almost completely immune to chemical attack below 150 °C, yet it is normally used as a thin cladding over a cheaper base metal rather than as a solid well."),

    h2("strength", "Strength at Temperature and Construction"),
    p("Material changes the pressure a well can take as well as its corrosion life. The same maker lists these pressure ratings:"),
    table(["Material", "At 20 °C", "At high temperature"], [
        ["304 SS", "7000 psi", "1650 psi at 650 °C"],
        ["316 SS", "7000 psi", "2500 psi at 650 °C"],
        ["Carbon steel", "5200 psi", "1500 psi at 540 °C"],
        ["Monel", "6500 psi", "1500 psi at 540 °C"],
    ]),
    p("Wells are machined from solid barstock or fabricated from pipe; fabricated wells cost less where high pressure is not a design factor. Lower allowable stress also feeds into the " + link("/thermowell-wake-frequency-calculation-explained", "wake frequency calculation") + ", since most failures come from flow induced vibration."),
    p("A Van Stone design lets the wetted well differ from the flange material and has no welds, so weld joint corrosion is removed. Threaded wells are not recommended for toxic, explosive or corrosive fluids."),

    h2("coatings", "Coatings and NACE Options"),
    p("Catalogues offer Stellite, PTFE or PFA, ECTFE (Halar) and tantalum on a 316 base, and NACE MR0175 compliant materials or heat treatment for sour service. One maker notes coatings are not available for all configurations."),
    p("The " + ext("https://zentacalculator.com/engineering/thermal-expansion/", "thermal expansion calculator") + " shows how much a well grows in length at temperature. Our " + link("/what-is-a-thermowell", "thermowell basics guide") + " covers the main well types."),

    h2("faq", "Frequently Asked Questions"),
    faq([
        ("Can a thermowell be supplied for oxygen service?", "Yes. One maker lists cleaning for oxygen service as an option, along with electropolishing, passivation and shot peening. These " + ext("https://www.instrumentationblog.in/category/process-instrumentation/temperature-measurements/", "temperature measurement articles") + " cover the sensors that go inside."),
        ("Is Duplex a good high temperature choice?", "No. It is listed only to about 300 to 315 °C."),
        ("Which sensor goes inside a high temperature well?", "It depends on the temperature. Our " + link("/rtd-thermocouples", "RTD and thermocouple range") + " and the " + link("/blog/rtd-vs-thermocouple-high-temperature-guide", "RTD vs thermocouple guide") + " help choose."),
    ]),
]
