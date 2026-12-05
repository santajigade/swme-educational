META = {
    "category": "industrial-valve-guides",
    "title": "API 598 Valve Testing Explained: Shell, Seat Tests, Durations and Leakage Rates",
    "keyword": "API 598",
    "subtitle": "What the 2023 edition covers, which tests apply to which valves, test pressures with a Class 300 worked example, minimum durations, allowable leakage and how it compares with API 6D and ISO 5208",
    "meta_title": "API 598 Valve Testing Explained",
    "meta_description": "API 598 valve testing explained: shell, backseat and closure tests, test pressures, a Class 300 example, minimum durations, leakage rates, API 6D and ISO 5208.",
    "summary": "What API 598 requires when gate, globe, ball, plug, check and butterfly valves are pressure tested: tests, pressures, durations and allowable leakage.",
    "card_title": "API 598 Valve Testing Explained",
    "author": "SWME Technical Staff",
    "published": "2026-12-05",
    "status": "published",
    "sort_order": 13,
    "thumbnail": "thumbnail.webp",
    "infographic": {
        "layout": "compare",
        "title": "Shell Test vs Seat Closure Test",
        "alt": "Infographic comparing the API 598 shell test, which pressurises the whole body at 1.5 times the rating, with the closure tests, which check seat leakage at 1.1 times the rating or at 4 to 7 bar gas",
        "steps": [
            ["Shell test", "Pressurises the body, bonnet and joints."],
            ["Closure test", "Checks leakage past the closed seat."],
        ],
        "columns": [
            ["Shell test", ["Required for every valve type", "1.5 times the 38 °C rating", "Proves body, bonnet and joints", "No visible leakage allowed"]],
            ["Closure tests", ["Low pressure gas at 4 to 7 bar", "High pressure at 1.1 times the rating", "Proves the seat seals", "Leakage limit depends on seat type and size"]],
        ],
    },
}

_C = "#e67700"
_T = "#a35400"


def _t(x, y, s, size=13, w="700", fill=_T, anchor="start"):
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{size}" font-weight="{w}" fill="{fill}">{s}</text>'


_X0, _K = 190, 7.0  # x of 0 bar, px per bar


def _bar(y, val, label, sub, col, rng=None):
    w = val * _K
    out = f'<rect x="{_X0}" y="{y}" width="{w:.1f}" height="34" rx="4" fill="{col}"/>'
    if rng:
        out += (f'<line x1="{_X0 + rng[0] * _K:.1f}" y1="{y + 17}" x2="{_X0 + rng[1] * _K:.1f}" y2="{y + 17}" stroke="#343a40" stroke-width="2"/>'
                f'<line x1="{_X0 + rng[0] * _K:.1f}" y1="{y + 7}" x2="{_X0 + rng[0] * _K:.1f}" y2="{y + 27}" stroke="#343a40" stroke-width="2"/>'
                f'<line x1="{_X0 + rng[1] * _K:.1f}" y1="{y + 7}" x2="{_X0 + rng[1] * _K:.1f}" y2="{y + 27}" stroke="#343a40" stroke-width="2"/>')
    out += _t(_X0 - 10, y + 16, label, 13, "700", "#343a40", "end")
    out += _t(_X0 - 10, y + 32, sub, 11, "400", "#555", "end")
    out += _t(_X0 + w + 10 + (20 if rng else 0), y + 23, f"{val:g} bar" if not rng else "4 to 7 bar", 13, "700", {"#ffd8a8": _T, "#adb5bd": "#495057"}.get(col, col))
    return out


_grid = "".join(
    f'<line x1="{_X0 + b * _K}" y1="40" x2="{_X0 + b * _K}" y2="300" stroke="#dee2e6" stroke-width="1"/>'
    + _t(_X0 + b * _K, 318, f"{b}", 12, "400", "#555", "middle")
    for b in (0, 20, 40, 60, 80)
)

_diag = (
    _grid
    + _t(_X0 + 40 * _K, 340, "Test pressure, bar(g)", 12, "700", "#343a40", "middle")
    + _t(400, 26, "Class 300 WCB valve: API 598 test pressures", 15, "700", _T, "middle")
    + _bar(50, 5.5, "Low pressure closure", "air or nitrogen", "#ffd8a8", (4, 7))
    + _bar(110, 51.1, "Rating at 38 °C", "ASME B16.34, 740 psig", "#adb5bd")
    + _bar(170, 56.2, "High pressure closure", "1.1 × rating, 814 psig", "#f59f00")
    + _bar(230, 76.5, "Shell test", "1.5 × rating, 1,110 psig", "#e67700")
)

BODY = [
    takeaways([
        "API 598, 11th edition (February 2023), covers inspection and pressure testing of gate, globe, plug, ball, check and butterfly valves.",
        "The shell test is required on every valve at 1.5 times the 38 °C rating; closure tests run at 1.1 times the rating or at 4 to 7 bar gas.",
        "Minimum test times range from 15 seconds for small valves to 600 seconds for the shell of valves above NPS 24.",
        "Resilient seated valves must show no visible leakage; metal seated valves are allowed a small number of drops or bubbles per minute above NPS 2.",
    ]),
    p("<strong>API 598</strong>, Valve Inspection and Testing, sets out how valves are inspected and pressure tested. It applies to resilient seated, nonmetallic seated and metal seated valves. SWME supplies " + link("/industrial-valves", "industrial valves") + " tested to the standards the project specifies, and our " + link("/types-of-industrial-valves", "guide to valve types") + " explains the designs it covers."),
    toc([("scope", "Scope and related standards"), ("tests", "API 598 tests and where they apply"), ("pressure", "Test pressures and fluids"),
         ("example", "Worked example"), ("duration", "Minimum test durations"), ("leakage", "Allowable leakage"),
         ("compare", "API 598 vs API 6D and ISO 5208"), ("practice", "Witnessing and practical points"), ("mistakes", "Common mistakes"), ("faq", "FAQ")]),
    h2("scope", "Scope and Related Standards"),
    p("The current edition is the 11th, published in February 2023. A " + ext("https://cncontrolvalve.com/api-standard-598-valve-inspection-and-testing-2023-11-edition", "summary of the 2023 edition") + " lists its scope: inspection, examination, supplementary examination and pressure testing of gate, globe, plug, ball, check and butterfly valves, with other valves by agreement between purchaser and manufacturer. It works alongside product standards such as API 594, 602 and 609, ASME B16.34 and MSS SP 45, 55 and 91. API 6D also references API 598."),
    h2("tests", "API 598 Tests and Where They Apply"),
    INFOGRAPHIC,
    rows([
        ("Shell test", "Required for every valve type. It proves the body, bonnet and joints."),
        ("Backseat test", "For gate, globe and plug valves that have a backseat, but not bellows seal valves. Not applicable to butterfly, check or ball valves."),
        ("Low pressure closure test", "A gas test of the seat. Requirements vary by valve type and size, so check Table 1 of the standard for your valve."),
        ("High pressure closure test", "Required for gate, globe and plug valves above Class 600 when larger than DN 100, and above Class 1500 when DN 100 or smaller. Mandatory for lubricated plug valves."),
        ("High pressure pneumatic shell test", "Only when specified, after the hydrostatic shell test, at 110% of the 38 °C rating, with no visible leakage."),
    ], "The tests in the standard"),
    p("Both backseat and high pressure closure tests apply to gate and globe valves; our " + link("/gate-valve-vs-globe-valve", "gate valve vs globe valve") + " guide compares the two designs."),
    h2("pressure", "Test Pressures and Fluids"),
    p("For steel and nonferrous valves, the shell test is 1.5 times the pressure rating at 38 °C, rounded up to the next 25 psig. Butterfly valves in Category A use 1.5 times the maximum cold working pressure, and iron valves have fixed shell pressures, such as 66 bar (975 psig) for ductile iron Class 300. The high pressure closure and backseat tests run at 110% of the 38 °C rating, and the low pressure closure and backseat tests at 5.5 ± 1.5 bar (80 ± 20 psig)."),
    p("Shell and high pressure tests may use air, nitrogen, inert gas, kerosene, water or a noncorrosive liquid no more viscous than water, at 5 to 38 °C. Low pressure tests use only air, nitrogen or inert gas. Water may contain a water soluble oil or corrosion inhibitor. For austenitic stainless steel valves, the chloride content of the water is limited to 50 ppm."),
    h2("example", "Worked Example: Class 300 WCB Valve"),
    p("Emerson's " + ext("https://www.emerson.com/is/content/emerson/en/final-control/isolation-valves/bu-content/documents/ISV-BLT-Pressure-Temperature-Ratings-ASME-16.34-VCBUL-04493-EN.pdf", "ASME B16.34 pressure and temperature rating tables") + " give a Group 1.1 (WCB) Class 300 valve a rating of 51.1 bar, or 740 psig, at minus 29 to 38 °C. For Class 150 it is 19.6 bar (285 psig) and for Class 600, 102.1 bar (1,480 psig)."),
    table(["Test", "Rule", "Class 300 WCB result"], [
        ["Shell", "1.5 × rating, rounded up to 25 psig", "1,110 psig (about 76.5 bar)"],
        ["High pressure closure and backseat", "110% of rating", "814 psig (about 56.2 bar)"],
        ["Low pressure closure and backseat", "5.5 ± 1.5 bar gas", "4 to 7 bar (60 to 100 psig)"],
    ]),
    svg(_diag, "API 598 test pressures for a Class 300 WCB valve rated 51.1 bar at 38 °C: the shell test is 1.5 times the rating, the high pressure closure test 1.1 times, and the low pressure closure test 4 to 7 bar gas", 350),
    p("Our " + link("/valve-pressure-classes-explained", "valve pressure classes guide") + " shows how the rating falls as temperature rises, which is why the standard always works from the 38 °C value."),
    h2("duration", "Minimum Test Durations"),
    p("Table 4 of the standard sets the minimum hold time, in seconds, for each seat sealing direction:"),
    table(["Valve size", "Shell", "Backseat", "Closure, check valves", "Closure, other valves"], [
        ["NPS 2 and smaller", "15", "15", "60", "15"],
        ["NPS 2½ to 6", "60", "60", "60", "60"],
        ["NPS 8 to 12", "120", "60", "120", "120"],
        ["NPS 14 to 24", "300", "60", "120", "120"],
        ["NPS over 24", "600", "120", "240", "240"],
    ]),
    h2("leakage", "Allowable Leakage"),
    p("Resilient seated valves must show no visible leakage at any size, and the shell and backseat tests allow no visible leakage either. Metal seated valves other than check valves are allowed 0 drops and 0 bubbles up to NPS 2, then 2 drops per minute of liquid and 4 bubbles per minute of gas per NPS:"),
    table(["Valve size", "Liquid, drops per minute", "Gas, bubbles per minute"], [
        ["NPS 2 and smaller", "0", "0"],
        ["NPS 2½", "5", "10"],
        ["NPS 4", "8", "16"],
        ["NPS 6", "12", "24"],
        ["NPS 12", "24", "48"],
        ["NPS 24", "48", "96"],
        ["NPS 48", "96", "192"],
    ]),
    p("Metal seated check valves are allowed 3 mL per minute per NPS of liquid (6 mL per minute for NPS 2 and smaller) and 0.042 m³/h per NPS of gas. Leakage is based on the nominal size even for reduced bore valves, a point that matters on " + link("/ball-valves", "ball valves") + " and " + link("/check-valves", "check valves") + "."),
    dyk("API 598 converts its units as 1 mL = 16 drops = 100 bubbles, so the 24 bubbles per minute allowed on a metal seated NPS 6 gate valve is about 0.24 mL of gas per minute."),
    h2("compare", "API 598 vs API 6D and ISO 5208"),
    twocol([
        ("API 6D pipeline valves", "bi-diagram-3", [
            "Body test 1.5 × CWP, seat test 1.1 × CWP",
            "Rate A (zero leakage) for soft seated ball, pipeline gate and lubricated plug valves",
            "Chlorides limited to 30 ppm for austenitic and duplex steels",
        ]),
        ("ISO 5208", "bi-globe", [
            "Shell test 1.5 × PN at 20 °C",
            "Gas seat test at 6 ± 1 bar",
            "Leakage rates A to G; Rate A is no visible leakage",
        ]),
    ]),
    p("The " + ext("https://wermac.org/valves/valve_leakage.html", "valve leakage rate comparison") + " says API 598 maps onto ISO 5208 only loosely: its zero leakage sizes match Rate A, other metal seated valves Rates AA and CC, and check valves Rates EE and G. The 6D figures come from a " + ext("https://www.valvesonline.com.au/blog/comparison-of-internationally-accepted-valve-leaka/", "comparison of valve leakage standards") + ". SWME's " + link("/api-6d-gate-valves", "API 6D gate valves") + " are built for pipeline service. Control valves use a different scale again, covered in this guide to " + ext("https://www.instrumentationblog.in/control-valve-seat-leakage-classes/", "control valve seat leakage classes") + "."),
    h2("practice", "Witnessing and Practical Points"),
    checklist([
        ("No paint before testing", "Coatings that could mask defects must not be applied before inspection or testing; phosphatising is acceptable if it does not seal porosity."),
        ("Plan the witness", "The purchaser's inspector may witness, including by video, and the manufacturer must give notice before testing."),
        ("Ask for the certificate", "A certificate of compliance is supplied when the purchaser specifies it."),
        ("Specify double block and bleed", "Valves specified as DBB get a DBB test, which can replace the high pressure closure test."),
        ("Clean stored valves", "Valves taken from storage must be cleaned before retest and shipment."),
    ]),
    p("Our article on " + link("/blog/how-to-select-the-right-industrial-valve", "how to select the right industrial valve") + " covers the rest of the specification."),
    h2("mistakes", "Common Mistakes to Avoid"),
    mistakes([
        ("Applying the shell test pressure to the seat.", "Closure tests use 1.1 times the rating, not 1.5."),
        ("Using the rating at operating temperature.", "API 598 works from the 38 °C rating."),
        ("Expecting zero leakage from a metal seated valve above NPS 2.", "The standard allows a few drops or bubbles per minute there."),
    ]),
    h2("faq", "Frequently Asked Questions"),
    faq([
        ("What pressure does the API 598 shell test use?", "1.5 times the 38 °C rating for steel valves, rounded up to the next 25 psig."),
        ("Does API 598 allow any leakage on a soft seated ball valve?", "No. Resilient seated valves must show no visible leakage at every size."),
        ("Can a valve be tested with air instead of water?", "Yes. Air, nitrogen and inert gas are permitted for the shell and high pressure tests as well as the low pressure closure test."),
    ]),
]
