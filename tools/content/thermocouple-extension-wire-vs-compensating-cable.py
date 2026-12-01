META = {
    "category": "temperature-measurement-guides",
    "title": "Thermocouple Extension Wire vs Compensating Cable",
    "keyword": "thermocouple extension wire",
    "subtitle": "What IEC 60584 Part 3 says about extension and compensating cables, tolerance classes, temperature limits, colour codes, polarity errors and when each one fits",
    "meta_title": "Thermocouple Extension Wire vs Compensating Cable",
    "meta_description": "Thermocouple extension wire vs compensating cable: IEC and ASTM tolerances, temperature limits, colour codes, copper and polarity errors, and how to choose.",
    "summary": "Why a thermocouple needs its own cable back to the instrument, how extension and compensating grades differ, and the wiring errors that shift a reading.",
    "card_title": "Extension Wire vs Compensating Cable",
    "author": "SWME Technical Staff",
    "published": "2026-12-01",
    "status": "published",
    "sort_order": 11,
    "thumbnail": "thumbnail.webp",
    "infographic": {
        "layout": "compare",
        "title": "Extension vs Compensating Cable",
        "alt": "Infographic comparing thermocouple extension cable and compensating cable on alloy, code, temperature limit and cost",
        "columns": [
            ["Extension (X)", ["Same nominal alloy as the thermocouple", "Codes such as KX, JX, TX, NX", "IEC range minus 25 to 200 °C for K, J, E and N", "Costs more than compensating"]],
            ["Compensating (C)", ["Cheaper alloys that match the EMF over a limited range", "Codes such as KCA, KCB, RCA, SCB", "0 to 100 °C or 0 to 150 °C for K types", "The only option for R, S and B"]],
        ],
    },
}

_C = "#d9480f"
_T = "#a33608"


def _t(x, y, s, size=13, w="700", fill=_T, anchor="middle"):
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{size}" font-weight="{w}" fill="{fill}">{s}</text>'


def _circuit(y, cable_col, cable_lbl, result, ok):
    col = "#2b8a3e" if ok else "#c92a2a"
    return (
        # hot junction
        f'<circle cx="70" cy="{y + 30}" r="9" fill="{_C}"/>'
        + f'<line x1="70" y1="{y + 30}" x2="230" y2="{y + 18}" stroke="#2b8a3e" stroke-width="3"/>'
        + f'<line x1="70" y1="{y + 30}" x2="230" y2="{y + 42}" stroke="#adb5bd" stroke-width="3"/>'
        + _t(70, y + 62, "200 °C", 12, "700", _T)
        # head
        + f'<rect x="230" y="{y + 6}" width="50" height="48" rx="6" fill="#fff" stroke="#495057" stroke-width="2"/>'
        + _t(255, y + 70, "Head 40 °C", 12, "700", "#495057")
        # cable
        + f'<line x1="280" y1="{y + 18}" x2="520" y2="{y + 18}" stroke="{cable_col}" stroke-width="4"/>'
        + f'<line x1="280" y1="{y + 42}" x2="520" y2="{y + 42}" stroke="{cable_col}" stroke-width="4" stroke-dasharray="{"" if ok else ""}"/>'
        + _t(400, y + 10, cable_lbl, 12, "700", "#495057")
        # instrument
        + f'<rect x="520" y="{y}" width="90" height="60" rx="8" fill="#fff1ea" stroke="{_C}" stroke-width="2"/>'
        + _t(565, y + 26, "Instrument", 12, "700", _T) + _t(565, y + 44, "CJC at 20 °C", 11, "400", "#555")
        + _t(700, y + 26, "Reads", 12, "400", "#555") + _t(700, y + 46, result, 15, "700", col)
    )


_diag = (
    _circuit(30, "#2b8a3e", "Matching cable (X or C grade)", "200 °C", True)
    + _circuit(150, "#b87333", "Plain copper cable", "180 °C", False)
    + _t(400, 275, "With copper, the 40 to 20 °C stretch of cable adds no signal, so the reading is low by about 20 °C", 12, "400", "#555")
)

BODY = [
    takeaways([
        "Thermocouple extension wire uses the same nominal alloys as the sensor. Compensating cable uses cheaper alloys that match its EMF only over a limited range.",
        "Under IEC 60584 Part 3, KX extension cable covers minus 25 to 200 °C, while KCA and KCB compensating cables stop at 150 °C and 100 °C.",
        "Copper cable between the head and the instrument leaves out the signal from that stretch, so the reading is wrong by about the temperature difference along it.",
        "IEC cables have a white negative conductor. ANSI cables have a red negative, which is easy to wire as positive by mistake.",
    ]),
    p("A thermocouple's signal is made along the whole length of its conductors, so the cable from the sensor head to the transmitter or controller has to carry on that signal correctly. That is the job of <strong>thermocouple extension wire</strong> and compensating cable. SWME supplies " + link("/rtd-thermocouples", "RTDs and thermocouples") + " with the matching cable grade, and our guide to " + link("/thermocouple-types-explained", "thermocouple types") + " explains the sensor side."),
    toc([("why", "Why the cable matters"), ("define", "Extension vs compensating cable"), ("iec", "IEC tolerances and limits"),
         ("astm", "ASTM limits of error"), ("colour", "Colour codes"), ("example", "Worked example of wiring errors"),
         ("choose", "Choosing thermocouple extension wire or compensating cable"), ("mistakes", "Common mistakes"), ("faq", "FAQ")]),
    h2("why", "Why the Cable Matters"),
    p("A thermocouple produces a voltage that depends on the temperature difference between its hot junction and the point where its alloys meet copper. The instrument measures the temperature at its own terminals and adds the matching voltage, which is called cold junction compensation. If that reference temperature is wrong, the error goes straight into the reading."),
    p("If plain copper runs from a hot terminal head to the instrument, the junction with copper sits at the head, not at the instrument. The instrument then compensates for the wrong temperature. A cable made of the right alloys moves that junction back to the instrument terminals, where the compensation is measured. Type K produces about 41 µV per °C, so even a few hundred microvolts of cable error is several degrees."),
    h2("define", "Extension vs Compensating Cable"),
    p("IEC 60584 Part 3 defines both. Extension cable has conductors of the same nominal composition as the thermocouple and is coded with the type letter plus X, for example KX or JX. Compensating cable uses conductors of a different composition and is coded with the type letter plus C, for example KCA or SCB. The A and B suffixes mark different tolerances over different temperature ranges. The standard's " + ext("https://cdn.standards.iteh.ai/samples/14060/43486f08ec8444d09424ed51ac5db8f7/IEC-60584-3-2007.pdf", "published sample of IEC 60584 Part 3") + " includes the definitions and the tolerance table."),
    INFOGRAPHIC,
    p("TC Direct's page on " + ext("https://www.tcdirect.co.uk/thermocouple-cable/thermocouple-extension-compensating.aspx", "extension and compensating cable") + " explains that compensating cable uses lower cost alloys that match only up to a set interconnection temperature. There is no extension cable for types R and S, so RCA, RCB, SCA or SCB is used, with the A grade more accurate to 100 °C and the B grade usable to 200 °C. It also notes that KCA is little known and generally unavailable."),
    h2("iec", "IEC 60584 Part 3 Tolerances and Limits"),
    p("Tolerance is the extra deviation, in microvolts, that thermocouple extension wire or compensating cable may add to the circuit. The °C figure is the equivalent at the measuring junction temperature shown."),
    table(["Cable", "Class 1", "Class 2", "Cable temperature range", "Junction temperature for °C value"], [
        ["KX, NX", "±60 µV (1.5 °C)", "±100 µV (2.5 °C)", "minus 25 to 200 °C", "900 °C"],
        ["JX", "±85 µV (1.5 °C)", "±140 µV (2.5 °C)", "minus 25 to 200 °C", "500 °C"],
        ["EX", "±120 µV (1.5 °C)", "±200 µV (2.5 °C)", "minus 25 to 200 °C", "500 °C"],
        ["TX", "±30 µV (0.5 °C)", "±60 µV (1.0 °C)", "minus 25 to 100 °C", "300 °C"],
        ["KCA, NC", "", "±100 µV (2.5 °C)", "0 to 150 °C", "900 °C"],
        ["KCB", "", "±100 µV (2.5 °C)", "0 to 100 °C", "900 °C"],
        ["RCA, SCA", "", "±30 µV (2.5 °C)", "0 to 100 °C", "1000 °C"],
        ["RCB, SCB", "", "±60 µV (5.0 °C)", "0 to 200 °C", "1000 °C"],
    ]),
    p("The standard notes that the cable's insulation can narrow these ranges, and that the °C equivalents get larger at lower junction temperatures."),
    h2("astm", "ASTM Limits of Error"),
    p("North American cable is graded under ASTM E230 as standard or special limits of error. Tempco's " + ext("https://www.tempco.com/Tempco/Resources/Engineering-Data/Thermocouple-Extension-Wire-Color-Code--Specs.htm", "extension wire specification table") + " lists these values:"),
    rows([
        ("JX, KX, NX", "0 to 200 °C, ±2.2 °C standard, ±1.1 °C special."),
        ("EX", "0 to 200 °C, ±1.7 °C standard, ±1.1 °C special."),
        ("TX", "0 to 100 °C, ±1.0 °C standard, ±0.5 °C special."),
        ("RX, SX", "Copper and copper alloy compensating wire, 0 to 200 °C, ±5 °C, no special grade."),
    ], "ASTM extension wire grades"),
    h2("colour", "Colour Codes"),
    p("Under IEC 60584 Part 3 the negative conductor is white for every type, and the positive conductor and outer sheath carry the type colour: green for K, black for J, brown for T, violet for E, pink for N, orange for R and S, and grey for B. Under the ANSI code the negative is red for every type, and type K extension wire has a yellow positive and a yellow jacket. Eurotherm's article on " + ext("https://www.eurotherm.com/?p=84751", "thermocouple cable mistakes") + " warns that red is negative on North American cable but positive in Japan and Germany, so it is easy to mistake. This guide to " + ext("https://www.instrumentationblog.in/thermocouple-polarity-identification/", "identifying thermocouple polarity") + " also covers a magnet test and a heated junction check."),
    dyk("IEC 60584 Part 3 reserves a blue sheath for intrinsically safe circuits, so on those cables the thermocouple type has to be identified some other way."),
    h2("example", "Worked Example of Wiring Errors"),
    p("Eurotherm adds up the signal piece by piece to show how each wiring fault shifts the reading. Using that method, take a process at 200 °C, a terminal head at 40 °C and a controller whose terminals sit at 20 °C. Treating the signal as degrees for simplicity, the thermocouple gives the 200 to 40 °C part, the cable gives the 40 to 20 °C part, and the controller's compensation adds the last 20 °C."),
    svg(_diag, "Thermocouple circuit with a 40 °C head and a 20 °C controller: the matching cable reads correctly, plain copper reads about 20 °C low", 300),
    rows([
        ("Correct cable", "160 + 20 + 20 = 200 °C. The reading is right even though the head is hot."),
        ("Copper cable", "160 + 0 + 20 = 180 °C. The controller reads low, so the process settles about 20 °C high."),
        ("Cable crossed at both ends", "160 minus 20 + 20 = 160 °C. Eurotherm says this error is about twice the head to controller difference and can reach about 100 °C."),
    ], "What the controller sees"),
    p("Using the wrong cable type is just as bad. Eurotherm describes type J cable crossed onto type R thermocouples. J gave about five times the output of R, the controller read low and about $9,000 of silicon carbide heating elements burned out. WIKA's list of " + ext("https://blog.wika.com/us/products/temperature-products/https-blog-wika-com-us-products-temperature-products-six-common-causes-thermocouple-temperature-measurement-errors/", "common causes of thermocouple errors") + " includes reversed polarity and a transmitter set to the wrong thermocouple type."),
    h2("choose", "Choosing Thermocouple Extension Wire or Compensating Cable"),
    twocol([
        ("Choose extension", "bi-check-circle", ["The head or cable route runs above 100 °C", "You need the tighter X grade tolerance", "Types K, J, T, E and N where the cost is acceptable"]),
        ("Choose compensating", "bi-piggy-bank", ["Types R, S and B, which have no extension grade", "Very long type K or N runs where cost matters", "The cable stays below 100 °C (KCB) or 150 °C (KCA)"]),
    ]),
    p("Tempsens ranks the " + ext("https://tempsens.com/blog/difference-between-extension-compensating-and-thermocouple-conductors", "cost of thermocouple, extension and compensating conductors") + " in that order, with compensating the cheapest. TC Direct adds that for type K the saving mainly pays on very long runs. Another option is to mount a transmitter in the head: ABB notes that a " + ext("https://new.abb.com/products/measurement-products/measurement-products-blog/head-mount-and-field-mount-temperature-transmitters", "head mount transmitter") + " connects without compensating cable and sends 4 to 20 mA or HART over ordinary copper. Our " + link("/temperature-transmitter-basics", "temperature transmitter guide") + " and SWME's " + link("/temperature-transmitters", "temperature transmitters") + " page cover that route, and our article on " + link("/blog/rtd-vs-thermocouple-high-temperature-guide", "RTD vs thermocouple at high temperature") + " helps with the sensor choice. More reading is in these " + ext("https://www.instrumentationblog.in/category/process-instrumentation/temperature-measurements/", "temperature measurement articles") + "."),
    h2("mistakes", "Common Mistakes to Avoid"),
    mistakes([
        ("Running copper from a hot head.", "The reading is wrong by about the temperature difference between head and instrument."),
        ("Wiring ANSI red as positive.", "Red is negative on ANSI cable. Crossing both ends gives about twice the error."),
        ("Using KCB above 100 °C.", "Its IEC range is 0 to 100 °C. Use KCA to 150 °C or KX to 200 °C."),
        ("Mixing cable types.", "The cable's microvolts per degree must match the thermocouple type."),
    ]),
    h2("faq", "Frequently Asked Questions"),
    faq([
        ("Is thermocouple extension wire more accurate than compensating cable?", "Usually yes. IEC 60584 Part 3 gives KX a class 1 tolerance of ±60 µV, while KCA and KCB have a single tolerance of ±100 µV over a narrower range."),
        ("Why is there no extension cable for type R or S?", "No extension grade is made for them, so RCA, RCB, SCA or SCB compensating cable is used. Tempsens ranks compensating as the cheapest of the three conductor grades."),
        ("Do I need special connectors?", "Yes. Thermocouple connectors are colour coded to match the cable type, and Eurotherm notes the same colour rule applies to them."),
    ]),
]
