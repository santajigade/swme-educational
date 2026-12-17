META = {
    "category": "industrial-valve-guides",
    "title": "Fugitive Emission Valve Packing and ISO 15848 Classes",
    "keyword": "ISO 15848",
    "subtitle": "Tightness, endurance and temperature classes, how the type test is run, how API 622, 624 and 641 differ, and what goes into a low emission packing box",
    "meta_title": "Fugitive Emission Valve Packing and ISO 15848",
    "meta_description": "ISO 15848 tightness classes AM to CH, endurance classes CO1 to CC3, temperature classes, API 622, 624 and 641 limits and how low emission valve packing works.",
    "summary": "ISO 15848 tightness, endurance and temperature classes, how the type test runs, API 622, 624 and 641 compared, and what goes into a low emission valve packing box.",
    "card_title": "Valve Packing and ISO 15848",
    "author": "SWME Technical Staff",
    "published": "2026-12-17",
    "status": "published",
    "sort_order": 21,
    "thumbnail": "thumbnail.webp",
}

_C = "#e67700"
_TX = "#a35400"


def _spring(x, y0, y1):
    # stack of Belleville discs drawn as chevrons between y0 and y1
    out = []
    n = 4
    h = (y1 - y0) / n
    for i in range(n):
        y = y0 + i * h
        if i % 2 == 0:
            out.append(f'<polyline points="{x - 22},{y + h} {x},{y} {x + 22},{y + h}" fill="none" stroke="#1971c2" stroke-width="2.5"/>')
        else:
            out.append(f'<polyline points="{x - 22},{y} {x},{y + h} {x + 22},{y}" fill="none" stroke="#1971c2" stroke-width="2.5"/>')
    return "".join(out)


def _label(x, y, tx, ty, text, anchor="start"):
    return (f'<line x1="{x}" y1="{y}" x2="{tx}" y2="{ty}" stroke="#868e96"/>'
            f'<text x="{tx + (6 if anchor == "start" else -6)}" y="{ty + 4}" text-anchor="{anchor}" font-size="12" fill="#212529">{text}</text>')


_RINGS = "".join(f'<rect x="{x}" y="{257 + i * 16}" width="38" height="15" fill="#495057"/>'
                 for i in range(5) for x in (342, 420))

_SVG = (
    f'<text x="400" y="28" text-anchor="middle" font-size="15" font-weight="700" fill="{_TX}">A live loaded valve packing box (schematic section)</text>'
    # bonnet body
    + '<rect x="220" y="220" width="122" height="170" fill="#dee2e6" stroke="#495057"/>'
    + '<rect x="458" y="220" width="122" height="170" fill="#dee2e6" stroke="#495057"/>'
    + '<rect x="342" y="353" width="38" height="37" fill="#dee2e6" stroke="#495057"/>'
    + '<rect x="420" y="353" width="38" height="37" fill="#dee2e6" stroke="#495057"/>'
    # packing rings and anti extrusion rings
    + _RINGS
    + '<rect x="342" y="241" width="38" height="15" fill="#e67700"/><rect x="420" y="241" width="38" height="15" fill="#e67700"/>'
    + '<rect x="342" y="337" width="38" height="15" fill="#e67700"/><rect x="420" y="337" width="38" height="15" fill="#e67700"/>'
    # gland follower
    + '<rect x="344" y="200" width="36" height="40" fill="#adb5bd" stroke="#495057"/>'
    + '<rect x="420" y="200" width="36" height="40" fill="#adb5bd" stroke="#495057"/>'
    # gland flange
    + '<rect x="270" y="185" width="110" height="15" fill="#868e96" stroke="#495057"/>'
    + '<rect x="420" y="185" width="110" height="15" fill="#868e96" stroke="#495057"/>'
    # studs, springs, nuts
    + '<rect x="295" y="110" width="10" height="160" fill="#adb5bd" stroke="#495057"/>'
    + '<rect x="495" y="110" width="10" height="160" fill="#adb5bd" stroke="#495057"/>'
    + _spring(300, 145, 185) + _spring(500, 145, 185)
    + '<rect x="282" y="128" width="36" height="17" fill="#495057"/><rect x="482" y="128" width="36" height="17" fill="#495057"/>'
    # stem
    + '<rect x="382" y="50" width="36" height="345" fill="#ced4da" stroke="#495057"/>'
    + '<text x="400" y="80" text-anchor="middle" font-size="12" fill="#212529">Stem</text>'
    # leak path
    + '<path d="M381,350 L381,190" stroke="#e03131" stroke-width="2" stroke-dasharray="5 4" fill="none"/>'
    + '<path d="M376,198 L381,186 L386,198" fill="none" stroke="#e03131" stroke-width="2"/>'
    + '<circle cx="372" cy="175" r="5" fill="none" stroke="#e03131" stroke-width="2"/>'
    # labels left
    + _label(300, 136, 200, 100, "Nut on gland stud", "end")
    + _label(278, 165, 200, 140, "Belleville disc springs", "end")
    + _label(290, 193, 200, 180, "Gland flange", "end")
    + _label(345, 220, 200, 215, "Gland follower", "end")
    + _label(345, 248, 200, 250, "Anti extrusion ring", "end")
    + _label(345, 300, 200, 300, "Packing rings", "end")
    + _label(250, 370, 200, 360, "Bonnet", "end")
    # labels right
    + _label(372, 170, 600, 95, "Sniffing point: methane")
    + '<text x="606" y="112" font-size="12" fill="#212529">read in ppmv at the gland</text>'
    + _label(382, 280, 600, 300, "Leak path along the stem")
    + _label(455, 345, 600, 345, "Anti extrusion ring")
    + '<text x="400" y="420" text-anchor="middle" font-size="12" fill="#495057">The springs keep load on the rings as they wear or relax; the sniffer probe follows the stem and gland joints</text>'
)

BODY = [
    takeaways([
        "ISO 15848 Part 1 grades a valve by tightness (AH to CH on helium, AM to CM on methane), by endurance (CO1 to CO3 for isolating valves, CC1 to CC3 for control valves) and by test temperature.",
        "The methane classes allow 50, 100 and 500 ppm; API 624 and API 641 both set 100 ppm with no packing adjustment.",
        "API 622 tests the packing set in a fixture; API 624 and 641 test a complete valve fitted with qualified packing.",
        "Live loading with Belleville springs keeps the gland load up as packing wears, which cuts or removes the need to retighten.",
    ]),
    p("Most leaks from a valve escape along the stem. <strong>ISO 15848</strong> gives buyers a way to specify how tight that seal must stay over a set number of cycles and temperatures, and it applies across our " + link("/industrial-valves", "industrial valves") + " range, from gate and globe valves to quarter turn designs."),
    p("A packing article states that valves account for more than 51% of all fugitive emissions and that 80% of those come from the stem. A " + ext("https://www.valvemagazine.com/articles/fugitive-emissions-standards-for-valves", "review of fugitive emission standards") + " cites the US EPA: valves and connectors together make up over 90% of emissions from leaking equipment."),
    h2("classes", "ISO 15848 Classes at a Glance"),
    table(["Class type", "Classes", "Limit or cycles"],
          [["Tightness, methane (sniffing)", "AM / BM / CM", "50 / 100 / 500 ppm"],
           ["Tightness, helium", "AH / BH / CH", "10<sup>−5</sup> / 10<sup>−4</sup> / 10<sup>−2</sup> mg·s<sup>−1</sup>·m<sup>−1</sup>, as the 2015 edition and summaries print them"],
           ["Endurance, isolating valves", "CO1 / CO2 / CO3", "205 / 1,500 / 2,500 cycles"],
           ["Endurance, control valves", "CC1 / CC2 / CC3", "20,000 / 60,000 / 100,000 cycles"],
           ["Temperature", "Test temperatures", "−196, −46, −29 °C, room temperature, 200 and 400 °C"]]),
    p("The standard says there is no intended correlation between the helium and methane classes, so a BH valve is not the same as a BM valve. Leak rate is normalised to the stem diameter, and room temperature means −29 to +40 °C.", "A higher endurance class can only be reached after the one below it, according to a " + ext("https://www.spetech.com.pl/en/laboratory/valves-tests-acc-iso-15848-1.html", "test laboratory summary") + "."),
    h2("test", "How the Type Test Runs"),
    rows([
        ("Test fluid", "Helium or methane of at least 97% purity."),
        ("Measuring", "Stem leakage by the global method (vacuum chamber or bagging) or by local sniffing. Body seals by sniffing."),
        ("A cycle", "For an isolating valve, closed to fully open and back to closed. For a control valve, ±10% of stroke around 50% of stroke."),
        ("Seating load", "At least the force or torque needed to seal against 6 bar differential with air or inert gas."),
        ("Temperature", "Held within ±5%, never more than 15 °C off, with no cycling while temperature changes."),
        ("Adjustments", "One stem seal adjustment for CO1 or CC1, two for CO2 or CC2, three for CO3 or CC3. Gland bolt torque is recorded at the start and after each adjustment."),
    ]),
    p("These rules come from the " + ext("https://cdn.standards.iteh.ai/samples/61441/090700bf78cd4746bf4eec99f7d50f57/ISO-15848-1-2015.pdf", "ISO 15848 Part 1 (2015) sample pages") + ". Part 2 of the standard covers production acceptance tests on delivered valves. Shell and seat tests are separate; see our guide to " + link("/api-598-valve-testing-explained", "API 598 valve testing") + "."),
    h3("Worked example"),
    p("A gate valve qualified to CO2 has survived 1,500 full cycles with up to two adjustments. If it strokes once a day, that is just over four years of operation (1,500 ÷ 365 = 4.1)."),
    h2("packing", "Inside a Low Emission Packing Box"),
    svg(_SVG, "Section of a live loaded packing box: nuts and Belleville disc springs on the gland studs load the gland flange and follower, which compress packing rings between anti extrusion rings around the stem. A sniffer probe reads methane where the stem leaves the gland.", 435),
    p("A " + ext("https://www.emerson.com/documents/automation/product-bulletin-packing-selection-guidelines-for-fisher-sliding-stem-valves-en-11742708.pdf", "packing selection bulletin") + " says live loading with Belleville springs gives a constant load over the life of the packing and greatly reduces or removes the need for packing adjustment."),
    h3("Packing materials"),
    p("PTFE comes as moulded V rings. Graphite comes as ribbon or laminated rings, braided graphite fibre, or a mix with sacrificial zinc washers. The bulletin rates PTFE friction low and graphite medium to very high."),
    p("In the bulletin's high pressure packing range, the graphite version is rated to 450 °C at the packing box and the PTFE version to 250 °C. Above 427 °C the box needs an extension bonnet, and graphite does not need a chrome plated stem. Check actuator sizing when you change packing on a " + link("/pneumatic-control-valves", "pneumatic control valve") + "."),
    h2("api", "API 622, 624 and 641 Compared With ISO"),
    table(["Standard", "What is tested", "Cycles and temperature", "Leak limit"],
          [["API 622 (3rd ed.)", "Packing set in a test fixture", "1,510 cycles at 600 psig over 5 thermal cycles to 260 °C (500 °F)", "100 ppmv, no gland adjustment"],
           ["API 624", "Rising stem valve with API 622 graphite packing", "310 cycles at 600 psig over 3 thermal cycles to 260 °C", "100 ppmv, no adjustment"],
           ["API 641", "Quarter turn valve", "610 cycles of 90°, up to 260 °C, 100 to 600 psig", "100 ppm, no adjustment"],
           ["ISO 15848 Part 1", "Complete valve", "205 to 100,000 cycles by class, −196 to 400 °C", "Class based, one to three adjustments allowed"]]),
    p("API 622 and 624 data come from this " + ext("https://www.pumpsandsystems.com/api-622-valve-packing-fugitive-emissions", "article on API 622 packing") + ". The second edition of API 622 allowed 500 ppmv and one gland bolt adjustment, as this " + ext("https://blog.chesterton.com/valve-packing/fugitive-emissions-api-standards-for-valves/", "overview of API emission standards") + " describes. The same overview says API 624 simulates about 5 years of valve life."),
    h2("mistakes", "Specifying and Fitting Packing"),
    mistakes([
        ("Asking for a class without its parts.", "A tightness class means little without the endurance class, the temperature and the test fluid. Quote all of them."),
        ("Treating helium and methane classes as equal.", "The standard intends no link between them, so state which fluid the class refers to."),
        ("Lubricating low emission packing.", "The bulletin says not to lubricate its enhanced packing parts or the bonnet bore, but to lubricate the packing studs, nuts and nut faces."),
        ("Letting frost form on the stem.", "In cold service, stem frost can damage packing as the stem travels."),
        ("Skipping final adjustment.", "Packing nuts are tightened at the factory, and the bulletin expects a final adjustment as the valve goes into service."),
    ]),
    p("Our " + link("/blog/how-to-select-the-right-industrial-valve", "valve selection article") + " covers the wider choice, and " + link("/fire-safe-valves-api-607-vs-api-6fa", "fire safe valve testing") + " is another type test often specified for hydrocarbon service."),
    h2("faq", "Frequently Asked Questions"),
    faq([
        ("Is TA Luft the same as ISO 15848?", "No. TA Luft uses the ISO 15848 Part 1 test parameters but sets its own pressure dependent limits, with classes LA, LB and LC."),
        ("Does PTFE packing need API 622?", "For API 641 quarter turn valves, only graphite packing must first pass API 622; other packings such as PTFE do not."),
        ("Which leak measuring method does API use?", "API 624 and 641 measure methane by EPA Method 21. Above 100 ppm the valve fails."),
        ("Which ball valves are covered?", "Quarter turn designs such as our " + link("/ball-valves", "ball valves") + " fall under API 641 or ISO 15848, depending on what the project specifies."),
    ]),
]
