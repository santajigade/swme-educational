META = {
    "category": "gas-detection-guides",
    "title": "Gas Detection Controllers and Control Panels",
    "keyword": "gas detection controller",
    "subtitle": "Analog and addressable inputs, wiring limits, alarm levels, fail safe relays, latching and reset, functional safety standards and what to put on the specification",
    "meta_title": "Gas Detection Controllers and Control Panels Guide",
    "meta_description": "How a gas detection controller works: 4 to 20 mA vs addressable Modbus inputs, wiring limits, alarm levels, fail safe relays, latching, SIL and EN 50402.",
    "summary": "What a gas detection controller does: analog and addressable inputs, wiring limits, alarm levels and zones, fail safe relays, latching and reset, SIL and specification points.",
    "card_title": "Gas Detection Controllers and Control Panels",
    "author": "SWME Technical Staff",
    "published": "2026-12-25",
    "status": "published",
    "sort_order": 24,
    "thumbnail": "thumbnail.webp",
}

_C = "#2b8a3e"
_BG = "#ecf8ee"
_TX = "#1f6a2f"


def _det(x, y, label="D"):
    return (f'<circle cx="{x}" cy="{y}" r="16" fill="#ffffff" stroke="{_C}" stroke-width="2"/>'
            f'<text x="{x}" y="{y + 5}" text-anchor="middle" font-size="12" font-weight="700" fill="{_TX}">{label}</text>')


_SVG = (
    # left: analog star wiring
    '<rect x="15" y="15" width="370" height="330" rx="12" fill="#f8f9fa" stroke="#dee2e6"/>'
    + f'<text x="200" y="42" text-anchor="middle" font-size="16" font-weight="700" fill="{_TX}">Analog inputs (star wiring)</text>'
    + f'<rect x="140" y="230" width="120" height="60" rx="8" fill="{_BG}" stroke="{_C}" stroke-width="2"/>'
    + f'<text x="200" y="256" text-anchor="middle" font-size="13" font-weight="700" fill="{_TX}">Controller</text>'
    + '<text x="200" y="274" text-anchor="middle" font-size="11" fill="#212529">one channel each</text>'
    + "".join(f'<line x1="{x}" y1="106" x2="{150 + i*33}" y2="230" stroke="#495057" stroke-width="2"/>' for i, x in enumerate((60, 150, 250, 340)))
    + _det(60, 90, "1") + _det(150, 90, "2") + _det(250, 90, "3") + _det(340, 90, "4")
    + '<text x="200" y="62" text-anchor="middle" font-size="12" fill="#212529">4 to 20 mA, one cable per detector</text>'
    + '<text x="200" y="318" text-anchor="middle" font-size="12" fill="#495057">Example: 4 channels, HART input module</text>'
    # right: addressable daisy chain
    + '<rect x="415" y="15" width="370" height="330" rx="12" fill="#f8f9fa" stroke="#dee2e6"/>'
    + f'<text x="600" y="42" text-anchor="middle" font-size="16" font-weight="700" fill="{_TX}">Addressable bus (daisy chain)</text>'
    + f'<rect x="440" y="230" width="120" height="60" rx="8" fill="{_BG}" stroke="{_C}" stroke-width="2"/>'
    + f'<text x="500" y="256" text-anchor="middle" font-size="13" font-weight="700" fill="{_TX}">Controller</text>'
    + '<text x="500" y="274" text-anchor="middle" font-size="11" fill="#212529">RS 485 Modbus</text>'
    + '<polyline points="500,230 500,170 760,170" fill="none" stroke="#495057" stroke-width="3"/>'
    + '<line x1="560" y1="170" x2="560" y2="106" stroke="#495057" stroke-width="2"/>'
    + '<line x1="640" y1="170" x2="640" y2="106" stroke="#495057" stroke-width="2"/>'
    + '<line x1="720" y1="170" x2="720" y2="106" stroke="#495057" stroke-width="2"/>'
    + _det(560, 90, "A1") + _det(640, 90, "A2") + _det(720, 90, "A3")
    + '<text x="680" y="196" text-anchor="middle" font-size="12" fill="#212529">one 2 pair cable per channel</text>'
    + '<text x="680" y="214" text-anchor="middle" font-size="12" fill="#212529">up to 609 m per channel</text>'
    + f'<text x="680" y="232" text-anchor="middle" font-size="12" fill="{_TX}">T taps: 20 m each, 40 m in total</text>'
    + '<text x="600" y="318" text-anchor="middle" font-size="12" fill="#495057">Example: 3 channels, up to 96 transmitters</text>'
)

BODY = [
    takeaways([
        "A gas detection controller reads the detectors, compares readings with alarm levels and drives relays, horns and building or plant systems.",
        "Inputs are either 4 to 20 mA analog loops, one cable each, or an addressable RS 485 Modbus bus that carries many detectors on one cable.",
        "In a normally energised (fail safe) relay, an alarm, a cable break or a power failure all make the relay drop out.",
        "Acknowledge, mute and reset are three separate functions, and reset should only work once the gas reading is back in range.",
    ]),
    p("Detectors measure gas. The <strong>gas detection controller</strong> decides what happens next: which fan starts, which beacon flashes and which valve closes. This guide covers the controllers and panels that sit behind the " + link("/gas-detectors", "gas detectors") + " we supply."),

    h2("inputs", "Analog or Addressable Inputs"),
    svg(_SVG, "Analog star wiring with one 4 to 20 mA cable per detector compared with an addressable RS 485 Modbus bus where detectors join one cable through short T taps.", 360),
    h3("Analog channels"),
    p("Dräger's " + ext("https://www.draeger.com/en-us_us/Products/REGARD-3000", "REGARD 3000") + " is an example of the analog approach: 4 channels through a 4 to 20 mA HART input module, up to 8 relays, and an optional Modbus gateway. Each detector has its own cable back to the panel."),
    h3("Addressable bus"),
    p("Honeywell's " + ext("https://automation.honeywell.com/gb/en/products/gas-and-flame-detection/fixed-gas-and-flame-detection/fixed-gas-controllers/301c-controller", "301C controller") + " is an addressable gas detection controller using RS 485 Modbus with daisy chain wiring. Two pairs of wires connect up to 96 transmitters on its 3 input channels."),
    p("The bus has wiring limits: up to 609 m per channel, at most 20 m on any one T tap and 40 m for all T taps combined. Wireless transmitters, up to 50, can be added. A " + ext("https://zentacalculator.com/engineering/4-20ma-scaling/", "4 to 20 mA scaling calculator") + " converts loop current to gas reading when you commission an analog channel."),

    h2("alarms", "Alarm Levels, Zones and Delays"),
    rows([
        ("Alarm levels", "The 301C has three alarm levels (A, B and C) plus a fault, all fully programmable. The 301EM 20 refrigerant controller also has three alarm levels."),
        ("Zones", "Up to 126 programmable zones on the 301C. A zone can average and compare several sensor readings, and one transmitter can sit in any number of zones."),
        ("Delays", "Time delays of 1 to 99 minutes before and after an alarm."),
    ]),
    p("Set thresholds for your site rather than copying them from an example. Our guide to " + link("/gas-detector-alarm-setpoints-explained", "gas detector alarm setpoints") + " explains the usual starting points for toxic and flammable gases."),

    h2("relays", "Fail Safe Relays, Latching and Reset"),
    table(["Event", "De energised relay", "Normally energised relay"], [
        ["Gas alarm", "Relay energises", "Relay drops out"],
        ["Power failure", "Relay cannot energise", "Relay drops out and can start a safe state"],
    ]),
    p("The table follows an " + ext("https://www.ics-schneider.de/gaswarnanlage-mit-fail-safe-relais-ruhestrom-selbsthaltung-und-quittierung-richtig-programmieren/?lang=en", "article on fail safe gas warning relays") + ". With the normally energised principle a cable break also makes the relay drop out. The article warns that NC and NO describe the coil at rest, not the normal running state of the system."),
    h3("Latching"),
    p("A main alarm is often latching, while a pre alarm that only starts early ventilation may reset itself. Latching must sit in the protective relay itself, not only in a downstream display."),
    h3("Acknowledge, mute, reset"),
    p("Mute silences the horn while the beacon and relay stay active. Acknowledging must not clear the hazard, and reset is allowed only when gas is back in range and no fault is active. Restarting shut down equipment needs a separate, controlled step."),

    h2("compare", "Three Controllers on One Table"),
    table(["", "Honeywell 301C", "Dräger REGARD 3000", "Honeywell 301EM 20"], [
        ["Inputs", "3 RS 485 Modbus channels, up to 96 transmitters", "4 analog channels, 4 to 20 mA HART", "Up to 20 refrigerant sensors on RS 485 Modbus"],
        ["Outputs", "DPDT relays, 5 A at 30 V DC or 250 V AC; optional BACnet/IP", "Up to 8 relays; Modbus gateway", "4 relays; three 24 V DC alarm outputs; four 4 to 20 mA outputs"],
        ["Power", "17 to 27 V AC or 24 to 38 V DC", "115 to 230 V AC", "22 to 27 V AC or 29 to 38 V DC"],
        ["Housing", "NEMA 4X", "IP65", "Not stated"],
        ["Safety and codes", "UL and CSA 61010", "SIL 2 capable to IEC 61508; ATEX", "ASHRAE 15 and B52"],
    ]),
    p("Data as listed on each maker's product page; compare any gas detection controller you shortlist on the same rows. The REGARD 3000 can also work as a satellite to a larger REGARD 7000, and the 301C can store configuration, readings and events on an optional 2 GB SD card."),

    h2("safety", "Functional Safety for the Gas Detection Controller"),
    p("EN 50402 set functional safety requirements for fixed gas detection systems, covering sampling, sensor, signal transmission, the control unit and its outputs. Where only SIL 1 or lower is required, EN 50271 may be applied instead, according to the " + ext("https://knowledge.bsigroup.com/products/electrical-apparatus-for-the-detection-and-measurement-of-combustible-or-toxic-gases-or-vapours-or-of-oxygen-requirements-on-the-functional-safety-of-fixed-gas-detection-systems", "BSI listing for EN 50402") + ", which has since been withdrawn."),
    p("The standard does not say which SIL an application needs; the user sets it. A standard PLC and a single relay contact do not automatically meet a SIL or Performance Level. Our " + link("/sil-rated-fixed-gas-detection-systems-explained", "SIL rated gas detection guide") + " and the " + ext("https://zentacalculator.com/engineering/pfd-avg/", "PFDavg calculator") + " help with the numbers."),

    h2("faq", "Frequently Asked Questions"),
    faq([
        ("Can I test the controller without gas?", "A loop calibrator can simulate the 4 to 20 mA input to test alarm thresholds and relay logic, but the detector itself still needs test gas. See " + link("/bump-test-vs-calibration-gas-detectors", "bump test vs calibration") + "."),
        ("Can I use a PLC instead of a dedicated gas detection controller?", "You can, but a standard PLC does not automatically meet a SIL. This " + ext("https://zentaengineering.com/automation-robotics/plc-hardware-selection/", "PLC hardware selection") + " guide covers the hardware side."),
        ("What should a fault signal cover?", "A defective sensor, cable break, implausible value, internal fault or lost communication. Give it its own relay, separate from the gas alarms, and place detectors with our " + link("/gas-detector-placement-guide", "placement guide") + "."),
    ]),
]
