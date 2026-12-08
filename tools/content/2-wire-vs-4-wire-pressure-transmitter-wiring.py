META = {
    "category": "pressure-measurement-guides",
    "title": "2 Wire vs 4 Wire Pressure Transmitter Wiring",
    "keyword": "2 wire transmitter",
    "subtitle": "How a loop powered 2 wire transmitter shares one pair for power and signal, how 3 wire and 4 wire devices differ, how to check the loop voltage budget, and what the NAMUR NE 43 fault currents mean",
    "meta_title": "2 Wire vs 4 Wire Pressure Transmitter Wiring Explained",
    "meta_description": "2 wire vs 4 wire transmitter wiring: loop power, the 4 mA power budget, loop resistance and supply voltage, 3 wire devices, isolation and NE 43 fault currents.",
    "summary": "One pair or two: how loop powered and separately powered transmitters are wired, how to check the loop voltage budget, and when each one makes sense.",
    "card_title": "2 Wire vs 4 Wire Wiring",
    "author": "SWME Technical Staff",
    "published": "2026-12-08",
    "status": "published",
    "sort_order": 15,
    "thumbnail": "thumbnail.webp",
    "infographic": {
        "layout": "grid",
        "title": "Four Checks on a 2 Wire Loop",
        "alt": "Infographic with four checks on a 2 wire transmitter loop: supply voltage, total loop resistance, the power budget under 4 mA, and the NAMUR NE 43 fault currents",
        "steps": [
            ["Supply", "A 24 V DC supply is the usual starting point for a 4 to 20 mA loop."],
            ["Loop resistance", "Rmax = (supply voltage minus transmitter minimum) / 0.020 A. With 24 V and 12 V, that is 600 Ω."],
            ["Power budget", "The transmitter has to run on less than 4 mA, because 4 mA is the bottom of the signal."],
            ["Fault currents", "NE 43 keeps measurement between 3.8 and 20.5 mA, so currents outside that band mean a fault."],
        ],
    },
}

_C = "#5f3dc4"
_T = "#3b2a8c"


def _t(x, y, s, size=13, w="600", fill="#343a40", anchor="start"):
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{size}" font-weight="{w}" fill="{fill}">{s}</text>'


def _zig(x1, x2, y):
    n = 8
    step = (x2 - x1) / n
    pts = [f"{x1},{y}"]
    for i in range(1, n):
        pts.append(f"{x1 + i * step:.0f},{y + (8 if i % 2 else -8)}")
    pts.append(f"{x2},{y}")
    return f'<polyline points="{" ".join(pts)}" fill="none" stroke="#212529" stroke-width="2.5"/>'


def _ln(pts, col="#212529"):
    return f'<polyline points="{pts}" fill="none" stroke="{col}" stroke-width="2.5"/>'


def _wiring():
    o = [arrow_defs(_C)]
    box = 'fill="#f3f0ff" stroke="#5f3dc4" stroke-width="2"'
    # divider
    o.append('<line x1="400" y1="20" x2="400" y2="395" stroke="#ced4da" stroke-width="1.5" stroke-dasharray="6 5"/>')
    # ---------------- left: 2 wire
    o.append(_t(205, 30, "2 wire: one pair for power and signal", 14, "700", _T, "middle"))
    o.append(f'<rect x="40" y="150" width="100" height="80" rx="8" {box}/>')
    o.append(_t(90, 186, "Supply", 13, "700", _T, "middle"))
    o.append(_t(90, 204, "24 V DC", 13, "600", "#343a40", "middle"))
    o.append(_t(100, 166, "+", 14, "700", "#c92a2a", "middle"))
    o.append(_t(100, 225, "−", 14, "700", "#1864ab", "middle"))
    o.append(f'<rect x="250" y="60" width="130" height="80" rx="8" {box}/>')
    o.append(_t(325, 95, "2 wire", 13, "700", _T, "middle"))
    o.append(_t(325, 113, "transmitter", 13, "700", _T, "middle"))
    o.append(_t(262, 90, "+", 14, "700", "#c92a2a"))
    o.append(_t(262, 121, "−", 14, "700", "#1864ab"))
    o.append(_ln("90,150 90,85 250,85", "#c92a2a"))
    o.append(_ln("250,115 220,115 220,300", "#1864ab"))
    o.append(_ln("220,300 200,300", "#1864ab"))
    o.append(_zig(140, 200, 300))
    o.append(_ln("140,300 90,300 90,230", "#1864ab"))
    o.append(f'<line x1="130" y1="72" x2="200" y2="72" stroke="{_C}" stroke-width="2.5" marker-end="url(#ah)"/>')
    o.append(_t(165, 62, "4 to 20 mA", 12, "700", _C, "middle"))
    o.append(_t(170, 332, "250 Ω receiver resistor", 12, "700", "#343a40", "middle"))
    o.append(_t(170, 349, "1 to 5 V across it", 12, "400", "#555", "middle"))
    o.append(_t(205, 385, "The transmitter runs on less than 4 mA", 12, "600", "#343a40", "middle"))
    # ---------------- right: 4 wire
    o.append(_t(600, 30, "4 wire: separate power and signal pairs", 14, "700", _T, "middle"))
    o.append(f'<rect x="420" y="60" width="110" height="70" rx="8" {box}/>')
    o.append(_t(475, 90, "Power", 13, "700", _T, "middle"))
    o.append(_t(475, 108, "AC or DC", 13, "600", "#343a40", "middle"))
    o.append(f'<rect x="640" y="55" width="140" height="110" rx="8" {box}/>')
    o.append(_t(710, 100, "4 wire", 13, "700", _T, "middle"))
    o.append(_t(710, 118, "transmitter", 13, "700", _T, "middle"))
    o.append(_ln("530,80 640,80", "#e67700"))
    o.append(_ln("530,110 640,110", "#e67700"))
    o.append(_t(585, 72, "Power pair", 12, "700", "#a35400", "middle"))
    o.append(_t(661, 160, "−", 13, "700", "#1864ab", "middle"))
    o.append(_t(700, 160, "+", 13, "700", "#c92a2a", "middle"))
    o.append(_ln("700,165 700,300", "#c92a2a"))
    o.append(_ln("700,300 680,300", "#c92a2a"))
    o.append(_zig(600, 680, 300))
    o.append(_ln("600,300 580,300 580,200 660,200 660,165", "#1864ab"))
    o.append(f'<line x1="715" y1="215" x2="715" y2="270" stroke="{_C}" stroke-width="2.5" marker-end="url(#ah)"/>')
    o.append(_t(640, 245, "4 to 20 mA", 12, "700", _C, "middle"))
    o.append(_t(640, 332, "Receiver input", 12, "700", "#343a40", "middle"))
    o.append(_t(640, 349, "Signal pair carries only the signal", 12, "400", "#555", "middle"))
    o.append(_t(600, 385, "Isolated signal, more cable and a local supply", 12, "600", "#343a40", "middle"))
    return "".join(o)


BODY = [
    takeaways([
        "A 2 wire transmitter takes its power from the same pair that carries its 4 to 20 mA signal, so it has to run on less than 4 mA.",
        "A 4 wire transmitter has one pair for power, AC or DC, and a separate pair for the signal, which gives galvanic isolation.",
        "Check the loop voltage budget: Rmax = (supply voltage minus transmitter minimum voltage) / 0.020 A.",
        "Under NAMUR NE 43, measurement stays between 3.8 and 20.5 mA, so a control system can tell a fault from a low or high reading.",
    ]),
    p("Most process pressure transmitters send their reading as a 4 to 20 mA current, and how the device gets its power decides how many wires it needs. Forbes Marshall calls the 4 to 20 mA current loop the long standing industry standard for analog signals. A <strong>2 wire transmitter</strong> carries power and signal on one pair. A 4 wire transmitter keeps them on separate pairs. SWME supplies " + link("/pressure-transmitters", "pressure transmitters") + " and " + link("/differential-pressure-transmitters", "differential pressure transmitters") + " in both styles."),
    toc([("loop", "How a 2 wire transmitter works"), ("budget", "The loop voltage budget"), ("four", "4 wire and 3 wire transmitters"),
         ("compare", "Side by side"), ("faults", "Fault currents and NAMUR NE 43"), ("choose", "Choosing and wiring"),
         ("mistakes", "Common mistakes"), ("faq", "FAQ")]),
    h2("loop", "How a 2 Wire Transmitter Works"),
    p("The supply, the transmitter and the receiver sit in one series loop. Forbes Marshall describes the transmitter as acting like a variable resistor that sets the loop current between 4 and 20 mA. A Texas Instruments primer on 4 to 20 mA basics adds that the names describe which signals share the wires, not how many wires run to the receiver."),
    svg(_wiring(), "2 wire loop powered wiring compared with 4 wire wiring, where power and signal use separate pairs", 400),
    p("Because the bottom of the signal is 4 mA, the transmitter must run on less than that. The TI primer works through one example: its transmitter chip needs about 200 µA, so with a minimum output of 3.6 mA, 3.4 mA is left for everything else in the input circuit. If the circuits drew 5 mA, the output could never go below 5 mA. Forbes Marshall notes that a 2 wire device cannot power a large display or complex electronics, and Precision Digital says it does not support relays or LEDs."),
    p("The current is the same at every point in a series loop, so the TI primer points out that 8 mA read at the receiver means 8 mA at a transmitter a mile away. Its " + ext("https://e2e.ti.com/cfs-file/__key/communityserver-discussions-components-files/14/3312.4_2D00_20mA_5F00_Basics.pdf", "4 to 20 mA basics notes") + " also say typical noise sources are in the microamp range, small against the 16 mA span. The " + ext("https://zentacalculator.com/engineering/4-20ma-scaling/", "4 to 20 mA scaling calculator") + " converts any loop current back into pressure for your range."),
    INFOGRAPHIC,
    h2("budget", "The Loop Voltage Budget"),
    p("The supply voltage is shared between the transmitter, the receiver resistor and the cable. SensorsONE explains the usual circuit as a 24 V DC supply with a 250 Ω precision load resistor, which gives 1 to 5 V across the resistor. At 20 mA the resistor drops 5 V, leaving 19 V for the transmitter and cable. Raise the load to 500 Ω and only 14 V is left. A minimum voltage must stay across the transmitter terminals, so its " + ext("https://www.sensorsone.com/supply-voltage-and-load-resistance-considerations-for-pressure-transmitters/", "guide to supply voltage and load resistance") + " is worth reading before you add any series device."),
    p("Industrial Monitor Direct gives the maximum loop resistance as Rmax = (supply voltage minus transmitter minimum voltage) / 0.020 A, with a terminal voltage of at least 12 V in its example (it varies by manufacturer). The same source puts 18 AWG copper at 0.0064 Ω per foot. The worked example below uses those figures for a 1,500 ft cable run, which is 3,000 ft of conductor out and back:"),
    table(["Item", "Calculation", "Result"], [
        ["Allowed loop resistance", "(24 V minus 12 V) / 0.020 A", "600 Ω"],
        ["Receiver resistor", "Fixed", "250 Ω"],
        ["Cable, 18 AWG copper", "3,000 ft × 0.0064 Ω/ft", "19.2 Ω"],
        ["Total in the loop", "250 + 19.2", "269.2 Ω"],
        ["Margin left", "600 minus 269.2", "330.8 Ω for indicators or other series loads"],
    ]),
    p("Use your transmitter's own minimum terminal voltage from its datasheet in place of the 12 V example. The " + ext("https://zentacalculator.com/engineering/loop-resistance/", "loop resistance calculator") + " runs the same check for other supplies, loads and cable lengths."),
    h2("four", "4 Wire and 3 Wire Transmitters"),
    p("A 4 wire transmitter has two wires for power, which Forbes Marshall says can be AC or DC, and two separate wires for the signal. Precision Digital adds that the power leads feed the transmitter outside the current loop, and that 24 V AC is common. Forbes Marshall lists 4 wire designs for pH, conductivity, gas analysers, Coriolis, ultrasonic and electromagnetic flow meters, and devices with heaters, RS485 or relays."),
    p("A 3 wire transmitter uses two wires for its supply and a third for the signal, with a shared common. Forbes Marshall says that brings a risk of ground loops, and Precision Digital warns that a 3 wire device may look like a 4 wire device at the terminals."),
    h2("compare", "Side by Side"),
    table(["Feature", "2 wire", "3 wire", "4 wire"], [
        ["Wires", "One pair for power and signal", "Power pair plus one signal wire", "Power pair plus signal pair"],
        ["Power", "From the loop, under 4 mA", "Local supply", "Local AC or DC supply"],
        ["Isolation", "Loop is the only circuit", "None, common ground", "Galvanic isolation"],
        ["Outputs", "Basic 4 to 20 mA", "Can support displays and HART", "Relays, LEDs, serial comms"],
        ["Cost (Precision Digital)", "Much less expensive", "Slightly less than 4 wire", "Generally more expensive"],
    ]),
    dyk("The 4 mA live zero comes from pneumatics. The old 3 to 15 psi signal used 3 psi as a live zero, the TI primer explains, so anything below it could be treated as a fault. The 4 to 20 mA loop copied the idea."),
    h2("faults", "Fault Currents and NAMUR NE 43"),
    p("A live zero lets the control system spot a broken wire: Forbes Marshall notes that loss of the 4 mA floor immediately signals a broken wire or power loss. NAMUR NE 43 adds fixed limits. Electrical Volt states that an NE 43 compliant transmitter limits its measurement output to 3.8 mA and 20.5 mA, and gives this table based on API 551:"),
    table(["Loop current", "Meaning"], [
        ["4 to 20 mA", "Normal measurement"],
        ["3.8 to 4.0 mA", "Under range: process below the calibrated range, transmitter healthy"],
        ["20.0 to 20.5 mA", "Over range: process above the calibrated range"],
        ["3.6 to 3.8 mA", "Transmitter failure"],
        ["0 to 3.6 mA", "Open field wire"],
        ["Above 22 mA", "Short in the field wiring"],
    ]),
    p("Set the alarm thresholds in the control system to match the transmitter's configured failure direction. Our guide on " + link("/how-to-calibrate-a-pressure-transmitter", "how to calibrate a pressure transmitter") + " covers checking the 4 and 20 mA points, and the " + ext("https://instrumentationblog.in/calculators/instrumentation-signal/", "instrumentation signal calculators") + " convert between current, percentage and engineering units."),
    h2("choose", "Choosing and Wiring"),
    checklist([
        ("Start from the instrument", "Precision Digital notes that some devices are not made as 2 wire at all. Analysers and devices with heaters or relays are on the 4 wire list from Forbes Marshall. Our " + link("/what-is-a-pressure-transmitter", "pressure transmitter basics") + " guide explains the sensing side."),
        ("Find out who powers the loop", "Precision Digital notes that loop power comes from a supply built into the transmitter or receiver, or from a separate supply."),
        ("Do the voltage budget", "Add the receiver resistor, cable and any indicators, then check the result against Rmax at 20 mA."),
        ("Match the input card", "Check whether the PLC analog input supplies loop power. The " + ext("https://zentaengineering.com/automation-robotics/plc-hardware-selection/", "PLC hardware selection notes") + " cover analog input choices."),
        ("Plan for hazardous areas", "Forbes Marshall notes 3 wire devices are not typically intrinsically safe. Read " + link("/blog/pressure-measurement-in-hazardous-areas", "pressure measurement in hazardous areas") + " before choosing."),
    ]),
    h2("mistakes", "Common Mistakes"),
    mistakes([
        ("Ignoring voltage drop on long runs.", "Forbes Marshall and Precision Digital both flag it for 2 wire loops. The drop across the loop is largest at 20 mA, so a loop that works at 4 mA can run short of terminal voltage near the top of the range."),
        ("Adding load without recalculating.", "Each indicator or resistor in series takes voltage. SensorsONE shows the available voltage falling from 19 V to 14 V when the load goes from 250 to 500 Ω."),
        ("Expecting relays or LEDs from a 2 wire device.", "The power budget under 4 mA does not allow them. Choose a 4 wire design."),
    ]),
    h2("faq", "Frequently Asked Questions"),
    faq([
        ("What is the difference between a 2 wire and a 4 wire transmitter?", "A 2 wire transmitter is powered by its own 4 to 20 mA loop. A 4 wire transmitter has separate power and signal pairs, so the signal is isolated."),
        ("How much loop resistance can a 2 wire transmitter drive?", "With a 24 V supply and a 12 V transmitter minimum, (24 minus 12) / 0.020 A gives 600 Ω in total, receiver resistor and cable included."),
        ("Why does a 2 wire loop start at 4 mA?", "The live zero leaves current to power the transmitter and makes a broken wire show up as a current near zero."),
    ]),
]
