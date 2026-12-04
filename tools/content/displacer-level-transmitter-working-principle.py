META = {
    "category": "level-measurement-guides",
    "title": "Displacer Level Transmitter Working Principle: Buoyancy, Torque Tubes and Calibration",
    "keyword": "displacer level transmitter",
    "subtitle": "How Archimedes' principle turns liquid level into a force, torque tube and range spring designs, a worked buoyancy example, interface service, calibration and the faults that cause drift",
    "meta_title": "Displacer Level Transmitter Working Principle",
    "meta_description": "How a displacer level transmitter works: buoyancy, torque tube vs range spring, worked example, interface level, specific gravity effects and calibration.",
    "summary": "How a displacer hung in a cage turns liquid level into a buoyant force, how torque tube and spring designs measure it, and how to calibrate and troubleshoot one.",
    "card_title": "Displacer Level Transmitter Working Principle",
    "author": "SWME Technical Staff",
    "published": "2026-12-04",
    "status": "published",
    "sort_order": 13,
    "thumbnail": "thumbnail.webp",
    "infographic": {
        "layout": "grid",
        "title": "What a Displacer Level Transmitter Measures",
        "alt": "Infographic grid with four cards: buoyant force equals the weight of displaced liquid, the displacer never floats, the force depends on specific gravity, and a torque tube or spring turns force into a 4 to 20 mA signal",
        "steps": [
            ["Buoyant force", "Equal to the weight of the liquid the displacer pushes aside."],
            ["It never floats", "Apparent weight is lowest when fully covered, the 100% point."],
            ["Density matters", "The force is directly proportional to the liquid's density."],
            ["Force to signal", "A torque tube or a range spring turns the force into 4 to 20 mA."],
        ],
    },
}

_C = "#0c8599"
_T = "#0a5f6d"


def _t(x, y, s, size=13, w="700", fill=_T, anchor="start"):
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{size}" font-weight="{w}" fill="{fill}">{s}</text>'


def _valve(cx, cy, vertical=False):
    if vertical:
        return (f'<path d="M{cx - 9},{cy - 9} L{cx + 9},{cy - 9} L{cx - 9},{cy + 9} L{cx + 9},{cy + 9} z" '
                f'fill="#fff" stroke="#495057" stroke-width="2"/>')
    return (f'<path d="M{cx - 9},{cy - 9} L{cx + 9},{cy + 9} L{cx + 9},{cy - 9} L{cx - 9},{cy + 9} z" '
            f'fill="#fff" stroke="#495057" stroke-width="2"/>')


_LV = 205  # liquid level y

_diag = (
    '<defs><marker id="dpu" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto">'
    '<path d="M0,0 L10,5 L0,10 z" fill="#1971c2"/></marker>'
    '<marker id="dpd" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto">'
    '<path d="M0,0 L10,5 L0,10 z" fill="#c92a2a"/></marker></defs>'
    # vessel
    + '<rect x="40" y="40" width="190" height="340" rx="24" fill="#fff" stroke="#495057" stroke-width="3"/>'
    + f'<path d="M42,{_LV} L228,{_LV} L228,356 Q228,378 206,378 L64,378 Q42,378 42,356 z" fill="#d3f0f4"/>'
    + _t(135, 70, "Vessel", 14, "700", "#495057", "middle")
    # nozzles and block valves
    + '<rect x="230" y="84" width="200" height="14" fill="#e9ecef" stroke="#495057" stroke-width="2"/>'
    + '<rect x="230" y="322" width="200" height="14" fill="#d3f0f4" stroke="#495057" stroke-width="2"/>'
    + _valve(300, 91) + _valve(300, 329)
    + _t(330, 80, "Upper nozzle", 12, "600", "#495057")
    + _t(330, 356, "Lower nozzle", 12, "600", "#495057")
    + _t(300, 120, "Block valve", 11, "400", "#555", "middle")
    # cage
    + '<rect x="430" y="60" width="80" height="320" fill="#fff" stroke="#495057" stroke-width="3"/>'
    + f'<rect x="432" y="{_LV}" width="76" height="{378 - _LV}" fill="#d3f0f4"/>'
    + '<rect x="420" y="52" width="100" height="10" fill="#868e96"/>'
    + '<line x1="470" y1="380" x2="470" y2="398" stroke="#495057" stroke-width="3"/>'
    + _valve(470, 404, True)
    + _t(490, 409, "Drain", 12, "600", "#495057")
    # level line
    + f'<line x1="42" y1="{_LV}" x2="560" y2="{_LV}" stroke="{_C}" stroke-width="2" stroke-dasharray="7,5"/>'
    + _t(60, _LV - 8, "Liquid level", 12, "700", _T)
    # displacer and hanger
    + '<line x1="470" y1="30" x2="470" y2="105" stroke="#343a40" stroke-width="3"/>'
    + '<rect x="455" y="105" width="30" height="210" rx="10" fill="#adb5bd" stroke="#343a40" stroke-width="2"/>'
    # torque tube and head
    + '<line x1="470" y1="30" x2="560" y2="30" stroke="#343a40" stroke-width="3"/>'
    + '<circle cx="560" cy="30" r="7" fill="#fff" stroke="#343a40" stroke-width="2.5"/>'
    + '<rect x="575" y="10" width="200" height="64" rx="8" fill="#e8f7f9" stroke="#0c8599" stroke-width="2.5"/>'
    + _t(675, 34, "Torque tube and", 13, "700", _T, "middle")
    + _t(675, 54, "transmitter: 4 to 20 mA", 13, "700", _T, "middle")
    + _t(515, 22, "Torque arm", 11, "400", "#555", "middle")
    # forces
    + '<line x1="545" y1="290" x2="545" y2="225" stroke="#1971c2" stroke-width="3" marker-end="url(#dpu)"/>'
    + _t(560, 245, "Buoyant force F", 13, "700", "#1971c2")
    + _t(560, 263, "F = weight of liquid displaced", 12, "400", "#1971c2")
    + '<line x1="545" y1="140" x2="545" y2="190" stroke="#c92a2a" stroke-width="3" marker-end="url(#dpd)"/>'
    + _t(560, 155, "Displacer weight W", 13, "700", "#c92a2a")
    + _t(560, 173, "(constant)", 12, "400", "#c92a2a")
    + _t(560, 320, "Torque tube sees W minus F:", 12, "700", "#343a40")
    + _t(560, 338, "rising level, smaller net load", 12, "400", "#343a40")
    + _t(345, 260, "Displacer", 12, "700", "#343a40", "middle")
    + '<line x1="385" y1="256" x2="452" y2="256" stroke="#343a40" stroke-width="1.2"/>'
)

BODY = [
    takeaways([
        "A displacer is heavier than the liquid and never floats. The transmitter measures how much lighter it gets as the level rises.",
        "Buoyant force equals the weight of liquid displaced, so the reading depends directly on the liquid's density.",
        "Torque tube designs (Fisher 249, Masoneilan 12400) and range spring designs (Magnetrol E3) measure the same force in different ways.",
        "You can calibrate wet, with test fluid, or dry, with weights that simulate the buoyant force.",
    ]),
    p("A <strong>displacer level transmitter</strong> weighs a long cylinder hung in the liquid. As the level rises, the cylinder displaces more liquid, gets lighter by the weight of that liquid, and the change becomes a 4 to 20 mA signal. SWME supplies " + link("/level-transmitters", "level transmitters") + " for caged and tank top installations."),
    toc([("principle", "Working principle"), ("designs", "Torque tube and range spring designs"), ("example", "A worked buoyancy example"),
         ("interface", "Interface level and density"), ("specs", "Typical specifications"), ("install", "Installation"),
         ("calibration", "Calibration"), ("trouble", "Troubleshooting"), ("gwr", "Replacing displacers with guided wave radar"),
         ("mistakes", "Common mistakes"), ("faq", "FAQ")]),
    h2("principle", "How a Displacer Level Transmitter Works"),
    p("The control.com " + ext("https://control.com/textbook/continuous-level-measurement/displacement/", "textbook chapter on displacement level") + " puts it simply: buoyant force always equals the weight of the fluid volume displaced. For a cylinder of radius r, F = γπr²l, where γ is the liquid's weight density and l is the submerged length. The displacer is heavier than the liquid, so it hangs from the instrument instead of floating, and its apparent weight is lowest, the 100% point, when it is fully covered."),
    p("ABB adds that the displacer has to span the whole range, from the lowest to the highest level you want to measure. Our guide to " + link("/point-level-vs-continuous-level-measurement", "point level vs continuous level measurement") + " shows where this sits among other continuous methods."),
    INFOGRAPHIC,
    svg(_diag, "Caged displacer level transmitter: the cage connects to the vessel through upper and lower nozzles, the level in the cage follows the vessel, and the torque tube measures displacer weight minus buoyant force", 420),
    h2("designs", "Torque Tube and Range Spring Designs"),
    p("In the Fisher 249 the displacer hangs from a knife edge bearing on a torque arm. When buoyancy changes, the arm rotates and twists the torque tube in proportion,. The inside of the tube is at atmospheric pressure, so there is no packing and no packing friction. The Masoneilan 12400 also uses a torque tube; its torque rod turns magnets, and a non contact sensor converts the motion into 4 to 20 mA with HART."),
    p("The Magnetrol E3 Modulevel takes another route. The displacer hangs from a range spring, the spring moves the core of an LVDT, and the electronics turn the core position into 4 to 20 mA. An enclosing tube keeps the LVDT out of the process."),
    h2("example", "A Worked Buoyancy Example"),
    p("The control.com chapter works through a displacer 3 in in diameter and 24 in long, in a liquid weighing 57.3 lb/ft³ (0.0332 lb/in³). The volume is π × 1.5² × 24 = 169.6 in³, so the buoyant force when fully covered is 169.6 × 0.0332 = 5.63 lb. Because the displacer is a straight cylinder, the force rises in proportion to level, so at half level it is about 2.82 lb. That 5.63 lb is also the number a dry calibration uses: pulling up on the displacer with 5.63 lb simulates a full vessel."),
    p("The " + ext("https://zentacalculator.com/engineering/4-20ma-scaling/", "4 to 20 mA scaling calculator") + " gives the current a displacer level transmitter should send at any level in between, handy when you compare the field reading with the control room."),
    h2("interface", "Interface Level and Density Effects"),
    p("Displacers also measure the interface between two liquids. For interface service the displacer must stay fully submerged at all times, and in a cage both nozzles must be covered. The force then depends on how much of the displacer sits in each liquid: F = πr²(γ₁l₁ + γ₂l₂). The control.com interface example uses a displacer 30 in long and 2.75 in in diameter between a light liquid of SG 0.850 and a heavy liquid of SG 1.10:"),
    table(["Interface height on displacer", "Buoyant force", "Point"], [
        ["0 in", "5.47 lb", "LRV"],
        ["7.5 in", "5.87 lb", "25%"],
        ["15 in", "6.27 lb", "50%"],
        ["22.5 in", "6.68 lb", "75%"],
        ["30 in", "7.08 lb", "URV"],
    ]),
    p("The whole span is only about 1.6 lb. Emerson gives 0.05 as the minimum differential SG for the DLC3010. Our " + link("/interface-level-measurement-basics", "interface level measurement guide") + " compares displacers with other interface methods."),
    p("Since buoyant force is directly proportional to density, any change in specific gravity shifts the reading. Chemical Processing explains that a liquid lighter than assumed makes the displacer read low, and a heavier one makes it read high. ABB notes that a temperature change shifts SG and so the reading. The DLC3010 can take a 100 ohm platinum RTD input and use a user SG table to correct for this. Static pressure has a negligible effect, and " + link("/dp-level-measurement-in-closed-tanks", "DP level measurement in closed tanks") + " shares the same density dependence."),
    dyk("At the 2005 BP Texas City refinery disaster, Chemical Processing reports, a displacer was treated as if it were a float. The tower was full, but hotter, less dense liquid made it read under 100%. " + ext("https://chemicalprocessing.com/articles/2015/interpret-level-readings-right", "Reading level instruments correctly") + " walks through the case."),
    h2("specs", "Typical Specifications"),
    table(["Item", "Fisher 249 / DLC3010", "Magnetrol E3", "Masoneilan 12400"], [
        ["Displacer lengths", "14, 32, 48, 60 and 72 in", "Ranges 14 to 120 in", "Ranges 14 to 120 in"],
        ["Pressure", "Cages CL150 to CL2500; 249K/L displacer rated 6,000 psi", "5,100 psig at 100 °F (351 bar)", "Class 150 to 2500"],
        ["Temperature", "N05500 torque tube not recommended above 232 °C (450 °F)", "Up to 454 °C (850 °F), 427 °C (800 °F) on steam", "Minus 210 to +450 °C"],
        ["Performance", "Linearity ±0.25% of span, repeatability ±0.1%", "Level linearity ±0.50%, repeatability ±0.20%", "Accuracy ±0.5%"],
        ["SG range", "Minimum differential SG 0.05", "Spring SG ranges from 0.23", "SG 0.15 to 1.4"],
    ]),
    p("Fisher 249 cages come with NPS 1½ or 2 connections in four styles, from top and bottom to side and side. For other level technologies, see these " + ext("https://www.instrumentationblog.in/category/process-instrumentation/level-measurement/", "level measurement articles") + "."),
    h2("install", "Installation"),
    twocol([
        ("Caged (external chamber)", "bi-box", [
            "Needs two block valves and a drain valve",
            "Can be isolated and serviced while the vessel runs",
            "The level in the cage follows the vessel through both nozzles",
        ]),
        ("Cageless (top mounted in the tank)", "bi-arrow-down-square", [
            "Cannot be serviced without depressurising the vessel",
            "More sensitive to agitation",
            "A stilling well needs vent holes near the top so trapped vapour does not cause a level mismatch",
        ]),
    ]),
    checklist([
        ("Remove the shipping locks", "Emerson's 249 manual asks for this before installation."),
        ("Mount it level", "Magnetrol asks for the E3 to be within 3° of level."),
        ("Clean the cage", "Process residue can stop the displacer moving freely."),
        ("Mind the interface rule", "On top mounted E3 units in interface service, liquid must stay 2 in above the top of the displacer."),
        ("Equalise slowly", "Bring pressure into the cage very slowly when you open the block valves."),
    ]),
    h2("calibration", "Calibration"),
    p("The DLC3010 offers four methods. Min/Max uses the real or a test fluid at the two ends of the range. Two Point uses two levels at least 5% of span apart. The weight method hangs weights between the minimum and maximum buoyancy; the full displacer weight is not a valid point. The 12400 can be calibrated with or without fluid, even one of unknown SG. Our article on " + link("/blog/level-transmitter-calibration-mistakes", "level transmitter calibration mistakes") + " lists the errors that catch technicians out."),
    h2("trouble", "Troubleshooting"),
    rows([
        ("Residue in the cage", "Emerson warns that process residue in the cage can interfere with displacer movement."),
        ("Punctured displacer", "It can fill with process liquid or hold pressure. Signs include an overweight reading or drift."),
        ("Bent torque tube", "A bent or misaligned torque tube gives errors on the DLC3010."),
        ("Ageing torque tube", "A transmitter over 8 years old drifted high because the tube's stiffness had changed; re marking the dry coupling point fixed it."),
        ("Buildup", "Polymer buildup in the vapour space can restrict displacer movement."),
    ], "Faults that show up as drift or a stuck reading"),
    h2("gwr", "Replacing Displacers with Guided Wave Radar"),
    p("Guided wave radar does not depend on density and has no moving parts, and it often fits the existing cage. Emerson's " + ext("https://emerson.com/documents/automation/technical-note-replacing-displacers-guided-wave-radar-rosemount-en-74352.pdf", "technical note on replacing displacers") + " gives the probe length as the displacer length plus 9 in for a Fisher 249, plus 8 in for a Masoneilan, and plus 7.8 to 15 in for a Magnetrol. In its example a 32 in displacer was replaced by a 41 in probe. A standard GWR probe is limited to 150 °C and 40 bar. Our " + link("/guided-wave-radar-level-measurement", "guided wave radar guide") + " covers the technology."),
    h2("mistakes", "Common Mistakes to Avoid"),
    mistakes([
        ("Treating a displacer like a float.", "It reads apparent weight, so a density change reads as a level change."),
        ("Calibrating at one SG and running at another.", "Use the SG at operating temperature, or add SG correction."),
        ("Uncovering a nozzle in interface service.", "The displacer must stay fully submerged in liquid."),
    ]),
    h2("faq", "Frequently Asked Questions"),
    faq([
        ("Does a displacer level transmitter float on the liquid?", "No. It is heavier than the liquid, and the instrument measures how much its apparent weight drops as the level rises."),
        ("Can I calibrate a displacer without filling the cage?", "Yes. Weights that simulate the buoyant force work, as long as the points sit between minimum and maximum buoyancy."),
        ("Why does my displacer read wrong after a change in process temperature?", "Temperature changes the liquid's density, and buoyant force is directly proportional to density."),
    ]),
]
