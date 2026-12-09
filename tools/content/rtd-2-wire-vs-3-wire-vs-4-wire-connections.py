META = {
    "category": "temperature-measurement-guides",
    "title": "RTD 2 Wire vs 3 Wire vs 4 Wire Connections",
    "keyword": "3 wire RTD",
    "subtitle": "How lead resistance enters each RTD circuit, how much error it causes on a Pt100 and a Pt1000, the IEC 60751 lead colours and how to check the wiring with a multimeter",
    "meta_title": "RTD 2 Wire vs 3 Wire vs 4 Wire Connections",
    "meta_description": "RTD 2 wire vs 3 wire vs 4 wire: how lead resistance causes error, worked Pt100 and Pt1000 examples, lead colours and how to choose the right circuit.",
    "summary": "Why a 2 wire Pt100 can read degrees high, how a 3 wire RTD cancels its leads, when 4 wire is worth it and how to check the wiring.",
    "card_title": "RTD 2, 3 and 4 Wire",
    "author": "SWME Technical Staff",
    "published": "2026-12-09",
    "status": "published",
    "sort_order": 16,
    "thumbnail": "thumbnail.webp",
    "infographic": {
        "layout": "grid",
        "title": "Choosing an RTD Connection",
        "alt": "Infographic grid of four RTD connection choices: 2 wire Pt100, 3 wire, 4 wire and 2 wire Pt1000, with what each does with lead resistance",
        "steps": [
            ["2 wire Pt100", "Lead resistance adds straight to the reading. WIKA gives 0.42 °C per metre on 0.22 mm² copper."],
            ["3 wire", "Cancels the leads if they are equal. The most common choice in industry."],
            ["4 wire", "Removes the leads completely. The highest accuracy, the highest cable cost."],
            ["2 wire Pt1000", "Ten times less lead error than a Pt100. WIKA suggests it for short cables."],
        ],
    },
}

_C = "#d9480f"
_T = "#a33608"


def _t(x, y, s, size=12, w="600", fill="#343a40", anchor="middle"):
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{size}" font-weight="{w}" fill="{fill}">{s}</text>'


def _res(x, y, label, h=60):
    # vertical resistor (RTD element) as zigzag
    pts = [f"{x},{y}"]
    for k in range(1, 7):
        pts.append(f"{x + (9 if k % 2 else -9)},{y + 6 + (k - 1) * 8}")
    pts.append(f"{x},{y + h}")
    return (f'<polyline points="{" ".join(pts)}" fill="none" stroke="{_C}" stroke-width="2.5"/>'
            + _t(x + 16, y + h / 2 + 4, label, 11, "700", _T, "start"))


def _lead(x1, y, x2, color, label=None):
    o = f'<line x1="{x1}" y1="{y}" x2="{x2}" y2="{y}" stroke="{color}" stroke-width="3"/>'
    if label:
        o += _t((x1 + x2) / 2, y - 6, label, 10, "600", "#495057")
    return o


def _panel(x0, title, n):
    o = [f'<rect x="{x0}" y="20" width="245" height="300" rx="10" fill="#fff" stroke="#dee2e6" stroke-width="1.5"/>',
         _t(x0 + 122, 44, title, 14, "700", _T)]
    ex = x0 + 35       # element
    o.append(_res(ex, 115, "RTD", 60))
    o.append(f'<line x1="{ex}" y1="85" x2="{ex}" y2="115" stroke="{_C}" stroke-width="2.5"/>')
    o.append(f'<line x1="{ex}" y1="175" x2="{ex}" y2="205" stroke="{_C}" stroke-width="2.5"/>')
    ix = x0 + 170       # instrument box
    o.append(f'<rect x="{ix}" y="70" width="60" height="160" rx="6" fill="#fff1ea" stroke="{_C}" stroke-width="2"/>')
    red, white = "#e03131", "#adb5bd"
    if n == 2:
        o.append(_lead(ex, 85, ix, red, "Red"))
        o.append(_lead(ex, 205, ix, white, "White"))
        o.append(_t(ix + 30, 145, "Ω", 18, "700", _T))
        o.append(_t(x0 + 122, 262, "Reads RTD + both leads", 11, "600", "#c92a2a"))
        o.append(_t(x0 + 122, 280, "Lead error cannot be removed", 11, "500", "#495057"))
    elif n == 3:
        o.append(_lead(ex, 85, ix, red, "Red"))
        o.append(f'<line x1="{ex}" y1="85" x2="{ex}" y2="105" stroke="{red}" stroke-width="3"/>')
        o.append(f'<line x1="{ex}" y1="105" x2="{ix}" y2="105" stroke="{red}" stroke-width="3"/>')
        o.append(_t(ex + 60, 120, "Red", 10, "600", "#495057"))
        o.append(_lead(ex, 205, ix, white, "White"))
        o.append(_t(ix + 30, 140, "A minus", 10, "700", _T))
        o.append(_t(ix + 30, 155, "B", 10, "700", _T))
        o.append(_t(x0 + 122, 262, "Measures RTD + leads, then", 11, "600", "#2b8a3e"))
        o.append(_t(x0 + 122, 280, "the leads alone, and subtracts", 11, "500", "#495057"))
        o.append(_t(x0 + 122, 298, "Assumes equal leads", 11, "500", "#495057"))
    else:
        o.append(_lead(ex, 85, ix, red, "Red, I+"))
        o.append(f'<line x1="{ex}" y1="85" x2="{ex}" y2="105" stroke="{red}" stroke-width="3"/>')
        o.append(_lead(ex, 105, ix, red))
        o.append(_t(ex + 60, 120, "Red, V+", 10, "600", "#495057"))
        o.append(f'<line x1="{ex}" y1="205" x2="{ex}" y2="185" stroke="{white}" stroke-width="3"/>')
        o.append(_lead(ex, 185, ix, white))
        o.append(_t(ex + 60, 180, "White, V minus", 10, "600", "#495057"))
        o.append(_lead(ex, 205, ix, white))
        o.append(_t(ex + 60, 222, "White, I minus", 10, "600", "#495057"))
        o.append(_t(ix + 30, 125, "Current", 10, "700", _T))
        o.append(_t(ix + 30, 165, "Volts", 10, "700", _T))
        o.append(_t(x0 + 122, 262, "Current on two leads, voltage", 11, "600", "#2b8a3e"))
        o.append(_t(x0 + 122, 280, "on the other two", 11, "500", "#495057"))
        o.append(_t(x0 + 122, 298, "Leads drop out completely", 11, "500", "#495057"))
    return "".join(o)


def _circuits():
    return _panel(15, "2 wire", 2) + _panel(277, "3 wire", 3) + _panel(540, "4 wire", 4)


BODY = [
    takeaways([
        "A Pt100 changes by only about 0.385 Ω per °C, so a few ohms of cable look like several degrees of temperature.",
        "In a 2 wire circuit the lead resistance adds straight to the reading and cannot be compensated.",
        "A 3 wire RTD cancels the leads as long as they have the same resistance. It is the most common choice in industry.",
        "A 4 wire RTD carries current on two leads and measures voltage on the other two, so the leads drop out completely.",
    ]),
    p("An RTD is read as a resistance, and every metre of copper between the sensor and the instrument adds resistance of its own. How the leads are connected decides how much of that ends up in the temperature reading. Most process loops use a <strong>3 wire RTD</strong>; laboratories and long or demanding runs use 4 wire. SWME supplies " + link("/rtd-thermocouples", "RTD and thermocouple sensors") + " and " + link("/temperature-transmitters", "temperature transmitters") + " with 2, 3 and 4 wire inputs."),
    toc([("why", "Why lead resistance matters"), ("circuits", "How each circuit works"), ("error", "Worked lead error examples"),
         ("compare", "3 wire RTD vs 2 and 4 wire"), ("colours", "Lead colours and checks"), ("choose", "How to choose"),
         ("mistakes", "Common mistakes"), ("faq", "FAQ")]),
    h2("why", "Why Lead Resistance Matters"),
    p("TE Connectivity gives the DIN Pt100 a base resistance of 100 Ω at 0 °C and a temperature coefficient of 0.00385 Ω/Ω/°C, which works out to about 0.385 Ω for each degree near 0 °C. Its table shows 107.79 Ω at 20 °C and 138.50 Ω at 100 °C. A Pt1000 has ten times the base resistance, so the same lead resistance causes a tenth of the error. The background is in our guide on " + link("/how-an-rtd-works", "how an RTD works") + ", and the " + ext("https://zentacalculator.com/engineering/pt100-resistance/", "Pt100 resistance calculator") + " gives the resistance at any temperature, which you need when you check a sensor with a meter."),
    p("TE recommends a measuring current of 1 mA or less, with 5 mA as the maximum before self heating becomes a risk."),
    h2("circuits", "How Each Circuit Works"),
    svg(_circuits(), "2, 3 and 4 wire RTD circuits with IEC 60751 lead colours: how each one treats the resistance of the leads", 335),
    h3("2 wire"),
    p("One lead goes to each end of the element. The instrument sees the RTD plus both leads, and TE says there is no way to compensate directly for the lead resistance. TI calls 2 wire the least accurate and least expensive configuration, used when accuracy is not critical or the leads are short."),
    h3("3 wire"),
    p("Two leads go to one end of the element and one lead to the other. TE describes taking two measurements, the total resistance and then the resistance of the compensating loop, and subtracting one from the other. In a bridge, the leads sit in opposite arms and cancel. TI and WIKA both say this only works if the lead resistances match. Tempsens says the arrangement allows up to 600 m of cable."),
    h3("4 wire"),
    p("Two leads go to each end. TI explains that the excitation current is driven through one lead at each end while the resistance is measured with the other two. Almost no current flows in the voltage leads, so WIKA says the 4 wire connection completely eliminates the influence of the leads, including any difference between them."),
    INFOGRAPHIC,
    h2("error", "Worked Lead Error Examples"),
    p("The " + ext("https://blog.wika.com/knowhow/pt100-in-2-3-or-4-wire-connection/", "WIKA article on Pt100 in 2, 3 or 4 wire connection") + " gives the error per metre of copper cable for a 2 wire connection. Multiplying by cable length shows how fast it grows:"),
    table(["2 wire connection", "Error per metre (WIKA)", "10 m of cable", "25 m of cable"], [
        ["Pt100, 0.22 mm² copper", "0.42 °C", "4.2 °C", "10.5 °C"],
        ["Pt100, 0.5 mm² copper", "0.1 °C", "1 °C", "2.5 °C"],
        ["Pt1000, 0.22 mm² copper", "0.04 °C", "0.4 °C", "1 °C"],
    ]),
    p("For comparison, TE gives the class B tolerance as ±(0.3 + 0.005 |T|) °C, which is ±0.8 °C at 100 °C. With 25 m of thin cable, a 2 wire Pt100 can carry an error many times larger than the sensor tolerance. The " + ext("https://zentacalculator.com/engineering/rtd-lead-wire-error/", "RTD lead wire error calculator") + " works out the error for your own cable length, conductor size and connection."),
    p("A 3 wire RTD removes most of this, but not a difference between leads. For example, if the leads differ by 0.1 Ω, the uncompensated part reads as about 0.1 ÷ 0.385 = 0.26 °C on a Pt100. Control.com notes that a shorter wire has lower resistance and leads to error, so keep all three leads the same length, gauge and material."),
    dyk("WIKA points out that a class A Pt1000 in 2 wire connection can be an economical alternative to 3 or 4 wire connection in machine building, where cables are short."),
    h2("compare", "3 Wire RTD vs 2 Wire and 4 Wire"),
    twocol([
        ("2 wire and 3 wire", "bi-diagram-2", [
            "2 wire: cheapest, and Control.com says it is generally not used in industry.",
            "Control.com adds that a 2 wire sensor must be recalibrated after any change to the system.",
            "3 wire: the most common industrial configuration, accurate and robust.",
            "3 wire is the standard connection for head mounted transmitters (TC Direct).",
        ]),
        ("4 wire", "bi-diagram-3", [
            "WIKA: the highest accuracy is only achievable with a Pt100 in 4 wire.",
            "Control.com suggests it for exceptionally long wires or a temperature gradient along the cable.",
            "TE notes that many industrial controllers cannot make a true 4 wire measurement.",
            "Tempsens says it is mostly used in precision laboratories.",
        ]),
    ]),
    h2("colours", "Lead Colours and Checks"),
    table(["Connection", "IEC 60751 lead colours"], [
        ["2 wire", "One red, one white"],
        ["3 wire", "Two red, one white"],
        ["4 wire", "Two red, two white"],
    ]),
    p("The colours above are as listed by Electricalvolt for IEC 60751. They give a quick check with a multimeter. Between two leads of the same colour you only measure the cable, because both are joined to the same end of the element. Between red and white you measure the element plus the leads, which should be close to the table value for the present temperature, for example about 107.79 Ω at 20 °C on a Pt100. For transmitter terminal layouts, see " + ext("https://www.instrumentationblog.in/temperature-transmitter-wiring/", "temperature transmitter wiring diagrams") + "."),
    h2("choose", "How to Choose"),
    checklist([
        ("Start from the accuracy you need", "Compare the lead error with the sensor class tolerance before you pick 2 wire."),
        ("Check the cable length", "Use the table above: the 2 wire error grows with every metre, so long runs need 3 or 4 wire."),
        ("Check the input", "TE notes that many industrial controllers cannot make a true 4 wire measurement."),
        ("Match the leads", "For 3 wire, use the same conductor size and length for all three leads."),
        ("Consider a Pt1000", "On short cables, a 2 wire Pt1000 may be enough."),
    ]),
    p("Our guide to " + link("/temperature-transmitter-basics", "temperature transmitter basics") + " covers mounting a transmitter in the head, and our blog compares " + link("/blog/rtd-vs-thermocouple-high-temperature-guide", "RTD vs thermocouple at high temperature") + "."),
    h2("mistakes", "Common Mistakes"),
    mistakes([
        ("Jumpering terminals on a 3 wire input.", "Control.com warns not to run jumper terminals together when the process calls for a 3 wire RTD."),
        ("Mixed conductor sizes in a 3 wire run.", "Unequal leads leave an error the circuit cannot cancel."),
        ("A 3 wire sensor configured as 2 wire.", "The transmitter adds the lead resistance and reads high."),
        ("Too much measuring current.", "TE keeps it at 1 mA or less to avoid self heating."),
    ]),
    p("More on sensors and wiring is in these " + ext("https://www.instrumentationblog.in/category/process-instrumentation/temperature-measurements/", "temperature measurement articles") + "."),
    h2("faq", "Frequently Asked Questions"),
    faq([
        ("Why is a 3 wire RTD the most common?", "Control.com puts it down to accuracy and robustness, and TE says it gives a good combination of accuracy and convenience."),
        ("Does a Pt1000 need 3 or 4 wire?", "Not always. WIKA says a class A Pt1000 in 2 wire connection may suit shorter cable lengths."),
        ("How much error does 2 wire cause?", "WIKA gives 0.42 °C per metre for a Pt100 on 0.22 mm² copper cable, so 10 m adds about 4.2 °C."),
    ]),
]
