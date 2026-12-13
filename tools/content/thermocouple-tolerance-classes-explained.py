META = {
    "category": "temperature-measurement-guides",
    "title": "Thermocouple Tolerance Classes (IEC 60584) Explained",
    "keyword": "thermocouple tolerance",
    "subtitle": "What Class 1, 2 and 3 mean under IEC 60584 1, the full tolerance table for types K, N, J, T, E, R, S and B, worked examples at real process temperatures, and how the IEC classes line up with ASTM E230 special and standard limits",
    "meta_title": "Thermocouple Tolerance Classes (IEC 60584)",
    "meta_description": "IEC 60584 thermocouple tolerance classes 1, 2 and 3 for types K, N, J, T, E, R, S and B, worked examples, a chart and a comparison with ASTM E230 limits.",
    "summary": "The IEC 60584 Class 1, 2 and 3 tolerances for each thermocouple type, how to work out the limit at your temperature, and how they compare with ASTM E230 special and standard limits.",
    "card_title": "Thermocouple Tolerance Classes",
    "author": "SWME Technical Staff",
    "published": "2026-12-13",
    "status": "published",
    "sort_order": 19,
    "thumbnail": "thumbnail.webp",
}

_C = "#d9480f"
_T = "#a33608"


def _x(t):
    return 80 + t * 0.52


def _y(e):
    return 320 - e * 28


def _curve(fn, t0, t1, col, dash=""):
    pts = " ".join(f"{_x(t):.1f},{_y(fn(t)):.1f}" for t in range(t0, t1 + 1, 10))
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<polyline points="{pts}" fill="none" stroke="{col}" stroke-width="3"{d}/>'


def _chart():
    o = []
    for e in range(0, 11, 2):
        y = _y(e)
        o.append(f'<line x1="80" y1="{y}" x2="740" y2="{y}" stroke="#e9ecef"/>')
        o.append(f'<text x="72" y="{y + 4}" text-anchor="end" font-size="12" fill="#495057">±{e}</text>')
    for t in range(0, 1201, 200):
        o.append(f'<text x="{_x(t):.0f}" y="338" text-anchor="middle" font-size="12" fill="#495057">{t}</text>')
    o.append('<line x1="80" y1="320" x2="740" y2="320" stroke="#495057" stroke-width="2"/>')
    o.append('<line x1="80" y1="40" x2="80" y2="320" stroke="#495057" stroke-width="2"/>')
    o.append('<text x="410" y="358" text-anchor="middle" font-size="12" fill="#343a40">Measured temperature, °C</text>')
    o.append('<text x="24" y="180" text-anchor="middle" font-size="12" fill="#343a40" transform="rotate(-90 24 180)">Tolerance, °C</text>')
    o.append(_curve(lambda t: max(2.5, 0.0075 * t), 0, 1200, _C))
    o.append(_curve(lambda t: max(1.5, 0.004 * t), 0, 1000, "#1971c2"))
    o.append(_curve(lambda t: max(2.2, 0.0075 * t), 0, 1200, "#e8590c", "7 5"))
    o.append(_curve(lambda t: max(1.1, 0.004 * t), 0, 1200, "#5f3dc4", "7 5"))
    leg = (("IEC Class 2 (2.5 °C or 0.0075·|t|)", _C, ""), ("ASTM standard (2.2 °C or 0.75%)", "#e8590c", "7 5"),
           ("IEC Class 1 (1.5 °C or 0.004·|t|, to 1000 °C)", "#1971c2", ""), ("ASTM special (1.1 °C or 0.4%)", "#5f3dc4", "7 5"))
    o.append('<rect x="100" y="48" width="330" height="96" rx="8" fill="#fff" stroke="#dee2e6"/>')
    for i, (lab, col, dash) in enumerate(leg):
        y = 68 + i * 21
        d = f' stroke-dasharray="{dash}"' if dash else ""
        o.append(f'<line x1="112" y1="{y - 4}" x2="146" y2="{y - 4}" stroke="{col}" stroke-width="3"{d}/>')
        o.append(f'<text x="154" y="{y}" font-size="12" fill="#343a40">{lab}</text>')
    return "".join(o)


BODY = [
    takeaways([
        "IEC 60584 1 gives each thermocouple type up to three tolerance classes. Class 1 is the tightest, and Class 3 mostly covers low temperatures down to −200 °C.",
        "Each limit is a fixed value or a percentage of the temperature, whichever is greater. For Type K, Class 1 is ±1.5 °C up to 375 °C and ±0.004·|t| above it.",
        "The classes apply to new wire as delivered. They do not allow for drift in service, so a sensor that has run hot for years may no longer meet them.",
        "ASTM E230 special limits match IEC Class 1 above about 375 °C for Type K, but are tighter at low temperature (±1.1 °C against ±1.5 °C).",
    ]),
    p("A <strong>thermocouple tolerance</strong> class tells you how far a new sensor's output may sit from the reference table before it is out of specification. It is the first number to check when a reading disagrees with a gauge or an RTD next to it."),
    p("When you order " + link("/rtd-thermocouples", "RTDs and thermocouples") + " from us, the class is part of the specification, alongside type, sheath and thermowell."),
    h2("scope", "What the 2013 Edition Covers"),
    p("IEC 60584 1, edition 3.0 from August 2013, replaced the 1995 reference tables and merged in the tolerances that used to sit in IEC 60584 2 from 1982. The "
      + ext("https://standards.iteh.ai/catalog/standards/iec/ec872539-2751-4fa2-bd0e-881b9eadf16d/iec-60584-1-2013", "IEC 60584 1 catalogue page") + " lists it as a technical revision."),
    p("The edition also defines the reference functions as polynomials, limits the Type K polynomial to 1300 °C, and standardises the tungsten rhenium Types C and A for the first time. Our " + link("/thermocouple-types-explained", "thermocouple types guide") + " covers which type suits which range."),
    h3("What the tolerance actually covers"),
    p("The standard defines tolerance as the maximum initial deviation from the EMF specification. It applies to wire normally 0.13 to 3.2 mm in diameter as delivered to the user, and it does not allow for calibration drift during use."),
    p("TC Direct's " + ext("https://tcdirect.co.uk/thermocouple-sensors/thermocouple-accuracies.aspx", "thermocouple accuracy guide") + " makes the same point from the maker's side: sheath and construction affect the finished sensor, so it cannot be made to match the tables exactly."),
    h2("table", "IEC 60584 Thermocouple Tolerance by Class"),
    p("The values below come from SAB's " + ext("https://sab-cable.com/cables-wires-harnessing-temperature-measurement/technical-data/temperature-measurement-technical-data-instructions/mineral-insulated-thermocouples/tolerances-of-thermocouples.html", "thermocouple tolerance table") + " and TC Direct, which agree wherever both list a type. "
      "In every case the larger of the two figures applies; |t| is the temperature in °C without its sign."),
    table(["Type", "Class 1", "Class 2", "Class 3"],
          [["K, N", "±1.5 °C or 0.004·|t|, −40 to 1000 °C", "±2.5 °C or 0.0075·|t|, −40 to 1200 °C", "±2.5 °C or 0.015·|t|, −200 to 40 °C"],
           ["J", "±1.5 °C or 0.004·|t|, −40 to 750 °C", "±2.5 °C or 0.0075·|t|, −40 to 750 °C", "None"],
           ["T", "±0.5 °C or 0.004·|t|, −40 to 350 °C", "±1 °C or 0.0075·|t|, −40 to 350 °C", "±1 °C or 0.015·|t|, −200 to 40 °C"],
           ["E", "±1.5 °C or 0.004·|t|, −40 to 800 °C", "±2.5 °C or 0.0075·|t|, −40 to 900 °C", "±2.5 °C or 0.015·|t|, −200 to 40 °C"],
           ["R, S", "±1 °C to 1100 °C, then ±[1 + 0.003(t − 1100)] °C to 1600 °C", "±1.5 °C or 0.0025·|t|, 0 to 1600 °C", "None"],
           ["B", "None", "±1.5 °C or 0.0025·|t|, 600 to 1700 °C", "±4 °C or 0.005·|t|, 600 to 1700 °C"]]),
    p("For Type K Class 1, 1.5 divided by 0.004 is 375 °C, so the fixed ±1.5 °C rules below 375 °C and the percentage rules above it. For Class 2 the crossover is 2.5 divided by 0.0075, about 333 °C."),
    h2("worked", "Worked Examples at Process Temperatures"),
    p("These limits apply to a new sensor at the temperature shown. We worked them out from the table above and from the ASTM E230 limits in Pelican Wire's " + ext("https://pelicanwire.com/resources/thermocouple-wire-resources/thermocouple-tolerances/", "thermocouple wire tolerance table") + "."),
    table(["Duty", "IEC Class 1", "IEC Class 2", "ASTM special", "ASTM standard"],
          [["Type T at 100 °C", "±0.5 °C", "±1 °C", "±0.5 °C", "±1 °C"],
           ["Type K at 200 °C", "±1.5 °C", "±2.5 °C", "±1.1 °C", "±2.2 °C"],
           ["Type K at 800 °C", "±3.2 °C", "±6 °C", "±3.2 °C", "±6 °C"],
           ["Type S at 1300 °C", "±1.6 °C", "±3.25 °C", "±1.3 °C", "±3.25 °C"]]),
    p("Above the crossover, Class 1 and the ASTM special limit for Type K give the same number; below it, ASTM special is tighter. For Type S at 1300 °C, ASTM special (0.1%) is tighter than IEC Class 1."),
    svg(_chart(), "Type K tolerance against temperature, from the IEC 60584 classes and the ASTM E230 limits. Solid lines are IEC, dashed lines are ASTM; above roughly 375 °C each pair runs together.", 370,
        "Line chart of Type K thermocouple tolerance from 0 to 1200 degrees Celsius for IEC Class 1 and Class 2 and ASTM special and standard limits"),
    p("The " + ext("https://zentacalculator.com/engineering/instrument-accuracy/", "instrument accuracy calculator") + " helps you combine the sensor tolerance with the transmitter and indicator accuracy to see the error for the whole loop."),
    h2("astm", "IEC Classes Against ASTM E230 Limits"),
    p("DwyerOmega's " + ext("https://www.dwyeromega.com/en-gb/resources/thermocouple-specifications-faq", "thermocouple specifications FAQ") + " maps them roughly: special limits are about Class 1, standard limits about Class 2, and extension grade about Class 3, with the values a little different."),
    h3("Where the two systems differ"),
    p("ASTM E230 is written from 0 °C upward; Pelican notes that material is normally selected to meet tolerances above 0 °C and that sub zero tolerances usually need special selection. IEC Class 1 and 2 start at −40 °C, and Class 3 runs down to −200 °C."),
    p("ASTM uses percentages of temperature: special limits of 0.4% for K, N, J, E and T, and 0.1% for R and S. IEC writes the same idea as multipliers, 0.004·|t| for Class 1 on K, N, J, E and T."),
    h3("Extension cables"),
    p("DwyerOmega describes extension grade wire as meeting standard limits over a shorter range, for runs that do not see significant temperature along their length. Our "
      + link("/thermocouple-extension-wire-vs-compensating-cable", "extension wire vs compensating cable guide") + " explains why the cable adds its own error."),
    h2("service", "Keeping a Sensor Inside Its Class"),
    p("Since a thermocouple tolerance class only applies to new wire, the way to know a sensor is still in class is to check it. Our " + link("/how-to-calibrate-a-temperature-sensor-with-a-dry-block-calibrator", "dry block calibration guide") + " covers the method, and our "
      + link("/test-calibration", "test and calibration equipment") + " covers the tools."),
    p("Pelican's tolerance table carries a warning that the limits may not apply if the wire is used at higher temperatures. The IEC Type J note goes further: after use above 760 °C, its output below 760 °C may no longer conform."),
    p("For a measurement point that matters, order Class 1 and fit a " + link("/temperature-transmitters", "temperature transmitter") + " close to the head, so the long cable run carries a 4 to 20 mA signal instead of millivolts. The "
      + ext("https://www.instrumentationblog.in/category/process-instrumentation/temperature-measurements/", "temperature measurement articles") + " cover the transmitter side in more depth."),
    dyk("ASTM states its tolerances in °C first; the °F tolerance is 1.8 times the °C value, and the percentage limits are always worked out from the temperature in °C."),
    h2("faq", "Frequently Asked Questions"),
    faq([
        ("Is Class 1 always better than ASTM special limits?", "No. For Type K below about 375 °C, ASTM special allows ±1.1 °C against ±1.5 °C for Class 1. Above that they are the same."),
        ("Why is there no Class 3 for Type J, R or S?", "Class 3 covers low temperatures down to −200 °C, and IEC only lists it for K, N, T, E and B. Type B Class 3 is a high temperature limit from 600 to 1700 °C."),
        ("Does the class apply to a mineral insulated sensor?", "It applies to the thermocouple wire inside. SAB publishes its mineral insulated cable to the DIN EN 60584 classes; our " + link("/mineral-insulated-thermocouple-cable-explained", "mineral insulated cable guide") + " covers the construction."),
    ]),
]
