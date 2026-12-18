META = {
    "category": "flow-measurement-guides",
    "title": "Steam Flow Measurement Methods",
    "keyword": "steam flow measurement",
    "subtitle": "Vortex, orifice and other meters for saturated and superheated steam, the errors that come from missing density compensation and wet steam, and how turndown works out on a real line",
    "meta_title": "Steam Flow Measurement Methods Explained",
    "meta_description": "Steam flow measurement: vortex, DP, Coriolis and other meters, density compensation for saturated and superheated steam, wet steam errors and turndown.",
    "summary": "How plants meter steam: vortex, DP and Coriolis options, pressure and temperature compensation, wet steam and superheat errors, and a turndown example on a 3 inch line.",
    "card_title": "Steam Flow Measurement Methods",
    "author": "SWME Technical Staff",
    "published": "2026-12-18",
    "status": "published",
    "sort_order": 22,
    "thumbnail": "thumbnail.webp",
}

_C = "#1971c2"
_TX = "#14508a"
_BG = "#eef5fd"


def _tbox(x, y, w, h, lines, fill="#fff"):
    out = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="{fill}" stroke="{_C}" stroke-width="2"/>'
    n = len(lines)
    for k, ln in enumerate(lines):
        ty = y + h / 2 + (k - (n - 1) / 2) * 16 + 5
        out += f'<text x="{x + w / 2:.0f}" y="{ty:.0f}" text-anchor="middle" font-size="12" fill="{_TX}">{ln}</text>'
    return out


_SVG = (
    arrow_defs(_C)
    + f'<text x="400" y="26" text-anchor="middle" font-size="15" font-weight="700" fill="{_TX}">A compensated steam metering loop</text>'
    # pipe
    + '<rect x="30" y="150" width="740" height="10" fill="#adb5bd"/><rect x="30" y="210" width="740" height="10" fill="#adb5bd"/>'
    + '<rect x="30" y="160" width="740" height="50" fill="#f1f3f5"/>'
    + f'<line x1="45" y1="185" x2="110" y2="185" stroke="{_C}" stroke-width="3" marker-end="url(#ah)"/>'
    + f'<text x="45" y="176" font-size="12" fill="{_TX}">Steam</text>'
    # separator
    + '<rect x="130" y="140" width="70" height="90" rx="14" fill="#dee2e6" stroke="#495057" stroke-width="2"/>'
    + '<text x="165" y="190" text-anchor="middle" font-size="12" fill="#212529">Separator</text>'
    + '<line x1="165" y1="230" x2="165" y2="262" stroke="#495057" stroke-width="2"/>'
    + '<rect x="150" y="262" width="30" height="18" fill="#868e96"/>'
    + '<text x="165" y="300" text-anchor="middle" font-size="12" fill="#495057">Trap drains</text>'
    + '<text x="165" y="316" text-anchor="middle" font-size="12" fill="#495057">condensate</text>'
    # straight run marker
    + '<line x1="210" y1="240" x2="380" y2="240" stroke="#868e96" stroke-dasharray="4 4"/>'
    + '<text x="295" y="258" text-anchor="middle" font-size="12" fill="#495057">Straight run upstream</text>'
    # meter
    + f'<rect x="390" y="138" width="70" height="94" rx="6" fill="{_BG}" stroke="{_C}" stroke-width="2"/>'
    + f'<rect x="420" y="160" width="10" height="50" fill="{_C}"/>'
    + f'<text x="425" y="250" text-anchor="middle" font-size="12" fill="{_TX}">Flow element</text>'
    + f'<text x="425" y="266" text-anchor="middle" font-size="12" fill="{_TX}">(vortex or DP)</text>'
    # P and T
    + '<line x1="530" y1="150" x2="530" y2="120" stroke="#495057" stroke-width="2"/>'
    + '<circle cx="530" cy="106" r="14" fill="#fff" stroke="#495057" stroke-width="2"/><text x="530" y="111" text-anchor="middle" font-size="12" font-weight="700">P</text>'
    + '<line x1="590" y1="150" x2="590" y2="120" stroke="#495057" stroke-width="2"/>'
    + '<circle cx="590" cy="106" r="14" fill="#fff" stroke="#495057" stroke-width="2"/><text x="590" y="111" text-anchor="middle" font-size="12" font-weight="700">T</text>'
    # computer
    + _tbox(300, 44, 170, 56, ["Flow computer", "steam tables give density"], fill=_BG)
    + f'<line x1="425" y1="138" x2="425" y2="104" stroke="{_C}" stroke-width="2" marker-end="url(#ah)"/>'
    + f'<polyline points="530,92 530,72 474,72" fill="none" stroke="{_C}" stroke-width="2" marker-end="url(#ah)"/>'
    + f'<polyline points="590,92 590,60 474,60" fill="none" stroke="{_C}" stroke-width="2" marker-end="url(#ah)"/>'
    + f'<line x1="300" y1="72" x2="230" y2="72" stroke="{_C}" stroke-width="2" marker-end="url(#ah)"/>'
    + _tbox(70, 50, 156, 44, ["Mass flow, kg/h", "and heat energy"])
    # notes
    + '<rect x="620" y="250" width="160" height="78" rx="8" fill="#fff9db" stroke="#ffe066"/>'
    + '<text x="700" y="272" text-anchor="middle" font-size="12" fill="#212529">Saturated steam:</text>'
    + '<text x="700" y="288" text-anchor="middle" font-size="12" fill="#212529">P or T is enough</text>'
    + '<text x="700" y="306" text-anchor="middle" font-size="12" fill="#212529">Superheated steam:</text>'
    + '<text x="700" y="322" text-anchor="middle" font-size="12" fill="#212529">P and T both needed</text>'
)

BODY = [
    takeaways([
        "Steam is compressible, so a flow meter needs density to give mass flow. Saturated steam needs pressure or temperature; superheated steam needs both.",
        "Without compensation, a pressure drop from 5 to 4.2 bar g made a vortex meter over read by 14.42% and an orifice meter by 6.96% in one worked example.",
        "Wet steam makes meters under read, so fit a separator upstream to keep dryness close to 1.0.",
        "Size for the real flow, not the line: oversizing can cut a 30:1 meter down to 8:1 in practice.",
    ]),
    p("Good <strong>steam flow measurement</strong> needs a meter from our " + link("/flowmeters", "flowmeters") + " range plus a reliable density value, and density is where most errors start."),
    h2("density", "Steam Flow Measurement Starts With Density"),
    p("A vortex meter measures velocity only. Its output is the same for 3 bar g steam, 17 bar g steam or water at the same velocity, as " + ext("https://spiraxsarco.com/learn-about-steam/flowmetering/instrumentation", "this steam flowmetering guide") + " points out. An orifice meter depends on the square root of density, so it is less sensitive but still affected."),
    h3("Saturated steam"),
    p("Pressure and temperature are tied together, so measuring one gives density through a steam table. Below about 6 bar g, density changes a lot for a small change in pressure."),
    h3("Superheated steam"),
    p("Pressure and temperature are independent, so the flow computer needs both, as these " + ext("https://19january2017snapshot.epa.gov/sites/production/files/2015-07/documents/steam_flow_measurement.pdf", "steam flow measurement slides") + " put it."),
    h2("meters", "Meter Options for Steam Flow Measurement"),
    rows([
        ("Vortex", "No impulse lines and no moving parts. Suits saturated and superheated steam, but needs straight pipe, loses performance at very low flow and dislikes heavy vibration. Our " + link("/vortex-flow-meter-working-principle", "vortex flow meter guide") + " explains the principle."),
        ("Differential pressure", "Orifice plates with a DP transmitter are common for utility metering. They add permanent pressure loss, need impulse lines and offer lower turndown. See " + link("/orifice-plate-flow-measurement-basics", "orifice plate basics") + "."),
        ("Multivariable vortex or DP", "Pressure and temperature are measured inside the meter, so density compensation is automatic. Suggested for boiler efficiency work."),
        ("Coriolis", "Measures mass directly with little dependence on compensation. Suggested for high accuracy mass flow; our " + link("/coriolis-mass-flow-meter-explained", "Coriolis guide") + " covers sizes and limits."),
        ("Thermal mass", "Not generally preferred for high temperature steam."),
    ]),
    p("The vortex, DP, multivariable and Coriolis suggestions come from a " + ext("https://americas.fujielectric.com/choosing-the-right-flowmeter-for-steam-applications/", "steam flowmeter selection article") + "."),
    h2("errors", "What Missing Compensation Costs"),
    table(["Situation", "Meter", "Error"], [
        ["Specified at 5 bar g, running at 4.2 bar g, no compensation", "Vortex", "Over reads by 14.42%"],
        ["Same pressure change, no compensation", "Orifice plate", "Registers 106.96 kg for every 100 kg (about 7% high)"],
        ["Calibrated for dryness 1.0, steam at 0.95", "Orifice plate", "Under reads by 2.46%"],
        ["Pressure input only, 220 °C actual vs 184 °C saturation at 10 bar g", "DP meter", "Over reads by 5%"],
    ]),
    p("All four cases are worked in the steam flowmetering guide. Its conclusion: there is little point buying a ±2% meter if pressure swings alone can cause ±10% errors."),
    h3("Wet steam and the vortex meter"),
    p("Vortex meters are less affected by dryness than DP meters, but droplets striking the bluff body still cause errors that cannot be quantified. Vortex meters also tend to run at higher velocities, where droplets erode the internals."),
    dyk("A vortex meter's error from uncompensated pressure change is roughly double that of an orifice plate, because the orifice reads the square root of density while the vortex ignores density entirely."),
    h2("loop", "A Compensated Steam Metering Loop"),
    svg(_SVG, "Steam line with a separator and trap, a straight run, a vortex or DP flow element, and pressure and temperature sensors feeding a flow computer that uses steam tables to output mass flow and heat energy.", 340),
    p("The flow computer takes the flow signal plus a " + link("/pressure-transmitters", "pressure transmitter") + " and, for superheat, a temperature input, then calculates mass flow. Many units also report heat energy in kW."),
    p("The calculation can live in a dedicated flow computer, a PLC, a DCS or SCADA."),
    p("Built in compensation works the same way: one vortex design places a Pt1000 RTD in the shedder bar for saturated steam."),
    h2("turndown", "Turndown on a Real Line"),
    p("A typical 3 inch vortex meter on 100 psig saturated steam covers 420 to 12,700 lb/hr, or 10 to 300 ft/s. That is a 30:1 turndown on paper."),
    h3("Effective turndown"),
    p("If the plant design maximum is only 80 ft/s, the usable range is 10 to 80 ft/s, an effective turndown of 8:1. Low flows in summer may fall below the 10 ft/s cutoff and read zero."),
    h3("Downsizing"),
    p("A 2 inch meter has 1/2.25 of the flow area, so the same flow runs 2.25 times faster, at about 180 ft/s, and effective turndown rises to 18:1. Check that the smaller meter does not add too much pressure drop."),
    p("The " + ext("https://zentacalculator.com/engineering/turndown-ratio/", "turndown ratio calculator") + " runs this comparison for any range."),
    h2("install", "Installation Checks"),
    p("The selection article names three common installation mistakes in steam flow measurement: too little straight pipe, poor condensate management and ignoring pressure and temperature compensation."),
    checklist([
        ("Dry the steam", "Fit a separator and trap upstream so the meter sees dryness close to its calibrated value of 1."),
        ("Straight pipe", "Control valves, inflowing tees and bends out of plane disturb the profile most; outflowing tees, reducers and single bends disturb it less. Flow conditioners can shorten the run. Our guide to " + link("/straight-pipe-run-requirements-for-flow-meters", "straight pipe runs") + " gives lengths by meter type."),
        ("Impulse lines", "DP meters need impulse lines, and droplets in them can freeze and plug. Heat tracing helps but is not always reliable, as an " + ext("https://www.isa.org/web/acom/article/vortex-meters-for-steam-measurement", "article on vortex meters for steam") + " notes."),
        ("Retrofits", "A flanged full bore meter needs a shutdown; an " + link("/insertion-vs-inline-flow-meters", "insertion meter") + " can be hot tapped."),
        ("Compensation inputs", "Match the inputs to the steam: one sensor for saturated, two for superheated."),
        ("Maintenance", "Ask whether the meter has moving parts that need periodic service, and whether its analog transducers can drift over time."),
    ]),
    p("If readings still disagree with the boiler house, our article on " + link("/blog/flow-meter-incorrect-readings-causes-fixes", "flow meter reading errors") + " lists common causes. The " + ext("https://zentacalculator.com/engineering/dp-flow-square-root/", "DP flow square root calculator") + " converts a DP signal to flow, and these " + ext("https://www.instrumentationblog.in/category/process-instrumentation/flow-measurement/", "flow measurement tutorials") + " cover each principle."),
    h2("faq", "Frequently Asked Questions"),
    faq([
        ("Can I meter steam with a meter calibrated on water?", "Vortex meters can be, because their output depends on velocity rather than density. The flow computer still needs pressure or temperature to convert volume into mass."),
        ("Why not run superheated steam to heating users?", "Superheated steam has a lower heat transfer coefficient, so it is not well suited to heating or sterilizing. It must also stay above saturation, since droplets wear machinery."),
        ("How is overall steam energy accuracy worked out?", "It combines the uncertainty of the flow, temperature and pressure sensors with the calculation uncertainty. Check whether each figure is quoted as percent of reading or percent of scale."),
        ("What temperatures will the meter see?", "Steam systems routinely run above 120 °C, and some processes run well above 260 °C, so check the meter body and electronics ratings."),
    ]),
]
