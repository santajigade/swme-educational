META = {
    "category": "pressure-measurement-guides",
    "title": "3 Valve vs 5 Valve Instrument Manifolds Explained",
    "keyword": "5 valve manifold",
    "subtitle": "What each block, equalising and vent valve does on a differential pressure transmitter, how a 3 valve and a 5 valve manifold differ, the valve sequence for commissioning, zero checks and removal, and when a 2 valve manifold is the better choice",
    "meta_title": "3 Valve vs 5 Valve Manifolds Explained",
    "meta_description": "3 valve vs 5 valve manifolds for DP transmitters: what each valve does, the safe operating sequence, zero checks, ratings, mounting styles and selection.",
    "summary": "What the block, equalising and vent valves do, how 3 valve and 5 valve manifolds compare, the order to open and close them, and how to choose between 2, 3 and 5 valves.",
    "card_title": "3 Valve vs 5 Valve Manifolds",
    "author": "SWME Technical Staff",
    "published": "2026-12-12",
    "status": "published",
    "sort_order": 18,
    "thumbnail": "thumbnail.webp",
}

_C = "#5f3dc4"
_T = "#3b2a8c"


def _v(x, y, label, col, horiz=True):
    """Valve symbol (bow tie) centred at x, y."""
    if horiz:
        d = f"M{x-14},{y-10} L{x+14},{y+10} L{x+14},{y-10} L{x-14},{y+10} Z"
    else:
        d = f"M{x-10},{y-14} L{x+10},{y+14} L{x-10},{y+14} L{x+10},{y-14} Z"
    out = f'<path d="{d}" fill="{col}" stroke="#343a40" stroke-width="1.5"/>'
    if label:
        out += f'<text x="{x}" y="{y + 28}" text-anchor="middle" font-size="12" font-weight="700" fill="#343a40">{label}</text>'
    return out


def _panel(x0, title, five):
    blue, green, red = "#a5d8ff", "#b2f2bb", "#ffc9c9"
    o = [f'<text x="{x0 + 180}" y="26" text-anchor="middle" font-size="15" font-weight="700" fill="{_T}">{title}</text>']
    # process lines entering from bottom
    for xx, lab in ((x0 + 70, "HP process"), (x0 + 290, "LP process")):
        o.append(f'<line x1="{xx}" y1="330" x2="{xx}" y2="80" stroke="#495057" stroke-width="4"/>')
        o.append(f'<text x="{xx}" y="350" text-anchor="middle" font-size="12" fill="#495057">{lab}</text>')
    # transmitter at top
    o.append(f'<rect x="{x0 + 40}" y="44" width="280" height="36" rx="8" fill="#f3f0ff" stroke="{_C}" stroke-width="2"/>')
    o.append(f'<text x="{x0 + 180}" y="67" text-anchor="middle" font-size="13" font-weight="700" fill="{_T}">DP transmitter (H side | L side)</text>')
    # block valves
    o.append(_v(x0 + 70, 250, "", blue, horiz=False))
    o.append(_v(x0 + 290, 250, "", blue, horiz=False))
    o.append(f'<text x="{x0 + 58}" y="254" text-anchor="end" font-size="12" font-weight="700" fill="#343a40">Block H</text>')
    o.append(f'<text x="{x0 + 302}" y="254" font-size="12" font-weight="700" fill="#343a40">Block L</text>')
    # equaliser line at y=160
    o.append(f'<line x1="{x0 + 70}" y1="160" x2="{x0 + 290}" y2="160" stroke="#495057" stroke-width="3"/>')
    if not five:
        o.append(_v(x0 + 180, 160, "Equaliser", green))
    else:
        o.append(_v(x0 + 125, 160, "Equaliser 1", green))
        o.append(_v(x0 + 235, 160, "Equaliser 2", green))
        o.append(f'<line x1="{x0 + 180}" y1="160" x2="{x0 + 180}" y2="230" stroke="#495057" stroke-width="3"/>')
        o.append(_v(x0 + 180, 230, "", red, horiz=False))
        o.append(f'<text x="{x0 + 180}" y="268" text-anchor="middle" font-size="12" font-weight="700" fill="#343a40">Vent or test port</text>')
    o.append(f'<circle cx="{x0 + 70}" cy="160" r="4" fill="#495057"/><circle cx="{x0 + 290}" cy="160" r="4" fill="#495057"/>')
    return "".join(o)


def _diagram():
    o = [_panel(20, "3 valve manifold", False), _panel(420, "5 valve manifold (gas pattern)", True)]
    o.append('<line x1="400" y1="10" x2="400" y2="360" stroke="#dee2e6" stroke-width="2"/>')
    return "".join(o)


BODY = [
    takeaways([
        "A 3 valve manifold has two block valves and one equalising valve; a 5 valve manifold adds venting, either one vent per side or two equalisers with a vent between them.",
        "The equalising valve protects the sensor from one sided overpressure during start up, shutdown and calibration.",
        "Never leave an equaliser open while both block valves are open: process flows straight through the manifold.",
        "Use a 2 valve block and bleed manifold, not a 3 or 5 valve one, when a DP transmitter is used for gauge pressure.",
    ]),
    p("A differential pressure transmitter sits between two impulse lines, and the manifold decides what pressure each side of the sensor sees. "
      "Choosing a 3 valve or a <strong>5 valve manifold</strong> comes down to how you vent, test and calibrate in place.",
      "We supply both types under " + link("/manifolds-fittings", "manifolds and fittings") + ", matched to our "
      + link("/differential-pressure-transmitters", "differential pressure transmitters") + "."),
    h2("valves", "What Each Valve Does"),
    p("Emerson's overview of " + ext("https://www.emerson.com/en-us/automation/measurement-instrumentation/pressure-measurement/about-rosemount-instrument-manifolds", "instrument manifolds")
      + " sorts the valves by job. Isolation valves shut the process off from the transmitter. Equalise valves balance the high and low sides during a zero trim or calibration, and vent valves bleed fluid or air, or take a calibration device."),
    h3("3 valve manifold"),
    p("WIKA describes its " + ext("https://www.wika.com/en-nl/iv3_iv5.WIKA", "IV3 and IV5 valve manifolds") + " in these terms: the IV3 has two shut off valves and one equalising valve, which lets the plus and minus sides balance \"to avoid one sided overpressure during commissioning and operation\". "
      "In normal running the block valves are open and the equaliser is closed."),
    h3("5 valve manifold"),
    p("There are two common layouts. The WIKA IV5 adds one vent valve per pressure side, so either side can be vented on its own."),
    p(
      "WIKA's gas metering pattern uses two equalising valves, two shut off valves and one vent valve.",
      "Emerson's natural gas option uses a wide 5 valve pattern with soft seated valves for custody transfer."),
    svg(_diagram(), "Left: 3 valve manifold with two block valves and one equaliser. Right: 5 valve gas pattern with two equalisers and a vent or test port between them. Blue = block, green = equalise, red = vent.", 370,
        "Schematic of a 3 valve manifold and a 5 valve manifold under a DP transmitter, showing high and low side block valves, equalising valves and the central vent"),
    h2("compare", "3 Valve and 5 Valve Manifolds Side by Side"),
    table(["Feature", "3 valve", "5 valve"],
          [["Valves", "2 block, 1 equalise", "2 block, 1 equalise, 2 vent (IV5); or 2 block, 2 equalise, 1 vent (gas pattern)"],
           ["Venting trapped pressure", "Through the transmitter drain or vent screws", "Through the manifold vent, which can be piped to a safe location"],
           ["Test connection", "Not built in", "Vent port takes a hand pump and test gauge"],
           ["Duty named by makers", "General DP service on liquids and gases", "Natural gas metering and custody transfer (WIKA, Emerson)"],
           ["Centre distance (WIKA)", "54 mm or 37 mm", "54 mm or 37 mm"]]),
    p("Yokogawa builds its " + ext("https://yokogawa.com/us/solutions/products-platforms/field-instruments/pressure-transmitters/pressure-accessories/instrument-manifolds/3-valve5-valve-manifold", "3 valve and 5 valve manifolds")
      + " for IEC 61518 traditional mount transmitters, with 1/2 inch NPT female, flanged or flange to flange connections and 1/4 inch NPT vents. "
      "It rates the standard needle valve at 10,000 psi with PTFE packing and 7,252 psi with graphite packing. All non wetted parts are 316 stainless steel."),
    h2("sequence", "The Valve Sequence That Protects the Sensor"),
    p("The rule behind every sequence is that full process pressure never reaches only one side of the capsule. "
      "The order below for putting a transmitter into service follows the " + ext("https://instrumentationtools.com/3-valve-manifold-operation", "3 valve manifold operating steps") + " published for field technicians."),
    checklist([
        ("Start closed", "Check that both block valves and the equaliser are closed."),
        ("Equalise", "Open the equaliser."),
        ("High side", "Open the high pressure block valve slowly and check both sides for leaks. Both sides now see the same pressure."),
        ("Lock in", "Close the equaliser."),
        ("Low side", "Open the low pressure block valve. The transmitter now reads the true differential. Bleed trapped air from the body if needed."),
    ]),
    p("Sources disagree on which block valve to close first when you take the transmitter out. One closes the low side first; the "
      + ext("https://control.com/education/textbook-redirect/pressure-sensor-accessories", "manifold section of this instrumentation textbook") + " closes the high side first, then opens the equaliser, closes the low side and bleeds last.",
      "Both keep the equaliser shut while the two block valves are open, and that is the step that matters."),
    h2("zero", "Zero Checks and Calibration in Place"),
    p("For a zero check on a 3 valve manifold, close the low side block valve, open the equaliser slowly and read the output, which should be zero. Close the equaliser and reopen the low side block."),
    p("On a 5 valve gas pattern the sequence is longer: close the low side block, open the high side equaliser first, then the low side equaliser, and read zero. Close them in reverse order and reopen the low side block.",
      "To apply a test pressure, connect a hand pump and test gauge to the vent port. Our guide to " + link("/how-to-calibrate-a-pressure-transmitter", "calibrating a pressure transmitter") + " covers the as found and as left checks."),
    dyk("The textbook author describes live steam flowing through an equaliser left open with both blocks open. It overheated the valve until it seized open, and the flow could only be stopped by shutting a gate valve on the impulse line."),
    h2("choose", "Choosing Between a 2, 3 and 5 Valve Manifold"),
    rows([
        ("2 valve, block and bleed", "For gauge pressure transmitters. Yokogawa advises it when a DP transmitter is used as a gauge unit with the low port open to atmosphere, because an open equaliser on a 3 or 5 valve manifold would vent process fluid to air."),
        ("3 valve", "The usual choice for DP flow and " + link("/dp-level-measurement-in-closed-tanks", "DP level in closed tanks") + ", where venting through the transmitter body is acceptable."),
        ("5 valve manifold", "Gas metering, custody transfer and loops you calibrate often, where you want a vent you can pipe away and a test port without breaking connections."),
        ("Coplanar or conventional", "Emerson says coplanar manifolds have fewer leak points; conventional types add a flange that adapts the transmitter to the process connection."),
    ]),
    p("For the leg pressures you will see in level service, the " + ext("https://zentacalculator.com/engineering/dp-level-range/", "DP level range calculator") + " gives the lower and upper range values to set. "
      "Our post on " + link("/blog/manifolds-and-fittings-in-uae", "manifolds and fittings in the UAE") + " lists the brands we stock, and the "
      + ext("https://www.instrumentationblog.in/category/process-instrumentation/pressure-measurement/", "pressure measurement articles") + " cover impulse line layout in more depth."),
    h2("faq", "Frequently Asked Questions"),
    faq([
        ("Can I fit a 5 valve manifold to any DP transmitter?", "Only if the connection matches. WIKA makes manifolds with 54 mm and 37 mm centre distances, and Yokogawa designs its range for IEC 61518 traditional mount transmitters. Check the transmitter flange before ordering."),
        ("Does a 5 valve manifold give double block and bleed?", "Not by itself. Each side still has one block valve between process and transmitter. Where a second isolation is required, add root valves on the impulse lines; our guide on " + link("/double-block-and-bleed-vs-double-isolation-and-bleed", "double block and bleed") + " explains the terms."),
        ("Which packing should I choose?", "Yokogawa rates PTFE packing at 10,000 psi and graphite at 7,252 psi. Ashcroft says graphite is for higher temperature duty."),
    ]),
]
