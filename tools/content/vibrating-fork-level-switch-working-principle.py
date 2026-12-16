META = {
    "category": "level-measurement-guides",
    "title": "Vibrating Fork Level Switch Working Principle",
    "keyword": "vibrating fork level switch",
    "subtitle": "How a piezo driven fork detects liquid by a drop in resonant frequency, the density, viscosity and particle limits in real datasheets, switching delays, dry on and wet on modes, and how to mount one in a tank or pipe",
    "meta_title": "Vibrating Fork Level Switch: How It Works",
    "meta_description": "Vibrating fork level switch working principle: 1400 Hz resonance, density and viscosity limits, switch point, delay, dry on or wet on modes and mounting rules.",
    "summary": "How a tuning fork point level switch works, the limits that real datasheets give for density, viscosity and solids, how the switch point and delay behave, and the mounting rules for tanks and pipes.",
    "card_title": "How a Vibrating Fork Switch Works",
    "author": "SWME Technical Staff",
    "published": "2026-12-16",
    "status": "published",
    "sort_order": 21,
    "thumbnail": "thumbnail.webp",
}

_C = "#0c8599"
_TX = "#0a5f6d"


def _wave(x0, y0, w, cycles, amp, col):
    import math
    pts = []
    n = 240
    for i in range(n + 1):
        x = x0 + w * i / n
        y = y0 - amp * math.sin(2 * math.pi * cycles * i / n)
        pts.append(f"{x:.1f},{y:.1f}")
    return f'<polyline points="{" ".join(pts)}" fill="none" stroke="{col}" stroke-width="2.2"/>'


def _fork(x, y, label, sub):
    # horizontal fork entering from the tank wall at x, centred on y
    return (f'<rect x="{x}" y="{y - 14}" width="26" height="28" fill="#495057"/>'
            f'<rect x="{x + 26}" y="{y - 10}" width="56" height="6" rx="3" fill="#868e96"/>'
            f'<rect x="{x + 26}" y="{y + 4}" width="56" height="6" rx="3" fill="#868e96"/>'
            f'<rect x="{x - 58}" y="{y - 18}" width="58" height="36" rx="6" fill="#fff" stroke="#495057" stroke-width="1.5"/>'
            f'<text x="{x - 29}" y="{y + 5}" text-anchor="middle" font-size="11" fill="#495057">Switch</text>'
            f'<text x="{x + 96}" y="{y - 2}" font-size="13" font-weight="700" fill="{_TX}">{label}</text>'
            f'<text x="{x + 96}" y="{y + 15}" font-size="12" fill="#495057">{sub}</text>')


_SVG = (
    f'<text x="200" y="28" text-anchor="middle" font-size="15" font-weight="700" fill="{_TX}">Point level duty in a tank</text>'
    # tank
    '<rect x="100" y="50" width="200" height="290" fill="none" stroke="#495057" stroke-width="3"/>'
    '<rect x="102" y="170" width="196" height="168" fill="#c5f6fa"/>'
    f'<line x1="102" y1="170" x2="298" y2="170" stroke="{_C}" stroke-width="2"/>'
    '<text x="250" y="200" text-anchor="middle" font-size="12" fill="#0a5f6d">Liquid</text>'
    + _fork(100, 100, "High alarm", "fork in air")
    + _fork(100, 280, "Low alarm", "fork covered")
    + f'<text x="590" y="28" text-anchor="middle" font-size="15" font-weight="700" fill="{_TX}">What the electronics see</text>'
    '<text x="440" y="80" font-size="13" font-weight="600" fill="#212529">Fork in air: natural frequency</text>'
    '<text x="440" y="97" font-size="12" fill="#495057">about 1400 Hz on the Rosemount 2120</text>'
    + _wave(440, 140, 300, 9, 22, "#1971c2")
    + '<text x="440" y="215" font-size="13" font-weight="600" fill="#212529">Fork covered: frequency falls</text>'
    '<text x="440" y="232" font-size="12" fill="#495057">denser liquid, lower frequency</text>'
    + _wave(440, 275, 300, 5, 22, _C)
    + '<text x="590" y="330" text-anchor="middle" font-size="12" fill="#495057">The shift past a threshold changes the output state</text>'
)

BODY = [
    takeaways([
        "A piezo crystal drives the fork at its natural frequency. Liquid on the tines lowers that frequency, and the electronics switch the output when it shifts.",
        "Typical liquid limits from two datasheets: density from 600 kg/m³ (or a relative density of 0.45 on one ABB model) and viscosity up to 10,000 to 20,000 cP.",
        "On water the Rosemount 2110 switches 13 mm from the fork tip with 2.5 mm of hysteresis, and the point moves with density.",
        "Particles above 5 mm, tines touching a wall and plant vibration near the fork frequency are the conditions the manuals warn about.",
    ]),
    p("A <strong>vibrating fork level switch</strong> tells you that liquid has reached, or left, one point in a vessel. It has no moving float and needs no calibration on site. See our " + link("/level-switches", "level switches") + " for the models we supply in the UAE."),
    h2("principle", "A Fork Tuned to Its Own Frequency"),
    svg(_SVG, "Left: one vibrating fork level switch mounted high for a high alarm and one mounted low for a low alarm. Right: the fork vibrates at its natural frequency in air and at a lower frequency when covered by liquid. Waves not to scale.", 345),
    p("Emerson describes the drive in its " + ext("https://d1-live.emerson.com/documents/automation/product-data-sheet-rosemount-2110-compact-vibrating-fork-liquid-level-switch-en-73574.pdf", "Rosemount 2110 data sheet") + ": a piezoelectric crystal oscillates the forks at their natural frequency. When liquid covers the tines the frequency falls, and the denser the liquid, the lower it goes."),
    p("A common arrangement uses two piezo elements. One drives the fork and the other turns its motion back into an electrical signal, so the electronics can track the frequency."),
    dyk("The fork does not need the liquid to conduct or to have a high dielectric constant, which is what " + link("/capacitance-level-measurement-explained", "capacitance probes") + " rely on. WIKA's " + ext("https://www.manualslib.com/manual/3320393/Wika-Tls.html?page=5", "TLS manual") + " sums up the principle in one line: when the fork is immersed, its frequency decreases."),
    h3("Why the fork ignores most process changes"),
    p("The switch reacts to the mass of liquid on the tines, not to conductivity or dielectric constant. Emerson says the 2120 is virtually unaffected by turbulence, foam, solids content, coating and liquid properties, and the 2110 by foam, turbulence, vibration and coating."),
    p("ABB describes its RS85 as a piezoelectric tuning fork that shows a large change in resonant frequency in any liquid. A microprocessor keeps the sensor at resonance as it goes from dry to wet."),
    h2("limits", "Limits Printed in Vibrating Fork Level Switch Datasheets"),
    p("The figures below come from three product documents read for this guide. They are useful as a first filter before you open a specific datasheet."),
    table(["Item", "Rosemount 2110", "Rosemount 2120", "ABB RS85"],
          [["Minimum density", "600 kg/m³", "600 kg/m³", "Relative density 0.45 to 2.0, adjustable"],
           ["Viscosity", "0.2 to 10,000 cP", "Up to 10,000 cP", "Up to 20,000 cP"],
           ["Process temperature", "−40 to 150 °C", "−40 to 150 °C", "−40 to 177 °C with HT6 extension"],
           ["Pressure", "100 barg threaded, 30 barg Tri Clamp", "100 barg threaded, 30 barg Tri Clamp", "138 bar"],
           ["Switching delay", "Fixed 1 s", "0.3, 1, 3, 10 or 30 s", "Adjustable"],
           ["Fork or probe length", "50 mm projection", "Extensions up to 4 m", "Probes up to 3048 mm"],
           ["Largest particle", "5 mm", "5 mm", "Not stated"]]),
    p("Sources: the 2110 data sheet, the " + ext("https://s1-live.emerson.com/documents/automation/manual-rosemount-2120-level-switch-vibrating-fork-en-76198.pdf", "Rosemount 2120 reference manual") + " and the " + ext("https://new.abb.com/products/measurement-products/level/vibrating-fork-level-switches/rs85", "ABB RS85 product page") + ". If your liquid sits near any of these limits, ask the maker for a test before ordering."),
    h2("switching", "Switch Point, Delay and Output Mode"),
    rows([
        ("Switch point", "On water the 2110 switches 13 mm from the fork tip when mounted vertically, or 13 mm from the fork edge when mounted horizontally. A light liquid moves the point toward the process connection; a dense one moves it toward the tip."),
        ("Hysteresis", "About 2.5 mm on water, so a rippling surface does not make the output chatter."),
        ("Time delay", "The 2120 lets you pick 0.3, 1, 3, 10 or 30 seconds. Emerson says the delay virtually eliminates false switching from splashing."),
        ("Dry on or wet on", "You choose which condition energises the output. On the 2110 the choice is made by plug wiring; on the RS85 the fail safe mode is set with a magnet or pushbuttons."),
    ]),
    p("Because the switch point moves with density, a fork set up on water will switch slightly higher or lower on your product. For a tight high alarm, check the volume this represents with the " + ext("https://zentacalculator.com/engineering/vertical-tank-volume/", "vertical tank volume calculator") + ", which gives the contents below any height you enter."),
    h2("outputs", "Outputs, Tests and Approvals"),
    p("The 2120 offers direct load, DPCO relay, PNP for a PLC, NAMUR and 8/16 mA electronics. A heartbeat LED flashes when the output is off and stays lit when it is on, and a magnet held to the housing changes the output so you can test the loop."),
    p("The 2120 has been third party assessed to IEC 61508. The 2110 carries DIBt approval for overfill protection under the German WHG rules."),
    h2("install", "Mounting the Fork in a Tank or Pipe"),
    p("The 2120 manual allows any angle that lets the liquid flow freely through the gap between the tines. Its own rules for tanks and pipes are short:"),
    rows([
        ("Keep clear of flow", "Keep the forks away from agitators and inlet pipes, and never let them touch the wall or internal fittings."),
        ("Align the tines", "Use the groove or notch on the fitting so the liquid can flow and drain between the tines."),
        ("In a pipe", "The pipe needs at least 35 mm bore. The tines must reach at least 22 mm into it with 7 mm or more between tines and wall."),
        ("Long forks", "Support extended forks at no more than 1.0 m intervals."),
        ("Insulated vessels", "Leave 100 mm clear all round the housing."),
    ]),
    p("Our guide to " + link("/point-level-vs-continuous-level-measurement", "point level vs continuous level measurement") + " helps decide whether a switch alone is enough for your tank."),
    h2("mistakes", "Where Fork Switches Get Into Trouble"),
    mistakes([
        ("Large solids.", "Particles above 5 mm can lodge between the tines. The 2120 manual asks for extra care beyond that size."),
        ("Dense foam.", "Most foam is ignored, but very dense foams such as ice cream or orange juice may be read as liquid."),
        ("Wall build up.", "Keep enough distance between the fork and any crust growing on the vessel wall, or the crust can reach the tines."),
        ("Plant vibration.", "Pumps or machines vibrating near the 1400 Hz fork frequency need a second look before you mount the switch."),
        ("Light liquids.", "Below 600 kg/m³ the 2110 and 2120 are out of range. The RS85 reaches down to a relative density of 0.45."),
    ]),
    p("Floats remain a simple choice for clean liquids; " + link("/float-level-switches-explained", "float level switches explained") + " covers them, and our overview of " + link("/level-switch-types", "level switch types") + " sets the fork beside conductive, capacitive and paddle designs. More background on level instruments is in this " + ext("https://www.instrumentationblog.in/category/process-instrumentation/level-measurement/", "collection of level measurement articles") + "."),
    h2("faq", "Frequently Asked Questions"),
    faq([
        ("Does a vibrating fork level switch need calibration?", "No field calibration is needed for normal liquids. Emerson's level switch pages list no calibration as a feature, and the ABB RS85 lets you adjust a density setting when the product is very light or very heavy."),
        ("Can a fork switch work in a pipe instead of a tank?", "Yes. The 2120 manual gives pipe rules: a bore of at least 35 mm, tines reaching 22 mm or more into the flow and at least 7 mm between the tines and the pipe wall."),
        ("How do I test the switch without filling the tank?", "On the Rosemount 2110 and 2120 you hold a magnet to the test point on the housing. The output changes state, so you can prove the wiring and the alarm in the control system."),
        ("What happens if the fork is coated?", "Emerson and ABB both say coating has little or no effect on these switches. The limit is a coating or crust heavy enough to bridge the tines or reach them from the wall."),
    ]),
]
