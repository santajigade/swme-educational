META = {
    "category": "pressure-measurement-guides",
    "title": "Protecting Instruments from Overpressure and Water Hammer",
    "keyword": "overpressure protection",
    "subtitle": "Why gauges and transmitters fail from spikes and surges, how big a water hammer spike gets, and which snubbers, restrictors, protectors and seals stop the damage",
    "meta_title": "Overpressure Protection for Gauges and Transmitters",
    "meta_description": "Overpressure protection for pressure gauges and transmitters: EN 837 and ASME B40.100 limits, water hammer sums, snubbers, restrictors and protectors.",
    "summary": "How overpressure and water hammer damage pressure gauges and transmitters, how large a surge can be, and which accessories protect the instrument.",
    "card_title": "Overpressure and Water Hammer Protection",
    "author": "SWME Technical Staff",
    "published": "2026-11-30",
    "status": "published",
    "sort_order": 10,
    "thumbnail": "thumbnail.webp",
    "infographic": {
        "layout": "grid",
        "title": "Four Ways to Protect a Pressure Instrument",
        "alt": "Infographic of four overpressure protection methods: correct range, snubber or restrictor, overpressure protector and liquid filling or diaphragm seal",
        "steps": [
            ["Correct range", "Run between 25 and 75% of scale, or up to 50% with pulsation (ASME B40.100)."],
            ["Snubber or restrictor", "A porous disc, piston or small orifice slows the pressure rise reaching the element."],
            ["Overpressure protector", "A spring loaded valve closes at a set pressure and reopens as pressure falls."],
            ["Liquid fill or seal", "Filling damps pointer swing; a diaphragm seal isolates and damps the gauge."],
        ],
    },
}

_C = "#5f3dc4"
_T = "#3b2a8c"


def _t(x, y, s, size=13, w="700", fill=_T, anchor="middle"):
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{size}" font-weight="{w}" fill="{fill}">{s}</text>'


def _dial(cx, cy, r):
    import math
    ticks = ""
    for k in range(11):
        a = math.radians(225 - k * 27)
        x1, y1 = cx + (r - 4) * math.cos(a), cy - (r - 4) * math.sin(a)
        x2, y2 = cx + (r - 10) * math.cos(a), cy - (r - 10) * math.sin(a)
        ticks += f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="#495057" stroke-width="1.5"/>'
    a = math.radians(225 - 4 * 27)
    nx, ny = cx + (r - 12) * math.cos(a), cy - (r - 12) * math.sin(a)
    return (f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#fff" stroke="#495057" stroke-width="3"/>' + ticks
            + f'<line x1="{cx}" y1="{cy}" x2="{nx:.1f}" y2="{ny:.1f}" stroke="#c92a2a" stroke-width="3"/>'
            + f'<circle cx="{cx}" cy="{cy}" r="4" fill="#495057"/>')


_diag = (
    '<defs><marker id="wa" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto">'
    '<path d="M0,0 L10,5 L0,10 z" fill="#c92a2a"/></marker></defs>'
    # main pipe
    + '<rect x="30" y="300" width="740" height="34" fill="#e9ecef" stroke="#495057" stroke-width="2"/>'
    + _t(90, 360, "Flow", 13, "700", "#1864ab")
    + '<line x1="60" y1="317" x2="130" y2="317" stroke="#1864ab" stroke-width="3" marker-end="url(#wa)"/>'
    # fast closing valve at right
    + '<polygon points="660,292 660,342 700,317" fill="#ffe8cc" stroke="#d9480f" stroke-width="2"/>'
    + '<polygon points="740,292 740,342 700,317" fill="#ffe8cc" stroke="#d9480f" stroke-width="2"/>'
    + '<line x1="700" y1="317" x2="700" y2="270" stroke="#d9480f" stroke-width="3"/>'
    + '<rect x="680" y="258" width="40" height="12" fill="#d9480f"/>'
    + _t(700, 245, "Valve closes fast", 13, "700", "#d9480f")
    # pressure wave travelling back
    + '<path d="M520,317 q12,-14 24,0 q12,14 24,0 q12,-14 24,0" fill="none" stroke="#c92a2a" stroke-width="3"/>'
    + '<line x1="510" y1="370" x2="420" y2="370" stroke="#c92a2a" stroke-width="2.5" marker-end="url(#wa)"/>'
    + _t(560, 392, "Pressure wave travels back at about 1,400 m/s in steel pipe", 12, "400", "#c92a2a")
    # instrument tapping
    + '<line x1="260" y1="300" x2="260" y2="268" stroke="#495057" stroke-width="5"/>'
    # root valve
    + '<polygon points="248,268 272,268 260,250" fill="#e5dbff" stroke="#5f3dc4" stroke-width="2"/>'
    + '<polygon points="248,232 272,232 260,250" fill="#e5dbff" stroke="#5f3dc4" stroke-width="2"/>'
    + _t(290, 255, "1  Root or gauge valve", 12, "700", _T, "start")
    + '<line x1="260" y1="232" x2="260" y2="212" stroke="#495057" stroke-width="5"/>'
    # snubber
    + '<rect x="244" y="182" width="32" height="30" rx="4" fill="#f3f0ff" stroke="#5f3dc4" stroke-width="2"/>'
    + '<line x1="250" y1="197" x2="270" y2="197" stroke="#5f3dc4" stroke-width="2" stroke-dasharray="3,2"/>'
    + _t(290, 202, "2  Snubber or restrictor", 12, "700", _T, "start")
    + '<line x1="260" y1="182" x2="260" y2="164" stroke="#495057" stroke-width="5"/>'
    # protector
    + '<rect x="240" y="128" width="40" height="36" rx="5" fill="#f3f0ff" stroke="#5f3dc4" stroke-width="2"/>'
    + '<path d="M248,156 l6,-6 l6,6 l6,-6 l6,6" fill="none" stroke="#5f3dc4" stroke-width="2"/>'
    + _t(290, 145, "3  Overpressure protector", 12, "700", _T, "start")
    + _t(290, 161, "closes at the set pressure", 12, "400", "#555", "start")
    + '<line x1="260" y1="128" x2="260" y2="112" stroke="#495057" stroke-width="5"/>'
    # gauge
    + _dial(260, 72, 40)
    + _t(320, 62, "4  Gauge, liquid filled,", 12, "700", _T, "start")
    + _t(320, 78, "range about 2 x operating pressure", 12, "400", "#555", "start")
    + _t(110, 200, "Instrument", 13, "700", _T) + _t(110, 216, "hookup", 13, "700", _T)
)

BODY = [
    takeaways([
        "Gauges that are not full scale loadable should not run permanently above 75% of full scale (EN 837). ASME B40.100 favours 25 to 75% of scale, and no more than 50% with pulsation.",
        "A sudden stop of water at 2 m/s in steel pipe can add about 28 bar, by the Joukowsky equation, far beyond the 130 to 150% of range most gauges tolerate.",
        "Snubbers and restrictors slow the pressure rise. An overpressure protector closes at a set pressure. Liquid filling and diaphragm seals damp what is left.",
        "Fix the cause where you can: slower valve closing and surge devices on the pipe protect every instrument at once.",
    ]),
    p("<strong>Overpressure protection</strong> keeps a gauge, switch or transmitter alive when the line sees more pressure than the instrument was built for, whether that is a steady overload, a pump pulsation or a water hammer spike. SWME supplies " + link("/pressure-gauges", "pressure gauges") + ", " + link("/pressure-transmitters", "pressure transmitters") + " and the " + link("/gauge-accessories", "gauge accessories") + " that protect them, including snubbers and gauge valves."),
    toc([("ratings", "Overload ratings"), ("causes", "What causes overpressure"), ("hammer", "Water hammer in numbers"),
         ("devices", "Overpressure protection devices"), ("transmitters", "Transmitters and switches"), ("pipe", "Treating the cause"),
         ("damage", "Signs of damage"), ("mistakes", "Common mistakes"), ("faq", "FAQ")]),
    h2("ratings", "Overload Ratings for Gauges and Sensors"),
    p("WIKA's summary of " + ext("https://blog.wika.com/en/knowhow/overload-safety-of-bourdon-tube-pressure-gauges/", "overload safety for Bourdon tube gauges under EN 837") + " splits gauges into two kinds. Gauges that are not full scale loadable should not be operated permanently above 75% of the full scale value. Full scale loadable gauges carry a black triangle at the end of the scale and usually have stainless steel Bourdon tubes. EN 837 checks both with these tests:"),
    table(["EN 837 test", "Not full scale loadable", "Full scale loadable"], [
        ["12 hour load", "1 x full scale", "1.3 x full scale"],
        ["15 minute overload", "1.1 to 1.25 x full scale", "1.1 to 1.25 x full scale"],
        ["Strength and leak test, 24 hours", "1.5 to 2.5 x full scale, must stay leak tight", "1.5 to 2.5 x full scale, must stay leak tight"],
    ]),
    p("Ashcroft's advice on " + ext("https://blog.ashcroft.com/select-pressure-gauge-range", "choosing a pressure gauge range") + " quotes ASME B40.100: operating pressure should sit between 25% and 75% of scale, which makes the range about twice the operating pressure. With pulsation, the maximum operating pressure should be no more than 50% of full scale. Gauges can generally handle 130% to 150% of range. Our guide on " + link("/how-to-select-a-pressure-gauge", "how to select a pressure gauge") + " covers range selection in more detail."),
    p("Transmitter datasheets give the measuring range, the overpressure limit and the burst pressure. SensorsOne's example is a 7 barg transmitter rated 4 times range for overpressure, which is 28 barg, and 10 times for burst, which is 70 barg."),
    h2("causes", "What Causes Overpressure"),
    p("WIKA's note on " + ext("https://blog.wika.com/us/products/pressure-products/avoid-damage-pressure-sensors-overload-spikes/", "pressure spikes that damage sensors") + " says over 50% of field failures involve pressure well above the safe limit, and that a sensor can be damaged even when it is not powered. It lists water hammer from fast closing valves, pump cavitation, overpressure testing during installation, a shut off system heating up, and a low pressure sensor fitted on the high pressure side. KSB adds pump trips from a power failure and starting or stopping one pump while others run."),
    dyk("AIChE warns that liquid blocked in with no gas space or relief device can rupture equipment as it warms. Endress+Hauser notes that heat can also expand the fill fluid inside a transmitter."),
    h2("hammer", "Water Hammer in Numbers"),
    p("When a valve closes or a pump trips, the moving liquid stops and a pressure wave runs back up the line. KSB's " + ext("https://ksb.com/resource/blob/568360/b03ed4dd6aa0139a876090d66fe3b9f2/water-hammer-data.pdf", "water hammer data sheet") + " gives the wave speed a as about 1,400 m/s in steel pipe and about 300 m/s in ductile plastic pipe. Gas lowers it sharply: 1% gas takes it from 1,250 m/s to 240 m/s. The reflection time is 2L/a, where L is the pipe length. If the valve closes in less than that time, the Joukowsky equation applies: ΔP = ρ x a x Δv."),
    svg(_diag, "A fast closing valve sends a pressure wave back up the line. The instrument hookup shown has a root valve, a snubber, an overpressure protector and a liquid filled gauge", 410),
    h3("Worked example"),
    p("Water (ρ = 1,000 kg/m³) flowing at 2 m/s in steel pipe stops suddenly. With a = 1,400 m/s, ΔP = 1,000 x 1,400 x 2 = 2,800,000 Pa, or 28 bar. On a 200 m line, 2L/a is about 0.29 s, so a faster closure gives the full rise. Now take a 0 to 10 bar gauge on a line that runs at 6 bar. The spike can take it to about 34 bar, more than twice the 15 bar that 150% of range allows."),
    p("Closing time matters a great deal. The Engineering ToolBox " + ext("https://www.engineeringtoolbox.com/water-hammer-d_966.html", "water hammer formula") + " gives 420 psi (29 bar) for a 100 ft pipe stopping from 6 ft/s with a valve that closes in 0.1 s, and 42 psi (2.9 bar) when it closes in 1 s. The calculator below gives the surge pressure and the critical closure time from the pipe length, wave speed and velocity change."),
    '<div class="my-4"><iframe src="https://zentacalculator.com/embed/engineering/water-hammer/" title="Water Hammer Calculator (Joukowsky Equation)" width="100%" height="640" loading="lazy" style="border:1px solid #e2e5ee;border-radius:12px;max-width:720px;"></iframe>'
    '<p>' + ext_nf("https://zentacalculator.com/engineering/water-hammer/", "Water Hammer Calculator (Joukowsky Equation)") + ' by ' + ext_nf("https://zentacalculator.com/", "Zenta Calculator") + '</p></div>',
    h2("devices", "Overpressure Protection Devices"),
    p("Overpressure protection devices fit between the root valve and the instrument, as in the diagram."),
    INFOGRAPHIC,
    table(["Device", "How it works", "Best use"], [
        ["Porous disc snubber", "A metal mesh disc slows the pressure rise", "Steady damping on clean fluids; can clog and is flushed with solvent"],
        ["Piston snubber", "A free piston closes against the orifice for milliseconds during a spike", "Spikes; often self cleaning, damping tuned by changing the piston"],
        ["Adjustable snubber or needle valve", "A choke throttles the flow to the gauge", "Tunable damping; a needle valve is a temporary fix, not a lasting one"],
        ["Restrictor, 0.3 mm orifice", "A small bore in the pressure port", "Extreme pulsation, per " + ext("https://www.swagelok.com/en/blog/gauge-failure-modes", "notes on gauge failure modes")],
        ["Overpressure protector", "A spring holds a piston valve open; it closes at the set pressure", "Sudden overloads; not for control duties"],
        ["Liquid filling", "Glycerine or silicone oil damps the movement", "Vibration and pulsation"],
        ["Diaphragm seal", "Separates the gauge from the medium", "Isolation plus damping"],
    ]),
    p("WIKA's data for its 910.13 overpressure protector says it reopens when pressure falls about 25% below the closing pressure. It is rated for nominal pressure up to 600 bar. The pressure limiting valve in Ashcroft's list of " + ext("https://blog.ashcroft.com/instrument-killers", "common instrument killers") + " shuts off at full scale and resets once pressure falls below it."),
    p("On liquid filling, WIKA says an unfilled gauge at resonance can swing its pointer more than 180°. The case is filled only 80 to 90% to leave room for expansion. Our guide on " + link("/pressure-gauge-snubbers-siphons-and-gauge-valves", "snubbers, siphons and gauge valves") + " explains each accessory in more depth, and " + link("/diaphragm-seals-explained", "diaphragm seals explained") + " covers seal and fill choices. SWME also supplies " + link("/diaphragm-seals", "diaphragm seals") + " for these duties."),
    twocol([
        ("Slows the spike", "bi-hourglass-split", ["Snubber or restrictor", "Liquid filling"]),
        ("Blocks the spike", "bi-shield-check", ["Overpressure protector or pressure limiting valve", "Diaphragm seal"]),
    ]),
    h2("transmitters", "Transmitters and Switches"),
    p("Endress+Hauser's paper " + ext("https://us.endress.com/_storage/asset/7823063/storage/master/file/47932546/download/WP01114P24EN01.19-Never%20Underestimate%20Overpressure.pdf", "Never Underestimate Overpressure") + " says ceramic sensors tolerate up to 3 times the overpressure of oil filled sensors. It also calls opening a manifold's equalising valve before both process valves are fully closed and seated a common mistake. More " + ext("https://www.instrumentationblog.in/category/process-instrumentation/pressure-measurement/", "pressure measurement articles") + " cover transmitter hookups and manifolds."),
    h2("pipe", "Treating the Cause on the Pipe"),
    p("Accessories give overpressure protection at one point. KSB lists measures that cut the surge itself: air vessels, flywheels, surge tanks, air valves, and controlled valve closing or damped check valves. The Engineering ToolBox also advises opening and closing valves slowly and using soft starters on pumps. Hydrostatic tests are a planned overload, so overpressure protection there means isolating or removing instruments rated below the test pressure. The " + ext("https://zentacalculator.com/engineering/hydrostatic-test-pressure/", "hydrostatic test pressure calculator") + " works out the test pressure, including the extra head at the lowest point, so you can see which instruments need isolating."),
    h2("damage", "Signs of Overpressure Damage"),
    p("WIKA's list of " + ext("https://blog.wika.com/us/knowhow/8-common-reasons-for-pressure-gauge-failure/", "common reasons for pressure gauge failure") + " links each symptom to a cause:"),
    rows([
        ("Pointer buried against the stop pin", "Overpressure, or a dislodged stop pin"),
        ("Pointer bent like a fishtail or fish hook", "Pressure spikes; a nicked or broken pointer and a broken stop pin point the same way"),
        ("Split Bourdon tube", "Severe overload; the gauge can release the medium"),
        ("Transmitter zero shift", "Endress+Hauser says it usually needs re zeroing, sometimes bench recalibration and in the worst cases a new sensor"),
    ], "What the instrument tells you"),
    h2("mistakes", "Common Mistakes to Avoid"),
    mistakes([
        ("Sizing the range to the operating pressure.", "Aim for about twice the operating pressure, and keep pulsating service under 50% of scale."),
        ("Relying on a needle valve alone.", "It works as a temporary choke but is not a lasting fix for pulsation."),
        ("Leaving instruments in line during a hydrostatic test.", "Overpressure testing during installation is one of the causes WIKA lists."),
    ]),
    h2("faq", "Frequently Asked Questions"),
    faq([
        ("How much overpressure can a pressure gauge take?", "Ashcroft says gauges can generally handle 130% to 150% of range. EN 837 tests full scale loadable gauges at 1.3 times full scale for 12 hours. Above that, add an overpressure protector."),
        ("How big is a water hammer spike?", "By the Joukowsky equation, water stopping from 2 m/s in steel pipe with a wave speed of 1,400 m/s adds about 28 bar, if the valve closes faster than 2L/a."),
        ("Is a snubber enough for overpressure protection?", "A snubber slows the rise and damps pulsation but does not block a sustained overload. For that, use an overpressure protector or a higher range."),
    ]),
]
