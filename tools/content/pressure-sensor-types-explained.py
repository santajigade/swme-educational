META = {
    "category": "pressure-measurement-guides",
    "title": "Pressure Sensor Types Explained: Strain Gauge, Piezoresistive, Capacitive and Resonant",
    "keyword": "pressure sensor types",
    "subtitle": "How bonded foil, thin film, piezoresistive silicon, capacitive, resonant and piezoelectric sensing elements work, the ranges and limits their makers quote, and which one suits which duty",
    "meta_title": "Pressure Sensor Types Explained",
    "meta_description": "Pressure sensor types compared: strain gauge, piezoresistive silicon, capacitive, resonant and piezoelectric elements, with ranges, limits and selection table.",
    "summary": "How each sensing element turns diaphragm movement into a signal, the pressure ranges and limits quoted for each, and which type to ask for on a given duty.",
    "card_title": "Pressure Sensor Types",
    "author": "SWME Technical Staff",
    "published": "2026-12-11",
    "status": "published",
    "sort_order": 17,
    "thumbnail": "thumbnail.webp",
}

_C = "#5f3dc4"
_T = "#3b2a8c"
_BG = "#f3f0ff"


def _panel(x, y, title):
    return (f'<rect x="{x}" y="{y}" width="380" height="200" rx="12" fill="{_BG}" stroke="{_C}" stroke-width="1.5"/>'
            f'<text x="{x + 190}" y="{y + 24}" text-anchor="middle" font-size="15" font-weight="700" fill="{_T}">{title}</text>')


def _diagram():
    o = []
    # Panel 1: piezoresistive bridge on diaphragm
    x, y = 10, 10
    o.append(_panel(x, y, "Piezoresistive or strain gauge"))
    o.append(f'<rect x="{x + 30}" y="{y + 120}" width="150" height="10" fill="#adb5bd"/>')
    o.append(f'<path d="M{x + 30},{y + 120} Q{x + 105},{y + 100} {x + 180},{y + 120}" fill="none" stroke="{_C}" stroke-width="3"/>')
    for k in range(3):
        o.append(f'<rect x="{x + 62 + k * 30}" y="{y + 104 + (6 if k != 1 else 0)}" width="18" height="6" fill="#e67700"/>')
    o.append(f'<text x="{x + 105}" y="{y + 172}" text-anchor="middle" font-size="12" fill="#495057">Pressure bends the diaphragm</text>')
    o.append(f'<text x="{x + 105}" y="{y + 189}" text-anchor="middle" font-size="12" fill="#495057">and strains the resistors</text>')
    o.append(f'<line x1="{x + 105}" y1="{y + 156}" x2="{x + 105}" y2="{y + 134}" stroke="#495057" stroke-width="2" marker-end="url(#ah)"/>')
    o.append(f'<text x="{x + 115}" y="{y + 152}" font-size="12" fill="#495057">P</text>')
    # bridge diamond
    cx, cy = x + 290, y + 110
    pts = [(cx, cy - 50), (cx + 50, cy), (cx, cy + 50), (cx - 50, cy)]
    for i in range(4):
        a, b = pts[i], pts[(i + 1) % 4]
        mx, my = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2
        o.append(f'<line x1="{a[0]}" y1="{a[1]}" x2="{b[0]}" y2="{b[1]}" stroke="#343a40" stroke-width="2"/>')
        o.append(f'<rect x="{mx - 9}" y="{my - 5}" width="18" height="10" fill="#e67700" transform="rotate({45 if i % 2 == 0 else -45} {mx} {my})"/>')
    o.append(f'<text x="{cx}" y="{cy - 58}" text-anchor="middle" font-size="12" fill="#343a40">Excitation</text>')
    o.append(f'<text x="{cx}" y="{cy + 5}" text-anchor="middle" font-size="12" font-weight="700" fill="{_T}">Vout</text>')
    o.append(f'<text x="{cx}" y="{cy + 68}" text-anchor="middle" font-size="12" fill="#343a40">Wheatstone bridge</text>')
    # Panel 2: capacitive
    x, y = 410, 10
    o.append(_panel(x, y, "Capacitive"))
    o.append(f'<rect x="{x + 40}" y="{y + 60}" width="140" height="10" fill="#495057"/>')
    o.append(f'<rect x="{x + 40}" y="{y + 150}" width="140" height="10" fill="#495057"/>')
    o.append(f'<path d="M{x + 40},{y + 110} Q{x + 110},{y + 84} {x + 180},{y + 110}" fill="none" stroke="{_C}" stroke-width="3"/>')
    o.append(f'<text x="{x + 110}" y="{y + 52}" text-anchor="middle" font-size="12" fill="#495057">Fixed plate</text>')
    o.append(f'<text x="{x + 110}" y="{y + 180}" text-anchor="middle" font-size="12" fill="#495057">Fixed plate</text>')
    o.append(f'<text x="{x + 192}" y="{y + 108}" font-size="12" fill="{_T}" font-weight="700">Sensing diaphragm</text>')
    o.append(f'<text x="{x + 192}" y="{y + 132}" font-size="12" fill="#495057">Gap changes, so</text>')
    o.append(f'<text x="{x + 192}" y="{y + 150}" font-size="12" fill="#495057">capacitance changes</text>')
    o.append(f'<line x1="{x + 20}" y1="{y + 130}" x2="{x + 60}" y2="{y + 108}" stroke="#495057" stroke-width="2" marker-end="url(#ah)"/>')
    o.append(f'<text x="{x + 18}" y="{y + 146}" font-size="12" fill="#495057">P</text>')
    # Panel 3: resonant
    x, y = 10, 220
    o.append(_panel(x, y, "Resonant silicon"))
    o.append(f'<path d="M{x + 40},{y + 140} Q{x + 190},{y + 100} {x + 340},{y + 140}" fill="none" stroke="{_C}" stroke-width="3"/>')
    o.append(f'<rect x="{x + 85}" y="{y + 118}" width="40" height="8" fill="#e67700"/>')
    o.append(f'<rect x="{x + 170}" y="{y + 112}" width="40" height="8" fill="#e67700"/>')
    o.append(f'<text x="{x + 105}" y="{y + 70}" text-anchor="middle" font-size="12" fill="#343a40">Resonator 1</text>')
    o.append(f'<text x="{x + 105}" y="{y + 86}" text-anchor="middle" font-size="12" fill="#495057">compression, f falls</text>')
    o.append(f'<text x="{x + 255}" y="{y + 70}" text-anchor="middle" font-size="12" fill="#343a40">Resonator 2</text>')
    o.append(f'<text x="{x + 255}" y="{y + 86}" text-anchor="middle" font-size="12" fill="#495057">tension, f rises</text>')
    o.append(f'<text x="{x + 190}" y="{y + 172}" text-anchor="middle" font-size="12" fill="#495057">The difference of the two frequencies gives DP;</text>')
    o.append(f'<text x="{x + 190}" y="{y + 189}" text-anchor="middle" font-size="12" fill="#495057">their sum gives static pressure</text>')
    # Panel 4: piezoelectric
    x, y = 410, 220
    o.append(_panel(x, y, "Piezoelectric"))
    o.append(f'<rect x="{x + 50}" y="{y + 80}" width="90" height="60" rx="4" fill="#d0bfff" stroke="{_C}" stroke-width="2"/>')
    o.append(f'<text x="{x + 95}" y="{y + 115}" text-anchor="middle" font-size="12" font-weight="700" fill="{_T}">Quartz</text>')
    o.append(f'<line x1="{x + 95}" y1="{y + 44}" x2="{x + 95}" y2="{y + 76}" stroke="#495057" stroke-width="2" marker-end="url(#ah)"/>')
    o.append(f'<text x="{x + 110}" y="{y + 56}" font-size="12" fill="#495057">Force</text>')
    o.append(f'<line x1="{x + 140}" y1="{y + 110}" x2="{x + 200}" y2="{y + 110}" stroke="#343a40" stroke-width="2"/>')
    o.append(f'<path d="M{x + 200},{y + 85} L{x + 250},{y + 110} L{x + 200},{y + 135} Z" fill="#fff" stroke="#343a40" stroke-width="2"/>')
    o.append(f'<text x="{x + 300}" y="{y + 100}" text-anchor="middle" font-size="12" fill="#343a40">Charge</text>')
    o.append(f'<text x="{x + 300}" y="{y + 116}" text-anchor="middle" font-size="12" fill="#343a40">amplifier</text>')
    o.append(f'<text x="{x + 190}" y="{y + 172}" text-anchor="middle" font-size="12" fill="#495057">Charge appears only when the load changes,</text>')
    o.append(f'<text x="{x + 190}" y="{y + 189}" text-anchor="middle" font-size="12" fill="#495057">then leaks away: dynamic pressure only</text>')
    return arrow_defs("#495057") + "".join(o)


BODY = [
    p("Most electronic <strong>pressure sensor types</strong> start the same way: process pressure moves a diaphragm. What differs is how that movement becomes an electrical signal, and that choice decides the range, the stability and the duty the sensor is good for. "
      "The sensor sits inside every one of our " + link("/pressure-transmitters", "pressure transmitters") + ", " + link("/pressure-switches", "electronic pressure switches") + " and "
      + link("/digital-pressure-gauges", "digital pressure gauges") + ". For how the sensor fits into a complete transmitter with its electronics and output, start with "
      + link("/what-is-a-pressure-transmitter", "what a pressure transmitter is") + "."),
    svg(_diagram(), "Four sensing principles. Resistive elements on a diaphragm form a Wheatstone bridge; a capacitive cell measures the gap between a diaphragm and fixed plates; a resonant sensor reads the frequency of two silicon resonators; a piezoelectric crystal produces charge when the load changes.", 430,
        "Diagram of four pressure sensing principles: strain gauge resistors on a bent diaphragm wired as a Wheatstone bridge, a capacitive diaphragm between two fixed plates, two silicon resonators on a diaphragm one in tension and one in compression, and a quartz crystal feeding a charge amplifier"),
    h2("strain", "Bonded Foil, Thin Film and Piezoresistive Silicon"),
    p("Strain gauge sensors are resistors bonded to, deposited on or diffused into the diaphragm. As the diaphragm bends, their resistance changes, and they are wired as a Wheatstone bridge, which Avnet's "
      + ext("https://my.avnet.com/abacus/solutions/technologies/sensors/pressure-sensors/core-technologies/capacitive-vs-piezoresistive-vs-piezoelectric/", "comparison of capacitive, piezoresistive and piezoelectric sensors")
      + " calls a very sensitive way of turning small resistance changes into a voltage. Avnet gives this family a range from 3 psi to about 20,000 psi (21 kPa to 150 MPa) and a response time typically below one millisecond, and says the output is linear, stable over time and tolerant of shock and vibration. The drawbacks are that the bridge must be powered and its output depends on temperature."),
    p("Among the strain based pressure sensor types, the element material sets the limits. NI's guide to "
      + ext("https://www.ni.com/en/shop/data-acquisition/sensor-fundamentals/measuring-pressure-with-bridge-based-and-other-pressure-sensors.html", "bridge based pressure sensors")
      + " puts bonded foil at high pressures up to 700 MPa and operating temperatures to 200 °C, against about 100 °C for silicon. Silicon is preferred for low pressures, down to about 2 kPa, and has the larger overload capability. "
      "The silicon chip is etched with resistors and sits behind a fill fluid that carries the pressure to it. Avnet adds that the adhesive in bonded gauges can give trouble at high temperature and overpressure, which is why thin film resistors deposited straight onto the membrane are used where it runs hotter."),
    p("DwyerOmega's overview of " + ext("https://www.dwyeromega.com/en-us/resources/pressure-transducers-types", "pressure transducer types")
      + " quotes strain gauge transducers from 3 inches of water up to 200,000 psig, with inaccuracy of 0.1% to 0.25% of full scale and drift of about 0.25% of full scale over six months. Our post on "
      + link("/blog/3100-vs-3200-pressure-sensors", "3100 vs 3200 series pressure sensors") + " shows how one maker packages thin film elements for industrial and OEM use."),
    h2("capacitive", "Capacitive Cells"),
    p("A capacitive sensor reads the change in capacitance as the diaphragm moves relative to a fixed plate. Avnet quotes a range from vacuum at 2.5 mbar (250 Pa) up to about 10,000 psi (70 MPa), and lists low power, low hysteresis, good repeatability and a high tolerance of short overpressure. "
      "Because capacitance is inversely proportional to the gap, the raw output is not linear and needs correction in the electronics, which also have to sit close to the cell to keep stray capacitance down. Avnet also notes sensitivity to vibration."),
    p("Of the pressure sensor types here, this is the one to look at for low differential pressures. DwyerOmega mentions capacitance designs measuring differential pressure as low as 0.01 inches of water, and better designs reaching 0.1% of reading or 0.01% of full scale. "
      "The sources do not agree on temperature: Avnet credits capacitive cells with low temperature sensitivity, while Dewesoft's guide on "
      + ext("https://dewesoft.com/blog/how-to-measure-pressure", "how to measure pressure") + " lists temperature and electromagnetic interference as weaknesses. In practice, compare the temperature effect figure on the datasheets of the "
      + link("/differential-pressure-transmitters", "differential pressure transmitters") + " you are considering."),
    h2("resonant", "Resonant Silicon and Resonant Wire"),
    p("A resonant sensor measures a frequency instead of a resistance or a capacitance. In Yokogawa's "
      + ext("https://yokogawa.com/ca/library/resources/yokogawa-technical-reports/new-dpharp-ejx-series-pressure-and-differential-pressure-transmitters", "technical report on the DPharp EJX series")
      + ", two silicon resonators sit on one diaphragm, placed where one is stretched and the other compressed. Taking the difference of their frequency changes gives differential pressure and cancels static pressure; taking the sum gives static pressure. The report describes a frequency that a counter reads directly, ranges from 0.1 kPa to 14 MPa and a 15 year long term drift test."),
    p("The older resonant wire design changes the tension in a wire. DwyerOmega gives typical accuracy of 0.1% of calibrated span and six month drift of 0.1%, with gauge ranges up to 6,000 psig, and notes the output is inherently digital. Dewesoft lists high accuracy, stability and low hysteresis as the gains, and cost and complexity as the price."),
    h2("piezoelectric", "Piezoelectric Sensors"),
    p("Quartz or ceramic piezoelectric elements produce a charge when loaded, read through a charge amplifier. Avnet explains that the charge leaks away, so these sensors cannot measure static pressure; Dewesoft calls them ideal for dynamic, fast changing pressure. Avnet quotes rise times of about a millionth of a second, which is why they are used on explosions, and some materials usable up to 1,000 °C, for example in jet engines."),
    h2("compare", "Pressure Sensor Types Side by Side"),
    p("The table sets the pressure sensor types against the ranges and limits quoted by the sources above. Datasheet figures for a specific transmitter take priority."),
    table(["Element", "Quoted range", "Strengths", "Limits"],
          [["Bonded foil strain gauge", "Up to 700 MPa (NI)", "High pressure, about 200 °C", "Adhesive at high temperature and overpressure"],
           ["Thin film on the membrane", "Higher temperature than bonded (Avnet)", "Rugged, no adhesive", "Needs temperature compensation"],
           ["Piezoresistive silicon", "About 2 kPa upward (NI, Avnet)", "Sensitive, large overload capability", "About 100 °C, fill fluid, temperature dependent output"],
           ["Capacitive", "250 Pa to about 70 MPa (Avnet)", "Low DP, low power, low hysteresis", "Non linear raw output, vibration, stray capacitance"],
           ["Resonant silicon", "0.1 kPa to 14 MPa (Yokogawa EJX)", "Frequency output, DP and static from one chip", "Higher cost"],
           ["Piezoelectric", "0.7 kPa to 70 MPa (Avnet)", "Microsecond response, high temperature", "Cannot measure static pressure"]]),
    p("Whatever the element, the transmitter usually ends at a 4 to 20 mA signal. The "
      + ext("https://zentacalculator.com/engineering/4-20ma-scaling/", "4 to 20 mA scaling calculator") + " converts a loop current back to pressure when you check a new sensor against a gauge. "
      "Turndown and accuracy are a separate question from the element; our guide to "
      + link("/pressure-transmitter-turndown-and-accuracy-explained", "pressure transmitter turndown and accuracy") + " covers how a datasheet's figures change when you range down."),
    h2("choose", "Which Element for Which Duty"),
    table(["If the duty is", "Ask for", "Why"],
          [["Shock, vibration or fast pressure changes", "Thin film or piezoresistive", "Avnet: good shock and vibration resistance, response below 1 ms"],
           ["Very high pressure, above about 150 MPa", "Bonded foil", "NI quotes foil up to 700 MPa"],
           ["Low differential pressure for flow or filters", "Capacitive or resonant silicon", "Ranges down to 0.01 inH2O or 0.1 kPa"],
           ["Tight long term stability", "Resonant silicon", "Frequency output and long term drift data"],
           ["Fast dynamic events such as explosions", "Piezoelectric", "Microsecond rise time; no static reading"],
           ["Battery or low power instruments", "Capacitive", "No DC bridge current, per Avnet"]]),
    p("The articles on "
      + ext("https://www.instrumentationblog.in/category/process-instrumentation/pressure-measurement/", "pressure measurement principles")
      + " and " + ext("https://www.instrumentationblog.in/category/electronics/electronic-sensors/", "electronic sensors") + " go further into each element. "
      "When the sensor has to go into an OEM product rather than a field transmitter, our note on the "
      + link("/blog/gems-3510-series-pressure-transducer-uae", "Gems 3510 series pressure transducer") + " shows one such transducer."),
]
