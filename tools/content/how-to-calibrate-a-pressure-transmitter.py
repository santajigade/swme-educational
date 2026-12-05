META = {
    "category": "pressure-measurement-guides",
    "title": "How to Calibrate a Pressure Transmitter: Equipment, Test Points and Trims",
    "keyword": "pressure transmitter calibration",
    "subtitle": "The reference you need, isolating through a manifold, a five point up and down test, zero, sensor and output trims, a worked error calculation and how often to calibrate",
    "meta_title": "How to Calibrate a Pressure Transmitter",
    "meta_description": "Pressure transmitter calibration step by step: reference accuracy, manifold isolation, five point test, zero, sensor and 4 to 20 mA trims, intervals.",
    "summary": "A practical procedure for pressure transmitter calibration: equipment, manifold isolation, as found and as left tests, trims, a worked example and intervals.",
    "card_title": "How to Calibrate a Pressure Transmitter",
    "author": "SWME Technical Staff",
    "published": "2026-12-05",
    "status": "published",
    "sort_order": 13,
    "thumbnail": "thumbnail.webp",
    "infographic": {
        "layout": "levels",
        "title": "How Often to Calibrate (ISA guidance)",
        "alt": "Infographic ranking pressure transmitter calibration intervals from ISA: indoor direct mounted every 4 to 6 years, outdoor every 1 to 4 years, remote seal or pressure swings halve the interval",
        "top_label": "Longer",
        "bottom_label": "Shorter",
        "levels": [
            ["Indoors, stable process", "Direct mounted transmitter: every 4 to 6 years.", 0.85],
            ["Outdoors", "Direct mounted transmitter: every 1 to 4 years.", 0.5],
            ["Remote seal or pressure swings", "Halve the interval, for example 4 to 6 years becomes 2 to 3 years.", 0.15],
        ],
    },
}

_C = "#5f3dc4"
_T = "#3b2a8c"


def _t(x, y, s, size=13, w="700", fill=_T, anchor="start"):
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{size}" font-weight="{w}" fill="{fill}">{s}</text>'


def _box(x, y, w, h, fill="#f3f0ff", stroke=_C):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="{fill}" stroke="{stroke}" stroke-width="2.5"/>'


_W = "#343a40"  # loop wire colour
_P = "#1971c2"  # pressure line colour

_diag = (
    # pressure side
    _box(20, 40, 150, 70, "#e7f5ff", _P)
    + _t(95, 70, "Hand pump or", 13, "700", "#14508a", "middle")
    + _t(95, 90, "deadweight tester", 13, "700", "#14508a", "middle")
    + f'<line x1="170" y1="75" x2="330" y2="75" stroke="{_P}" stroke-width="5"/>'
    + f'<line x1="250" y1="75" x2="250" y2="130" stroke="{_P}" stroke-width="5"/>'
    + f'<circle cx="250" cy="165" r="34" fill="#fff" stroke="{_P}" stroke-width="3"/>'
    + f'<line x1="250" y1="165" x2="268" y2="146" stroke="{_P}" stroke-width="3"/>'
    + _t(250, 222, "Reference standard", 12, "700", "#14508a", "middle")
    + _t(250, 238, "(3 to 4 times better)", 11, "400", "#555", "middle")
    + _t(250, 62, "Test pressure", 12, "600", "#14508a", "middle")
    # transmitter
    + _box(330, 40, 150, 120)
    + _t(405, 85, "Pressure", 14, "700", _T, "middle")
    + _t(405, 105, "transmitter", 14, "700", _T, "middle")
    + _t(372, 148, "+", 16, "700", _W, "middle")
    + _t(438, 148, "−", 16, "600", _W, "middle")
    # loop: supply + -> resistor -> transmitter +, transmitter - -> mA meter -> supply -
    + _box(560, 40, 200, 60, "#fff9db", "#f59f00")
    + _t(660, 68, "24 V DC loop supply", 13, "700", "#7a5b00", "middle")
    + _t(600, 90, "+", 15, "700", _W, "middle")
    + _t(720, 90, "−", 16, "600", _W, "middle")
    + f'<polyline points="600,100 600,200" fill="none" stroke="{_W}" stroke-width="2.5"/>'
    + '<rect x="585" y="200" width="30" height="60" fill="#fff" stroke="#343a40" stroke-width="2.5"/>'
    + _t(625, 225, "250 ohm", 12, "700", _W)
    + _t(625, 241, "resistor", 12, "400", _W)
    + f'<polyline points="600,260 600,300 372,300 372,160" fill="none" stroke="{_W}" stroke-width="2.5"/>'
    + f'<polyline points="438,160 438,340 720,340 720,300" fill="none" stroke="{_W}" stroke-width="2.5"/>'
    + f'<circle cx="720" cy="270" r="30" fill="#fff" stroke="{_W}" stroke-width="2.5"/>'
    + _t(720, 275, "mA", 14, "700", _W, "middle")
    + f'<line x1="720" y1="240" x2="720" y2="100" stroke="{_W}" stroke-width="2.5"/>'
    + _t(684, 266, "Meter in", 11, "400", "#555", "end")
    + _t(684, 280, "series", 11, "400", "#555", "end")
    # HART communicator across resistor
    + _box(470, 200, 90, 60, "#ebfbee", "#2b8a3e")
    + _t(515, 226, "HART", 13, "700", "#1f6a2f", "middle")
    + _t(515, 244, "communicator", 10, "600", "#1f6a2f", "middle")
    + '<polyline points="560,215 600,215" fill="none" stroke="#2b8a3e" stroke-width="2" stroke-dasharray="5,3"/>'
    + '<polyline points="560,245 600,245" fill="none" stroke="#2b8a3e" stroke-width="2" stroke-dasharray="5,3"/>'
    + _t(30, 290, "Compare reference pressure", 12, "700", _T)
    + _t(30, 308, "with measured mA at each", 12, "400", "#343a40")
    + _t(30, 326, "test point, going up and down", 12, "400", "#343a40")
)

BODY = [
    takeaways([
        "Use a pressure reference at least three times more accurate than the transmitter; Fluke's guidance assumes 4 to 1.",
        "Exercise the sensor, set the position zero, then record an as found test going up and coming down before you touch any adjustment.",
        "Changing LRV and URV with a communicator is reranging, not calibration. Errors are corrected with a zero, sensor or output trim.",
        "ISA suggests every 4 to 6 years for a direct mounted indoor transmitter on a stable process, and half that with a remote seal.",
    ]),
    p("<strong>Pressure transmitter calibration</strong> compares what the transmitter reports with a known pressure, records the difference and corrects it only when it falls outside the tolerance you set. SWME supplies " + link("/pressure-transmitters", "pressure transmitters") + " and the " + link("/test-calibration", "test and calibration equipment") + " used to check them."),
    toc([("equipment", "Equipment and accuracy ratio"), ("isolate", "Isolating the transmitter"), ("procedure", "Pressure transmitter calibration procedure"),
         ("example", "Worked example"), ("trims", "Zero, sensor and output trims"), ("effects", "Installation effects"),
         ("interval", "How often to calibrate"), ("mistakes", "Common mistakes"), ("faq", "FAQ")]),
    h2("equipment", "Equipment and Accuracy Ratio"),
    p("ISA's " + ext("https://www.isa.org/intech-home/2016/september-october/departments/basics-of-calibrating-pressure-transmitters", "basics of calibrating pressure transmitters") + " lists an accurate pressure source, a multimeter for the 4 to 20 mA signal and a communicator for HART, Foundation Fieldbus or Profibus devices. The reference must be NIST traceable and at least three times more accurate than the transmitter. Fluke's guidance on test uncertainty assumes a 4 to 1 ratio. Emerson notes that API 21.1 accepts 2 times, recommends 3 times in the field and uses equipment 5 to 10 times more accurate in its own factory."),
    p("On the bench, Fluke uses a deadweight tester, a test hose and test leads, reading the reference pressure and the mA output together at each point. Fluke also points out that most communicators cannot measure or source analog values, so you still need the meter. A HART loop needs between 230 and 1,100 ohms, and 250 ohms is the usual choice. On the bench there is no input card in the loop, so you add the resistor yourself."),
    svg(_diag, "Bench setup for pressure transmitter calibration: the pressure source feeds the reference and the transmitter, the mA meter sits in series with the loop, and the HART communicator connects across the 250 ohm resistor", 360),
    h2("isolate", "Isolating the Transmitter from the Process"),
    p("For a DP transmitter on a 3 valve manifold, close the low side block valve, open the equaliser, close the high side block valve, then bleed the capsule. To return it to service, start with all valves closed, open the equaliser, open the high side block slowly, close the equaliser and open the low side block. That order means full line pressure never sits on one side of the capsule alone. On a 5 valve manifold, never leave the equalising valves open while both block valves are open. Our " + link("/manifolds-fittings", "manifolds and fittings") + " page covers the hardware."),
    h2("procedure", "Pressure Transmitter Calibration Procedure"),
    INFOGRAPHIC,
    checklist([
        ("Mount it steady", "Fix the transmitter in a stable fixture free of vibration, in the position it is used in."),
        ("Exercise the sensor", "ISA takes it to about 90% of range for 30 seconds and vents it, for example 130 to 135 psig on a 150 psi cell."),
        ("Set damping to zero", "The FieldComm Group recommends this before testing; put the original value back afterwards."),
        ("Position zero", "With the transmitter vented, correct any offset from mounting position."),
        ("Record as found", "Apply each test point going up and again coming down, hold up to about 30 seconds and write down reference pressure, mA and digital PV."),
        ("Adjust only if needed", "If every point is within the maximum permissible error, leave it. ISA's rule: if it is not documented, it did not happen."),
        ("Record as left", "After any trim, repeat the full test and file both sets of results."),
    ]),
    p("ISA uses 0, 50 and 100% (4, 12 and 20 mA). Emerson verifies at zero, about 25%, 50%, 100%, then about 80%, 20% and back to zero. The " + ext("https://www.instrumentationblog.in/category/process-instrumentation/calibration/", "calibration procedures and checklists") + " in this collection follow the same up and down pattern for other instruments, and our " + link("/how-to-calibrate-a-pressure-gauge", "pressure gauge calibration guide") + " applies it to gauges."),
    h2("example", "Worked Example: Error as a Percent of Span"),
    p("The control.com textbook calculates error as (measured mA minus ideal mA) divided by the 16 mA span, times 100. Take a transmitter ranged 0 to 10 bar. The ideal current is 4 + 16 × P / 10, so the five test points should read:"),
    table(["Test pressure", "Ideal output", "Example reading", "Error, % of span"], [
        ["0 bar", "4.00 mA", "4.01 mA", "+0.06%"],
        ["2.5 bar", "8.00 mA", "7.98 mA", "−0.13%"],
        ["5 bar", "12.00 mA", "12.05 mA", "+0.31%"],
        ["7.5 bar", "16.00 mA", "16.02 mA", "+0.13%"],
        ["10 bar", "20.00 mA", "19.99 mA", "−0.06%"],
    ]),
    p("The readings are illustrative. With a tolerance of ±0.25% of span the 5 bar point fails; with ±0.5% the transmitter passes and should be left alone. In the textbook's own 0 to 200 PSI example, the 25% point read 7.98 mA going up and 8.03 mA coming down, minus 0.125% and +0.188%, a hysteresis of 0.313%. The " + ext("https://zentacalculator.com/engineering/4-20ma-scaling/", "4 to 20 mA scaling calculator") + " gives the ideal current at any test pressure, and the " + ext("https://zentacalculator.com/engineering/calibration-error/", "calibration error calculator") + " turns each reading into a percent of span error for the record."),
    h2("trims", "Zero, Sensor and Output Trims"),
    p("A smart transmitter has two conversions: the sensor reading goes through an analog to digital converter to become the PV, and the PV goes through a digital to analog converter to become the mA output. The " + ext("https://control.com/textbook/instrument-calibration/lrv-and-urv-settings-digital-trim-digital-transmitters/", "explanation of LRV, URV and digital trims") + " states that setting LRV and URV digitally is not a legitimate pressure transmitter calibration. A sensor trim corrects the input side, and an output trim corrects the output side."),
    rows([
        ("Zero trim", "The FieldComm Group calls it the proper way to correct a zero shift."),
        ("Sensor trim", "One or two points, usually an offset at low pressure and a slope at high pressure. Needed if you use the digital PV."),
        ("Output trim", "Also called 4 to 20 mA, current loop or D/A trim, with two points close to or just outside 4 and 20 mA."),
        ("Reranging", "Changes LRV and URV. It moves the range but does not correct error."),
    ], "Which adjustment fixes what"),
    p("According to Fluke, if only the 4 to 20 mA signal is used, reranging, output trim and zero trim apply; if digital outputs are used, a sensor trim is needed. The FieldComm Group's " + ext("https://www.fieldcommgroup.org/sites/default/files/imce_files/technology/documents/HART_Calibrating_HART_transmitters.pdf", "guide to calibrating HART transmitters") + " warns that trimming the loop current to make a display read right adds a compensating error, and that local zero and span buttons often corrupt the internal digital values. Checking the digital PV as well as the mA shows which side the error is on."),
    dyk("Emerson recommends calibrating only when it is actually required, because calibration can degrade accuracy. ISA adds that a sensor trim on a new unit is in effect a single point calibration that can undo a factory calibration made with up to 100 test points."),
    h2("effects", "Installation Effects That Look Like Calibration Errors"),
    p("Emerson uses the zero offset trim to correct mounting position and line pressure effects, and recommends one after every new installation. On " + link("/differential-pressure-transmitters", "differential pressure transmitters") + " with remote seals, Yokogawa explains that temperature changes the fill fluid density and so the head pressure, and that the longer capillary is affected more. Our " + link("/what-is-a-pressure-transmitter", "pressure transmitter guide") + " covers sensor types and outputs."),
    twocol([
        ("Gas service", "bi-wind", [
            "Mount the transmitter above the tapping points",
            "Slope impulse lines at least 1 ft of rise for every 10 ft of run",
            "Liquid trapped in a low point gives a false reading",
        ]),
        ("Liquid and steam service", "bi-droplet", [
            "Mount the transmitter below the tapping points",
            "Any high point can trap vapour and cause an improper reading",
            "Vent the lines before you take the as found reading",
        ]),
    ]),
    h2("interval", "How Often to Calibrate"),
    p("ISA suggests every 4 to 6 years for a direct mounted transmitter indoors on a stable process and every 1 to 4 years outdoors. Halve the interval for remote seals and for processes with pressure swings or overpressure events. Emerson's " + ext("https://d1-live.emerson.com/documents/automation/technical-note-how-to-calculate-pressure-transmitter-calibration-intervals-en-7432098.pdf", "method for calculating calibration intervals") + " divides the allowed performance minus the total probable error by the stability per month. In its example, a 3051S Ultra with stability of ±0.15% of upper range limit over 15 years, a requirement of ±0.5% of span and 1,400 psig static pressure has a total probable error of ±0.155% of span, giving about 104 months. API 21.1 asks for verification every quarter but calibration only when verification fails."),
    h2("mistakes", "Common Mistakes to Avoid"),
    mistakes([
        ("Calibrating cold.", "Skipping the exercise step leaves hysteresis in the as found data."),
        ("Using reference accuracy as the tolerance.", "ISA says to set an achievable maximum permissible error instead."),
        ("Routine sensor trims on new units.", "They can make a well calibrated transmitter worse."),
        ("Leaving damping on.", "Readings lag, and the up and down points no longer match."),
    ]),
    h2("faq", "Frequently Asked Questions"),
    faq([
        ("Is reranging with a HART communicator the same as calibration?", "No. It moves LRV and URV but does not compare the output with a reference or correct any error."),
        ("How accurate does my reference need to be?", "At least three times more accurate than the transmitter; a 4 to 1 ratio is the common target."),
        ("Should I adjust a transmitter that is within tolerance?", "No. Record the as found result and leave it, since unnecessary adjustment can degrade accuracy."),
    ]),
]
