META = {
    "category": "temperature-measurement-guides",
    "title": "Head Mount vs DIN Rail Temperature Transmitters",
    "keyword": "DIN rail temperature transmitter",
    "subtitle": "Where the electronics sit, what that does to sensor wiring and accuracy, the specifications of real head mount and rail mount units, two worked examples and a table to help you choose",
    "meta_title": "Head Mount vs DIN Rail Temperature Transmitters",
    "meta_description": "Head mount vs DIN rail temperature transmitter: wiring, lead resistance error, ambient limits, accuracy, loop load and a decision table.",
    "summary": "How a head mount transmitter in the sensor head compares with a DIN rail temperature transmitter in a cabinet: wiring, accuracy, environment, maintenance, worked examples and a decision table.",
    "card_title": "Head Mount vs DIN Rail Transmitters",
    "author": "SWME Technical Staff",
    "published": "2026-12-16",
    "status": "published",
    "sort_order": 21,
    "thumbnail": "thumbnail.webp",
}

_C = "#d9480f"
_TX = "#a33608"


def _box(x, y, w, h, t1, t2=None, fill="#fff1ea"):
    out = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="{fill}" stroke="{_C}" stroke-width="2"/>'
    if t2:
        out += (f'<text x="{x + w / 2:.0f}" y="{y + h / 2 - 3:.0f}" text-anchor="middle" font-size="13" font-weight="600" fill="{_TX}">{t1}</text>'
                f'<text x="{x + w / 2:.0f}" y="{y + h / 2 + 14:.0f}" text-anchor="middle" font-size="12" fill="#495057">{t2}</text>')
    else:
        out += f'<text x="{x + w / 2:.0f}" y="{y + h / 2 + 5:.0f}" text-anchor="middle" font-size="13" font-weight="600" fill="{_TX}">{t1}</text>'
    return out


def _wire(x1, x2, y, col, label, dash=False):
    d = ' stroke-dasharray="7 5"' if dash else ""
    return (f'<line x1="{x1}" y1="{y}" x2="{x2}" y2="{y}" stroke="{col}" stroke-width="3"{d}/>'
            f'<text x="{(x1 + x2) / 2:.0f}" y="{y - 10}" text-anchor="middle" font-size="12" fill="{col}">{label}</text>')


_SVG = (
    f'<text x="20" y="30" font-size="15" font-weight="700" fill="{_TX}">Head mount</text>'
    + _box(20, 50, 120, 60, "Pt100 or", "thermocouple")
    + _box(150, 50, 120, 60, "Transmitter", "in the sensor head", "#ffe3d5")
    + _wire(270, 640, 80, "#1971c2", "4 to 20 mA on ordinary copper pair, long run")
    + _box(640, 50, 140, 60, "DCS or PLC", "input card")
    + '<text x="20" y="135" font-size="12" fill="#495057">Sensor signal travels only a few centimetres before it is converted</text>'
    + f'<line x1="20" y1="160" x2="780" y2="160" stroke="#dee2e6"/>'
    + f'<text x="20" y="195" font-size="15" font-weight="700" fill="{_TX}">DIN rail</text>'
    + _box(20, 215, 120, 60, "Pt100 or", "thermocouple")
    + _wire(140, 470, 245, _C, "RTD leads or thermocouple extension cable, long run", True)
    + '<rect x="470" y="205" width="310" height="80" rx="8" fill="none" stroke="#868e96" stroke-width="1.5" stroke-dasharray="4 3"/>'
    + '<text x="625" y="300" text-anchor="middle" font-size="12" fill="#495057">Control room or marshalling cabinet</text>'
    + _box(480, 215, 130, 60, "Transmitter", "on 35 mm rail", "#ffe3d5")
    + _wire(610, 640, 245, "#1971c2", "")
    + _box(640, 215, 130, 60, "DCS or PLC", "input card")
    + '<text x="20" y="330" font-size="12" fill="#495057">Millivolt or ohm signal crosses the plant, so lead resistance and noise act on it the whole way</text>'
)

BODY = [
    takeaways([
        "A head mount transmitter sits in the sensor connection head and sends 4 to 20 mA from the point of measurement. A DIN rail temperature transmitter sits in a cabinet and receives the raw sensor signal over the field cable.",
        "Head mounting removes long RTD lead runs and thermocouple compensating cable, which is where much of the noise and error comes from.",
        "Rail mounting keeps the electronics indoors, easy to reach and densely packed, at the cost of the long sensor run.",
        "Both forms often share the same electronics: ABB's TTR200 is the rail version of its TTH200 head mount unit, with two status LEDs added.",
    ]),
    p("A temperature transmitter turns a Pt100 or thermocouple signal into a standard output. You can fit it in the sensor head out on the pipe or clip a <strong>DIN rail temperature transmitter</strong> into a cabinet. See our " + link("/temperature-transmitters", "temperature transmitters") + " for both forms, and our guide to " + link("/temperature-transmitter-basics", "temperature transmitter basics") + " for how the signal chain works."),
    h2("specs", "Two Families, Same Electronics"),
    p("ABB's " + ext("https://library.e.abb.com/public/c915be3d43154bab9b08fdfd44524d8a/DS_TTH200_EN_E.pdf", "TTH200 data sheet") + " and its " + ext("https://new.abb.com/products/measurement-products/temperature/rail-mount-temperature-transmitters/ttr200", "TTR200 rail mount page") + " show how close the two forms can be."),
    table(["Item", "TTH200 head mount", "TTR200 rail mount", "Rosemount 248"],
          [["Mounting", "DIN 43729 Form B head; 35 mm rail with latching base", "Compact 17.5 mm housing for cabinet racks", "248H head mount (optional rail clip); 248R for wall or DIN rail"],
           ["Ambient", "−40 to 85 °C (LCD: −20 to 70 °C)", "Not stated on the page", "−40 to 85 °C"],
           ["Pt100 accuracy", "±0.08 °C input, ±0.05% of span output", "0.1%", "±0.15 °C digital, ±0.10% of span D/A"],
           ["Stability", "±0.05 °C or 0.05% per year", "0.05% per year", "±0.1% of reading or 0.1 °C for 12 months"],
           ["Output", "4 to 20 mA, HART 5 or 7", "4 to 20 mA, HART", "4 to 20 mA, HART"],
           ["Isolation", "3.5 kV DC input to output", "Not stated", "500 Vac rms in the specs"],
           ["Status display", "Optional LCD", "Green power LED, red fault LED", "Not stated"]]),
    h2("wiring", "Where the Signal Is Converted"),
    svg(_SVG, "Head mount: the transmitter converts the sensor signal in the connection head and sends 4 to 20 mA to the control system. DIN rail: the raw sensor signal travels the whole distance to a transmitter in a cabinet.", 345),
    p("ABB puts the case for head mounting simply: the transmitter is built into the sensor's connection head and connected without compensating cable or extra housing, which significantly reduces wiring. Emerson says the same for its " + ext("https://d1-live.emerson.com/documents/automation/product-data-sheet-rosemount-248-temperature-transmitter-en-73336.pdf", "Rosemount 248") + ": lower installed cost than wiring the sensor directly, with less need for expensive extension wire and multiplexers."),
    p("With a rail unit the raw signal crosses the plant. One selection guide notes that a DIN rail transmitter is not as precise over lengthy wiring, and that head mounting is the best way to cut noise and cable length."),
    dyk("Not every maker uses one design for both forms. Yokogawa's YTA70P is a blade style rail unit, while its YTA70 head mount model needs a separate adapter kit to go on a DIN rail, according to its " + ext("https://yokogawa.com/us/library/resources/faqs/temperature-does-yokogawa-offer-a-din-rail-mount-temperature-transmitter", "DIN rail FAQ") + "."),
    h2("examples", "Worked Examples"),
    h3("Lead resistance on a long RTD run"),
    p("A Pt100 with α = 0.00385 changes by about 0.385 Ω per °C. Every ohm of uncompensated lead resistance therefore reads as roughly 2.6 °C. The " + ext("https://zentacalculator.com/engineering/rtd-lead-wire-error/", "RTD lead wire error calculator") + " works this out for your cable length and gauge."),
    p("The TTH200 can compensate a two wire connection for up to 100 Ω total lead resistance, with 50 Ω maximum per line, and a three wire connection needs equal line resistances. Head mounting shrinks the leads to a few centimetres, so the question mostly goes away; our guide to " + link("/rtd-2-wire-vs-3-wire-vs-4-wire-connections", "RTD 2, 3 and 4 wire connections") + " covers the rail case."),
    h3("Loop load at 24 V"),
    p("The Rosemount 248 needs 12.0 to 42.4 Vdc, and its maximum load is 40.8 × (supply − 12.0) ohms. At 24 V that gives 40.8 × 12 = 490 Ω for the barrier, cable and input card together."),
    p("A head mount unit puts that whole loop out in the field, so add the cable resistance; the " + ext("https://zentacalculator.com/engineering/loop-resistance/", "loop resistance calculator") + " totals it for you."),
    h3("What the error adds up to"),
    p("Emerson's own example for a 248 on a Pt100 with a 0 to 100 °C span gives a total worst case error of 0.35 °C and a total probable error of 0.19 °C. That is the transmitter alone, before any lead or cable effects."),
    h2("environment", "Environment, Access and Hazardous Areas"),
    rows([
        ("Field conditions", "The TTH200 is rated for vibration of 10 to 2000 Hz at 5 g. Its terminals are IP 00 on the measuring side, so the head or housing provides the protection; Rosemount connection heads are IP66/IP68."),
        ("Cabinet conditions", "A rail unit lives indoors. One guide calls DIN rail units easy to install, maintain and replace, but warns they may need an extra housing to keep dust and moisture out."),
        ("Hazardous areas", "The TTH200 is available as Ex ia for Zone 0 with Ui 30 V, Ii 130 mA and Pi 0.8 W; the TTR200 carries ATEX and IECEx approvals. Our guide to " + link("/hazardous-area-zones-and-gas-detector-selection", "hazardous area zones") + " explains the zone system."),
    ]),
    p("For thermocouples on a rail unit the run must be extension or compensating cable, never copper; see " + link("/thermocouple-extension-wire-vs-compensating-cable", "extension wire vs compensating cable") + ". More wiring diagrams are in this " + ext("https://www.instrumentationblog.in/temperature-transmitter-wiring/", "temperature transmitter wiring guide") + "."),
    h2("choose", "Choosing a Head Mount or DIN Rail Temperature Transmitter"),
    table(["Situation", "Better fit", "Why"],
          [["Long distance from sensor to control room", "Head mount", "Only 4 to 20 mA travels; no long RTD leads or compensating cable"],
           ["Many points close to one cabinet", "DIN rail", "Dense packing in one place, easy to reach and replace"],
           ["Sensor head too hot for electronics", "DIN rail, or a separate field housing", "Head units are rated to 85 °C ambient"],
           ["Pipelines, furnaces, reactors", "Head mount", "Conversion at the point of measurement"],
           ["Indoor panels, DCS and factory automation", "DIN rail", "Electronics stay in a clean, accessible cabinet"]]),
    p("Sensors for either layout are on our " + link("/rtd-thermocouples", "RTD and thermocouple assemblies") + " page."),
    h2("faq", "Frequently Asked Questions"),
    faq([
        ("Can a head mount transmitter go on a DIN rail?", "Often yes, with a clip or latching base. ABB offers a 35 mm rail latching base for the TTH200 and Emerson an optional rail clip for the 248H, while Yokogawa sells an adapter kit for its YTA70."),
        ("Do rail mount units need a separate power supply?", "Not when they are two wire units. The TTR200 is the rail version of the TTH200, which takes its power from the 4 to 20 mA loop at 11 to 42 V DC (11 to 30 V DC in Ex versions)."),
        ("Is a field mount housing the same as head mount?", "No. ABB describes field mount units as tube or wall mounted close to the sensor in their own housing, for example the 80 × 75 × 57 mm aluminium housing listed for the TTH200 at IP 65."),
    ]),
]
