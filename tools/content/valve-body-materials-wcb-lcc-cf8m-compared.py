META = {
    "category": "industrial-valve-guides",
    "title": "Valve Body Materials: WCB, LCC and CF8M Compared",
    "keyword": "valve body materials",
    "subtitle": "Chemistry, strength, impact testing, temperature limits, forged equivalents and typical services for the three cast grades that cover most process valve bodies",
    "meta_title": "Valve Body Materials: WCB vs LCC vs CF8M",
    "meta_description": "Valve body materials compared: ASTM A216 WCB, A352 LCC and A351 CF8M chemistry, strength, impact tests at −46 °C, temperature ranges and where each fits.",
    "summary": "A side by side look at A216 WCB carbon steel, A352 LCC low temperature steel and A351 CF8M stainless: composition, strength, impact testing, temperature range, forged equivalents and services.",
    "card_title": "WCB vs LCC vs CF8M Valve Bodies",
    "author": "SWME Technical Staff",
    "published": "2026-12-16",
    "status": "published",
    "sort_order": 20,
    "thumbnail": "thumbnail.webp",
}

_C = "#e67700"
_TX = "#a35400"


def _x(t):
    # temperature axis from -300 to 700 °C mapped to 150..760
    return 150 + (t + 300) / 1000 * 610


def _bar(y, name, lo, hi, col, note):
    return (f'<text x="20" y="{y + 19}" font-size="14" font-weight="700" fill="{_TX}">{name}</text>'
            f'<rect x="{_x(lo):.0f}" y="{y}" width="{_x(hi) - _x(lo):.0f}" height="28" rx="4" fill="{col}"/>'
            f'<text x="{_x(lo) - 6:.0f}" y="{y + 19}" text-anchor="end" font-size="12" fill="#212529">{str(lo).replace("-", "\u2212")}</text>'
            f'<text x="{_x(hi) + 6:.0f}" y="{y + 19}" font-size="12" fill="#212529">{hi}</text>'
            f'<text x="{(_x(lo) + _x(hi)) / 2:.0f}" y="{y + 46}" text-anchor="middle" font-size="12" fill="#495057">{note}</text>')


_TICKS = "".join(
    f'<line x1="{_x(t):.0f}" y1="70" x2="{_x(t):.0f}" y2="300" stroke="#e9ecef"/>'
    f'<text x="{_x(t):.0f}" y="318" text-anchor="middle" font-size="12" fill="#868e96">{str(t).replace("-", "\u2212")}</text>'
    for t in (-300, -200, -100, 0, 100, 200, 300, 400, 500, 600, 700))

_SVG = (
    f'<text x="400" y="34" text-anchor="middle" font-size="15" font-weight="700" fill="{_TX}">Service temperature range, °C</text>'
    + _TICKS
    + f'<line x1="{_x(0):.0f}" y1="70" x2="{_x(0):.0f}" y2="300" stroke="#adb5bd" stroke-width="1.5"/>'
    + _bar(90, "WCB", -29, 425, "#ffc078", "No guaranteed impact toughness below −29 °C")
    + _bar(165, "LCC", -46, 345, "#74c0fc", "Charpy tested at −46 °C")
    + _bar(240, "CF8M", -268, 649, "#b2f2bb", "Carbon 0.04% or more needed above 425 °C")
    + '<text x="400" y="345" text-anchor="middle" font-size="12" fill="#495057">Ranges as published by two valve material references; the rating class still sets the pressure at each temperature</text>'
)

BODY = [
    takeaways([
        "WCB is the default carbon steel casting for −29 to 425 °C in non corrosive service, with A105 as its forged partner.",
        "LCC has less carbon and more manganese than WCB and must pass a Charpy test at −46 °C, so it is chosen for cold and depressurising service.",
        "CF8M is cast 316 stainless with 2 to 3% molybdenum. It covers −268 to 649 °C and corrosive duty.",
        "Sour service limits such as 22 HRC maximum on WCB are not part of the base ASTM grade and must be written into the purchase order.",
    ]),
    p("ASTM A216 WCB, A352 LCC and A351 CF8M are three common cast <strong>valve body materials</strong>. Which one suits a line depends mostly on temperature and corrosion, and you can ask for any of them across our " + link("/industrial-valves", "industrial valves") + " range."),
    h2("compare", "WCB, LCC and CF8M Side by Side"),
    table(["Property", "A216 WCB", "A352 LCC", "A351 CF8M"],
          [["What it is", "Carbon steel casting", "Low temperature carbon steel casting", "Austenitic stainless casting (cast 316)"],
           ["Carbon, max", "0.30%", "0.25%", "0.08%"],
           ["Manganese, max", "1.00%", "1.20%", "1.50%"],
           ["Chromium / nickel / molybdenum", "Residuals only (Cr 0.50, Ni 0.50, Mo 0.20 max)", "Residuals only (Cr 0.50, Ni 0.50, Mo 0.20 max)", "Cr 18 to 21%, Ni 9 to 12%, Mo 2 to 3%"],
           ["Tensile strength, min", "485 MPa (70 ksi)", "485 to 655 MPa (70 to 95 ksi)", "70 ksi (about 483 MPa)"],
           ["Yield strength, min", "250 MPa (36 ksi)", "275 MPa (40 ksi)", "30 ksi (about 207 MPa)"],
           ["Elongation, min", "22%", "22%", "30%"],
           ["Impact test", "Not mandatory", "Charpy V notch at −46 °C", "None given in the sources read"],
           ["Service range", "−29 to 425 °C", "−46 to 345 °C", "−268 to 649 °C"],
           ["Forged equivalent", "A105", "A350 LF2", "A182 F316"]]),
    p("Chemistry and strength come from " + ext("https://blog.projectmaterials.com/valves/astm-valve-materials", "this ASTM valve materials chart") + ", the " + ext("https://blog.projectmaterials.com/quick-answers/materials/what-is-a352-lcc/", "A352 LCC data sheet") + " and the " + ext("https://blog.projectmaterials.com/quick-answers/materials/astm-a216-wcb-cast-steel/", "A216 WCB overview") + ". Temperature ranges follow the " + ext("https://wermac.org/valves/valves_casting_materials.html", "casting material service table") + "."),
    h2("temperature", "How Temperature Picks the Grade"),
    svg(_SVG, "Published service temperature ranges for the three valve body materials. WCB covers −29 to 425 °C, LCC −46 to 345 °C and CF8M −268 to 649 °C.", 360),
    h3("Below zero"),
    p("WCB has no guaranteed impact toughness and can become brittle below −29 °C (−20 °F). LCC fills that gap: the casting is normalised and tempered, or quenched and tempered, and three Charpy specimens at −46 °C must average at least 20.3 J (15 ft lb), with none below 16.3 J (12 ft lb)."),
    h3("High temperature"),
    p("For CF8M the casting table asks for carbon of 0.04% or more above 425 °C. Emerson's rating bulletin uses 538 °C as the point for that rule, so check the edition your project quotes."),
    h3("Pressure falls as temperature rises"),
    p("For all valve body materials, the rating class decides the allowable pressure at each temperature. A Class 150 WCB valve is good for 19.6 bar at −29 to 38 °C, 13.8 bar at 200 °C and 6.5 bar at 400 °C, according to the " + ext("https://www.emerson.com/is/content/emerson/en/final-control/isolation-valves/bu-content/documents/ISV-BLT-Pressure-Temperature-Ratings-ASME-16.34-VCBUL-04493-EN.pdf", "ASME B16.34 rating tables") + ". Our guide to " + link("/valve-pressure-classes-explained", "valve pressure classes") + " shows how to read them."),
    h2("services", "Where Each Grade Is Used"),
    rows([
        ("WCB", "Gate, globe, check and ball valve bodies, pump casings and cast fittings. Refinery and petrochemical lines, fire water and utilities, in non corrosive water, oil and gas."),
        ("LCC", "LNG regasification, NGL fractionation, arctic pipeline block and pig valves, blowdown valves and cryogenic storage, plus cold climate, refrigeration and depressurisation duty."),
        ("CF8M", "Chemical, food and petrochemical service. The molybdenum adds corrosion resistance, and the table also lists it for non corrosive service at very low or very high temperature."),
    ]),
    dyk("WCB and LCC look almost identical on paper, but LCC's tighter carbon limit (0.25% against 0.30%) and higher manganese allowance are what let it pass an impact test at −46 °C. One reference puts the premium for the similar LCB grade at 15 to 25% over WCB."),
    h3("Sour service"),
    p("For H2S service the WCB overview calls for heat treatment to 22 HRC maximum under NACE MR0175, and possibly 100% volumetric NDE. These are not in the base A216 grade, so write them into the order."),
    h2("choose", "Choosing Valve Body Materials for a Line"),
    twocol([
        ("Start with WCB when", "bi-check-circle", [
            "Minimum design temperature is −29 °C or above",
            "The fluid is not corrosive to carbon steel",
            "Upper temperature stays at or below 425 °C",
            "You want the lowest cost: WCB is the price baseline",
        ]),
        ("Move to LCC or CF8M when", "bi-arrow-right-circle", [
            "Design or blowdown temperature drops below −29 °C (LCC to −46 °C)",
            "Colder still, or corrosive media: CF8M",
            "Service runs above 425 °C in stainless: specify carbon 0.04% min",
            "Food or chemical duty, where the references list CF8M",
        ]),
    ]),
    p("Valve body materials are only part of the choice. Seats and trim follow their own limits, covered in " + link("/ball-valve-seat-materials-explained", "ball valve seat materials") + ", and every finished valve still goes through the shell and seat tests in " + link("/api-598-valve-testing-explained", "API 598 valve testing") + "."),
    p("To check a shell test figure for a given rating, the " + ext("https://zentacalculator.com/engineering/hydrostatic-test-pressure/", "hydrostatic test pressure calculator") + " works out the test pressure from the design pressure. For a wider look at valve choice, read our " + link("/blog/how-to-select-the-right-industrial-valve", "valve selection article") + "."),
    h2("faq", "Frequently Asked Questions"),
    faq([
        ("Is LCB the same as LCC?", "No. Both are A352 grades tested at −46 °C, but LCB allows 0.30% carbon and has a lower minimum strength (about 450 MPa tensile and 240 to 245 MPa yield), while LCC is limited to 0.25% carbon with 485 MPa tensile and 275 MPa yield."),
        ("What is the forged equivalent of each casting?", "Use A105 with WCB, A350 LF2 with LCC (and LCB), and A182 F316 with CF8M."),
        ("Can CF8 replace CF8M?", "Only where molybdenum is not needed. CF8 is cast 304 with 8 to 11% nickel and at most 0.5% molybdenum, so it lacks the extra corrosion resistance that CF8M's 2 to 3% molybdenum gives."),
        ("How does WCC differ from WCB?", "WCC has 0.25% carbon and up to 1.20% manganese, which raises minimum yield to 275 MPa. One reference prices it at a 5 to 10% premium over WCB."),
    ]),
]
