META = {
    "category": "flow-measurement-guides",
    "title": "Target Flow Meter Working Principle",
    "keyword": "target flow meter",
    "subtitle": "How a drag disc in the pipe turns flow into a force, the equation that converts force back to flow, what the square law does to turndown, the fluids it suits and how to install and check one",
    "meta_title": "Target Flow Meter Working Principle and Sizing",
    "meta_description": "Target flow meter working principle: drag force equation, a worked example, why the square law limits turndown to about 15:1, suitable fluids and installation.",
    "summary": "How a target (drag force) flow meter works, the force to flow equation with a worked example, the effect of the square law and density on accuracy, where it fits and how to install it.",
    "card_title": "How a Target Flow Meter Works",
    "author": "SWME Technical Staff",
    "published": "2026-12-15",
    "status": "published",
    "sort_order": 20,
    "thumbnail": "thumbnail.webp",
}

_C = "#1971c2"
_TX = "#14508a"
_SVG = (
    '<defs><marker id="ta" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">'
    '<path d="M0,0 L10,5 L0,10 z" fill="#495057"/></marker>'
    '<marker id="tf" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto">'
    f'<path d="M0,0 L10,5 L0,10 z" fill="{_C}"/></marker></defs>'
    # pipe walls
    '<rect x="40" y="170" width="720" height="14" fill="#adb5bd"/>'
    '<rect x="40" y="330" width="720" height="14" fill="#adb5bd"/>'
    '<rect x="40" y="184" width="720" height="146" fill="#e7f5ff"/>'
    # flow arrows
    f'<line x1="60" y1="215" x2="200" y2="215" stroke="{_C}" stroke-width="3" marker-end="url(#tf)"/>'
    f'<line x1="60" y1="257" x2="200" y2="257" stroke="{_C}" stroke-width="3" marker-end="url(#tf)"/>'
    f'<line x1="60" y1="299" x2="200" y2="299" stroke="{_C}" stroke-width="3" marker-end="url(#tf)"/>'
    f'<text x="130" y="205" text-anchor="middle" font-size="14" font-weight="600" fill="{_TX}">Flow</text>'
    # annulus flow around disc
    f'<path d="M 230 205 C 300 196, 340 192, 380 194" fill="none" stroke="{_C}" stroke-width="2" stroke-dasharray="5 4" marker-end="url(#tf)"/>'
    f'<path d="M 230 309 C 300 318, 340 322, 380 320" fill="none" stroke="{_C}" stroke-width="2" stroke-dasharray="5 4" marker-end="url(#tf)"/>'
    # disc
    '<rect x="392" y="217" width="12" height="80" rx="2" fill="#495057"/>'
    # rod and seal
    '<rect x="394" y="100" width="8" height="117" fill="#868e96"/>'
    '<rect x="374" y="156" width="48" height="14" fill="#495057"/>'
    # transmitter head
    '<rect x="350" y="40" width="96" height="60" rx="8" fill="#fff" stroke="#495057" stroke-width="2"/>'
    f'<text x="398" y="66" text-anchor="middle" font-size="12" font-weight="600" fill="{_TX}">Transmitter</text>'
    '<text x="398" y="84" text-anchor="middle" font-size="12" fill="#495057">√ extraction</text>'
    # strain gauges
    '<rect x="388" y="118" width="6" height="22" fill="#e67700"/>'
    '<rect x="402" y="118" width="6" height="22" fill="#e67700"/>'
    '<line x1="410" y1="129" x2="470" y2="129" stroke="#868e96" stroke-width="1.2"/>'
    '<text x="476" y="126" font-size="13" fill="#212529">Strain gauges on the</text>'
    '<text x="476" y="142" font-size="13" fill="#212529">beam, front and back</text>'
    # force arrow
    '<line x1="330" y1="257" x2="386" y2="257" stroke="#c92a2a" stroke-width="3" marker-end="url(#ta)"/>'
    '<text x="300" y="250" font-size="15" font-weight="700" fill="#c92a2a">F</text>'
    # wake
    '<path d="M 410 230 C 440 240, 450 275, 410 285" fill="none" stroke="#868e96" stroke-width="1.5" stroke-dasharray="3 3"/>'
    '<text x="430" y="318" font-size="13" fill="#495057">Low pressure wake</text>'
    # labels
    '<line x1="520" y1="217" x2="520" y2="297" stroke="#495057" stroke-width="1.2" marker-start="url(#ta)" marker-end="url(#ta)"/>'
    '<line x1="404" y1="217" x2="528" y2="217" stroke="#adb5bd" stroke-width="1" stroke-dasharray="3 3"/>'
    '<line x1="404" y1="297" x2="528" y2="297" stroke="#adb5bd" stroke-width="1" stroke-dasharray="3 3"/>'
    '<text x="530" y="262" font-size="13" fill="#495057">d (disc)</text>'
    '<line x1="700" y1="186" x2="700" y2="328" stroke="#495057" stroke-width="1.2" marker-start="url(#ta)" marker-end="url(#ta)"/>'
    '<text x="710" y="262" font-size="13" fill="#495057">D</text>'
    '<text x="400" y="378" text-anchor="middle" font-size="13" fill="#495057">High pressure on the upstream face, fast low pressure flow through the annulus</text>'
)

BODY = [
    takeaways([
        "A target flow meter measures the drag force on a disc in the pipe: F = Cd × A × ρ × v² ÷ 2, so velocity follows the square root of force.",
        "The square law limits range. At 10% flow the disc sees only 1% of full scale force, which is why typical turndown is 10:1 to 15:1.",
        "Accuracy of about 1% of rate over 15:1 is quoted by one maker, with 10 D of straight pipe upstream and 5 D downstream.",
        "It suits dirty liquids, light slurries, viscous fluids and steam, where pressure taps or moving parts give trouble. Density must be known or compensated.",
    ]),
    p("A <strong>target flow meter</strong>, also called a drag force or drag disc meter, has no rotor and no impulse lines. A flat disc sits in the middle of the pipe and the flowing fluid pushes on it. Our range of " + link("/flowmeters", "flowmeters") + " covers this and the other principles you might compare it with."),
    h2("how", "How Does a Target Flow Meter Work?"),
    svg(_SVG, "A target flow meter: the disc of diameter d sits concentrically in a pipe of bore D. Drag pushes it downstream, the rod bends slightly and strain gauges on the beam turn that bending into a signal.", 400),
    p("The ISA handbook chapter on " + ext("https://www.globalspec.com/reference/10750/179909/chapter-16-target-flowmeters", "target flowmeters") + " describes the flow field. The upstream face sees high pressure, the annulus around the disc carries fast, low pressure fluid, and a low pressure wake forms behind it."),
    p("In turbulent flow most of the force comes from this pressure difference. Friction drag on the disc matters mainly when the meter runs in laminar flow."),
    h3("Sensing the force"),
    p("The disc is mounted on a rod that acts as a cantilever beam. One design described in the " + ext("https://www.instrumentationblog.in/target-flow-meter-working-principle/", "target flow meter working principle guide") + " uses four strain gauges, two on the leading side and two on the trailing side. Wired as a full bridge they double sensitivity and cancel temperature drift."),
    h2("square", "Why Does the Square Law Matter?"),
    p("Rearranging the drag equation gives v = √(2F ÷ (Cd × A × ρ)). Halve the flow and the force drops to a quarter, which squeezes the low end of the range."),
    table(["Flow, % of full scale", "Force on the disc, % of full scale"],
          [["100", "100"],
           ["50", "25"],
           ["25", "6.25"],
           ["10", "1.0"],
           ["6.7 (15:1 turndown)", "0.44"]]),
    p("The same square root appears in orifice plates, which our " + link("/orifice-plate-flow-measurement-basics", "orifice plate guide") + " explains. The " + ext("https://zentacalculator.com/engineering/dp-flow-square-root/", "DP flow square root calculator") + " shows the same curve if you enter a signal and see what flow it represents."),
    p("eFunda lists turndown at 15:1, and the guide above puts standard designs at 10:1 to 15:1. The " + ext("https://zentacalculator.com/engineering/turndown-ratio/", "turndown ratio calculator") + " works out the lowest flow you can measure for a given maximum."),
    h2("example", "Worked Example: From Force to Flow"),
    p("Take water at 1,000 kg/m³ in a 100 mm line with a 60 mm disc, Cd = 1.2 and a measured force of 20 N. These figures come from the example in the working principle guide linked above."),
    rows([
        ("Disc area", "A = π × 0.03² = 0.002827 m²."),
        ("Velocity", "v = √(2 × 20 ÷ (1.2 × 0.002827 × 1000)) = √(40 ÷ 3.393) = 3.43 m/s."),
        ("Flow", "Pipe area 0.007854 m², so Q = 3.43 × 0.007854 × 3600 = 97.1 m³/h."),
        ("Half the force", "At 10 N the flow falls only to about 71% of that, because √0.5 = 0.707."),
        ("Wrong density", "Our own check: if the liquid is really 850 kg/m³ but the transmitter assumes 1,000, the true flow is √(1000 ÷ 850) = 1.085 times the indicated value, so the meter reads 7.8% low."),
    ]),
    p("The " + ext("https://zentacalculator.com/engineering/pipe-flow-velocity/", "pipe flow velocity calculator") + " converts between velocity and volume flow for other line sizes, and the " + ext("https://zentacalculator.com/engineering/reynolds-number/", "Reynolds number calculator") + " tells you whether the flow is turbulent at your minimum rate."),
    h2("fit", "Which Fluids Suit a Target Flow Meter?"),
    p("The ISA chapter lists liquids, gases, vapours, dirty fluids, light slurries and high viscosity fluids, particularly where pressure taps or moving parts are a problem. Process temperatures run from cryogenic to low temperature steam."),
    twocol([
        ("Where it works well", "bi-check-circle", [
            "Saturated steam, where condensate does not jam the element",
            "Crude, heavy oil and wastewater",
            "Abrasive, contaminated or corrosive flows, according to eFunda",
            "One maker's range runs from minus 196 °C to 450 °C and up to 42 MPa",
        ]),
        ("Where it struggles", "bi-exclamation-triangle", [
            "Wide flow ranges, because of the square law",
            "Fluids whose density changes without compensation",
            "Very abrasive slurry, which can erode the disc edge",
            "Lines that cannot afford the permanent pressure drop from the disc and rod",
        ]),
    ]),
    p("eFunda gives inline sizes of 15 to 150 mm and insertion models from 100 to 1,500 mm. With a sphere instead of a disc and a suitable gauge layout, its " + ext("https://www.efunda.com/designstandards/sensors/flowmeters/flowmeter_tar.cfm", "target flowmeter page") + " says the meter can measure flow in more than one direction."),
    h2("install", "How Should You Install and Check It?"),
    checklist([
        ("Straight run", "Allow 10 D of straight pipe upstream and 5 D downstream, the figure one maker quotes. Keep the meter away from the outlet of control valves, pumps and headers, and follow the maker's table for other fittings. Our " + link("/straight-pipe-run-requirements-for-flow-meters", "straight pipe run guide") + " explains why."),
        ("Factory calibration", "Cd depends on the disc to pipe diameter ratio and on Reynolds number, so makers calibrate each meter on a flow rig."),
        ("Field checks", "Check zero and span of the bridge electronics. Some designs allow a dry check by hanging known weights on the beam."),
        ("Density", "Enter the operating density, or compensate for it, before you trust the reading."),
        ("Erosion", "In abrasive service, inspect the disc edge, since wear changes the drag coefficient."),
    ]),
    p("If the reading still looks wrong, our " + link("/blog/flow-meter-incorrect-readings-causes-fixes", "guide to incorrect flow meter readings") + " covers the usual causes, and " + link("/types-of-flow-meters", "types of flow meters") + " compares the alternatives."),
    h2("faq", "Frequently Asked Questions"),
    faq([
        ("Is a target flow meter the same as a paddle flow switch?", "No. A paddle switch only changes a contact at a set flow, while a target flow meter measures the force continuously and outputs a flow signal. Our guide to " + link("/flow-switches-explained", "flow switches") + " covers the switch version."),
        ("Why is the target meter less common than it used to be?", "eFunda notes that it is less popular than it was, without giving a reason. The drawbacks it and others list are the ones above: limited turndown from the square law and a permanent pressure drop."),
        ("Does the meter wear out from constant bending?", "One maker reports life tests to 20,000,000 cycles, according to the working principle guide."),
        ("What output does it give?", "The transmitter applies square root extraction and gives a 4 to 20 mA flow signal. See our " + link("/flow-transmitters", "flow transmitters") + " for the electronics side."),
    ]),
]
