import math as _m

META = {
    "category": "temperature-measurement-guides",
    "title": "NTC vs PTC Thermistors Explained",
    "keyword": "ptc thermistor",
    "subtitle": "How NTC and PTC thermistors behave, the Beta and Steinhart Hart equations with worked examples, self heating limits, and how PTC sensors and relays protect motor windings",
    "meta_title": "NTC vs PTC Thermistors Explained",
    "meta_description": "NTC vs PTC thermistors: materials, resistance curves, Beta and Steinhart Hart equations with examples, self heating, and PTC motor protection relay values.",
    "summary": "How NTC and PTC thermistors differ, how to turn NTC resistance into temperature, how much current self heating allows, and the resistance values behind PTC motor protection.",
    "card_title": "NTC vs PTC Thermistors",
    "author": "SWME Technical Staff",
    "published": "2026-12-12",
    "status": "published",
    "sort_order": 18,
    "thumbnail": "thumbnail.webp",
}

_C = "#d9480f"
_T = "#a33608"


def _x(t):
    return 80 + t * 4


def _y(r):
    return 320 - (_m.log10(r) - 2) * (280 / 3)


def _chart():
    o = []
    # trip band 2.7 to 3.7 kOhm
    o.append(f'<rect x="80" y="{_y(3700):.1f}" width="640" height="{_y(2700) - _y(3700):.1f}" fill="#fff3bf"/>')
    o.append(f'<text x="90" y="{_y(2700) + 16:.1f}" font-size="12" fill="#8a6d00">Relay trip 2.7 to 3.7 kΩ (ABB)</text>')
    # grid and axes
    for r, lab in ((100, "100 Ω"), (1000, "1 kΩ"), (10000, "10 kΩ"), (100000, "100 kΩ")):
        y = _y(r)
        o.append(f'<line x1="80" y1="{y:.1f}" x2="720" y2="{y:.1f}" stroke="#e9ecef"/>')
        o.append(f'<text x="72" y="{y + 4:.1f}" text-anchor="end" font-size="12" fill="#495057">{lab}</text>')
    for t in range(0, 161, 20):
        x = _x(t)
        o.append(f'<line x1="{x}" y1="40" x2="{x}" y2="320" stroke="#f1f3f5"/>')
        o.append(f'<text x="{x}" y="338" text-anchor="middle" font-size="12" fill="#495057">{t}</text>')
    o.append('<line x1="80" y1="320" x2="720" y2="320" stroke="#495057" stroke-width="2"/>')
    o.append('<line x1="80" y1="40" x2="80" y2="320" stroke="#495057" stroke-width="2"/>')
    o.append('<text x="400" y="358" text-anchor="middle" font-size="12" fill="#343a40">Temperature, °C</text>')
    # NTC curve, 10 kOhm, B = 3950 K
    pts = []
    for t in range(0, 161, 4):
        r = 10000 * _m.exp(3950 * (1 / (t + 273.15) - 1 / 298.15))
        pts.append(f"{_x(t)},{_y(r):.1f}")
    o.append(f'<polyline points="{" ".join(pts)}" fill="none" stroke="#1971c2" stroke-width="3"/>')
    o.append(f'<text x="{_x(42)}" y="{_y(9000):.1f}" font-size="12" font-weight="700" fill="#1971c2">NTC, 10 kΩ at 25 °C, B = 3950 K</text>')
    # PTC illustrative curve through EPCOS limits for TNTT = 120 C
    ptc = [(0, 180), (60, 150), (100, 200), (108, 400), (113, 900), (118, 1900), (123, 4300), (128, 8000), (133, 14000), (138, 28000), (143, 55000)]
    o.append('<polyline points="' + " ".join(f"{_x(t)},{_y(r):.1f}" for t, r in ptc) + f'" fill="none" stroke="{_C}" stroke-width="3" stroke-dasharray="7 4"/>')
    for t, r, lab, anchor, dx in ((115, 1650, "≤ 1650 Ω at TNTT − 5 K", "end", -8), (125, 3990, "≥ 3990 Ω at TNTT + 5 K", "start", 8), (135, 12000, "≥ 12 kΩ at TNTT + 15 K", "end", -8)):
        o.append(f'<circle cx="{_x(t)}" cy="{_y(r):.1f}" r="5" fill="#fff" stroke="{_C}" stroke-width="2.5"/>')
        o.append(f'<text x="{_x(t) + dx}" y="{_y(r) + 4:.1f}" text-anchor="{anchor}" font-size="12" fill="{_T}">{lab}</text>')
    o.append(f'<text x="{_x(8)}" y="{_y(180) - 10:.1f}" font-size="12" font-weight="700" fill="{_T}">PTC motor sensor, TNTT 120 °C (shape illustrative)</text>')
    return "".join(o)


BODY = [
    takeaways([
        "NTC thermistors lose resistance as they warm, by about 2% to 6% per kelvin, so they suit precise sensing over a limited range and inrush current limiting.",
        "Switching PTC thermistors stay low until their Curie or reference temperature, then rise by several orders of magnitude, which makes them trip devices rather than measuring sensors.",
        "The Beta equation is fine near its reference points; the Steinhart Hart equation, fitted at three temperatures, is usually within 0.02 °C over a 200 °C range.",
        "PTC motor protection works as a sensor and relay pair: EPCOS sensors reach at least 3990 Ω at 5 K above their rated temperature, and the ABB CM MSE relay trips between 2.7 and 3.7 kΩ.",
    ]),
    p("Thermistors are ceramic or polymer resistors built to change resistance strongly with temperature. Whether you need an NTC or a <strong>PTC thermistor</strong> depends on whether you want to measure a temperature or act on one. "
      "For plant measurement we usually supply " + link("/rtd-thermocouples", "RTDs and thermocouples") + ", but thermistors sit inside many motors, drives and electronic instruments you will maintain."),
    h2("types", "Two Families, Opposite Slopes"),
    rows([
        ("NTC", "Murata makes them from oxide semiconductor ceramics of manganese, nickel and cobalt. Its usual range is about −50 to 150 °C; Wikipedia notes glass body parts up to 300 °C."),
        ("Switching PTC", "Doped barium titanate ceramic. Murata places the Curie point where resistance reaches about twice its 25 °C value; above it, resistance climbs sharply."),
        ("Silicon PTC (silistor)", "Almost linear, about 0.7% per °C according to Wikipedia; used for temperature compensation."),
        ("Polymer PTC", "Carbon particles in a crystalline polymer, sold as resettable fuses. Murata notes the trip and recovery temperatures can differ."),
    ]),
    svg(_chart(), "Resistance against temperature on a log scale. Blue: a 10 kΩ NTC with B = 3950 K, calculated with the Beta equation. Orange: a switching PTC motor sensor; the markers are EPCOS limits for the 90 to 160 °C types, the dashed line only shows the shape.", 370,
        "Log scale chart of resistance against temperature comparing a falling NTC curve with a PTC motor sensor that rises steeply near its rated temperature, with the relay trip band marked"),
    h2("ntc", "Turning NTC Resistance Into Temperature"),
    p("Murata's " + ext("https://www.murata.com/products/thermistor/library/basic/properties", "thermistor properties guide") + " works an example: with B = 3380 K, the coefficient at 50 °C is about −3.2% per °C. "
      "Platinum, by comparison, changes about 0.39% per °C, which is why our " + link("/pt100-vs-pt1000-rtd-sensors", "Pt100 and Pt1000 guide") + " deals in fractions of an ohm."),
    h3("The Beta equation"),
    p("R = R0 × exp(B × (1/T − 1/T0)), with T in kelvin. The " + ext("https://www.instrumentationblog.in/ntc-thermistor-beta-equation/", "NTC thermistor Beta equation guide") + " gives a 10 kΩ, B = 3950 K example: 5 kΩ means 41.46 °C."),
    p("B depends on the temperature pair it was measured between. Murata quotes B25/50, TDK mostly B25/100 and Vishay B25/85, so check the pair before you compare datasheets."),
    h3("A divider and ADC example"),
    p("The same guide puts the NTC under a 10 kΩ fixed resistor on 3.3 V into a 12 bit ADC. A reading of 1500 counts gives R = 10,000 × 1500 / (4095 − 1500) = 5780 Ω, or about 37.9 °C."),
    h3("Steinhart Hart"),
    p("1/T = A + B ln R + C (ln R)³, fitted at three temperatures. " + ext("https://en.wikipedia.org/wiki/Thermistor", "Wikipedia's thermistor article") + " puts its error generally below 0.02 °C over a 200 °C range."),
    h2("selfheat", "Self Heating and Response"),
    p("Measuring current heats the bead. Murata defines the dissipation constant as the power, in mW/°C, that raises the element 1 °C, and notes it changes with mounting. "
      "Wikipedia gives 1.5 mW/°C in still air and 6.0 mW/°C in stirred oil for a small glass bead."),
    p("In the divider above at 25 °C, 0.165 mA flows and the NTC dissipates 0.272 mW. With 1.5 mW/K that is about 0.18 K of error. "
      "Vishay's rule, quoted in the same guide, is to keep measuring power under 5% of the dissipation factor for less than 0.05 °C."),
    p("Response is quoted as the time constant, the time to reach 63.2% of a step change. The " + ext("https://zentacalculator.com/engineering/sensor-response-time/", "sensor response time calculator") + " shows how a probe lags a changing process, and our "
      + link("/temperature-sensor-response-time", "response time guide") + " covers what thermowells do to it."),
    h2("motor", "How a PTC Thermistor Protects a Motor"),
    p("Motor windings often carry PTC sensors wired to a monitoring relay. The EPCOS " + ext("https://mm.digikey.com/Volume0/opasdata/d220001/medias/docus/727/B59300M.pdf", "M1300 triple sensor datasheet") + " lists rated temperatures from 60 to 190 °C, with the 90 to 160 °C types conforming to DIN 44082."),
    table(["EPCOS limit (90 to 160 °C types)", "Value"],
          [["Rated resistance, VPTC ≤ 2.5 V", "≤ 300 Ω"],
           ["At rated temperature − 5 K", "≤ 1650 Ω"],
           ["At rated temperature + 5 K", "≥ 3990 Ω"],
           ["At rated temperature + 15 K", "≥ 12 kΩ"],
           ["Maximum measuring voltage", "7.5 V DC"]]),
    p("ABB's " + ext("https://library.e.abb.com/public/39409ccc1cfdb86985257099004b6345/CM-MSE.pdf", "CM MSE thermistor relay") + " trips at 2.7 to 3.7 kΩ and resets at 1.7 to 2.3 kΩ. The cold resistances of all sensors in series must total 1.5 kΩ or less. "
      "So with one hot sensor the relay trips between 5 K below and 5 K above the rated temperature, as the chart shows."),
    mistakes([
        ("Comparing B values from different pairs", "B25/50 and B25/100 for the same part are not equal."),
        ("Using the Beta equation far from its reference", "Fit Steinhart Hart across the range when you need better than the Beta fit."),
        ("Testing the sensor circuit at high voltage", "EPCOS limits the measuring voltage to 7.5 V DC, far below a winding insulation test voltage."),
        ("Putting too many PTC sensors in series", "Check the total cold resistance against the relay limit."),
    ]),
    h2("compare", "NTC vs PTC Thermistors Side by Side"),
    table(["", "NTC", "Switching PTC thermistor"],
          [["Slope", "Negative, about 2% to 6% per K (Wevolver)", "Small until the Curie point, then very steep"],
           ["Material", "Mn, Ni, Co oxide ceramic", "Doped barium titanate"],
           ["Main job", "Sensing, compensation, inrush limiting", "Overcurrent and overheat protection, inrush suppression, self regulating heaters"],
           ["Accuracy", "±0.1 °C or ±0.2 °C from 0 to 70 °C (Wikipedia)", "A trip point, not a reading"],
           ["Typical partner", "ADC or transmitter input", "Thermistor relay or " + link("/temperature-switches", "temperature switch") + " logic"]]),
    p("Murata also notes that NTCs often measure the terminal temperature for " + link("/thermocouple-cold-junction-compensation-explained", "thermocouple cold junction compensation") + ". "
      "The " + ext("https://www.wevolver.com/article/thermistor-how-it-works-types-equations-and-uses", "thermistor equations and uses overview") + " explains why NTC sensitivity is about ten times that of metals."),
    h2("faq", "Frequently Asked Questions"),
    faq([
        ("Can I replace a 10 kΩ NTC with any other 10 kΩ NTC?", "Only if the B value and its temperature pair also match. Resistance tolerance is set at 25 °C, and B tolerance widens the spread away from 25 °C."),
        ("Can a PTC thermistor measure temperature?", "Switching PTCs are built to change state near one temperature, not to read a range. Linear silicon PTCs exist for compensation duties."),
        ("Why do power supplies use NTCs at switch on?", "An NTC is cold at power up, so its high resistance limits inrush current. As it heats, its resistance falls and losses drop."),
    ]),
]
