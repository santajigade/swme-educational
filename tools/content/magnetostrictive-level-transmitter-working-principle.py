META = {
    "category": "level-measurement-guides",
    "title": "Magnetostrictive Level Transmitter Working Principle",
    "keyword": "magnetostrictive level transmitter",
    "subtitle": "How a current pulse, a magnetic float and a torsional wave give level to the millimetre, how two floats measure interface, a worked timing example, published specifications and the faults that cause bad readings",
    "meta_title": "Magnetostrictive Level Transmitter Working Principle",
    "meta_description": "How a magnetostrictive level transmitter works: Wiedemann effect, time of flight, interface floats, a timing example, specs, dead zones and troubleshooting.",
    "summary": "The physics behind magnetostrictive level measurement, how to read the timing, what the floats need for interface, and the faults that show up in the field.",
    "card_title": "Magnetostrictive Level Transmitters",
    "author": "SWME Technical Staff",
    "published": "2026-12-07",
    "status": "published",
    "sort_order": 15,
    "thumbnail": "thumbnail.webp",
    "infographic": {
        "layout": "levels",
        "title": "What a Two Float Probe Measures",
        "alt": "Infographic of a two float magnetostrictive probe from head to tank bottom: a dead zone of about 76 mm under the head, the product float giving total level, the interface float giving the oil and water boundary, and an inactive zone at the bottom handled with an offset",
        "top_label": "Head",
        "bottom_label": "Tank bottom",
        "levels": [
            ["Dead zone under the head", "About 76 mm (3 in) where no reading is possible.", 0.94],
            ["Product float: total level", "Float lighter than the top liquid rides on the surface.", 0.68],
            ["Interface float", "Sinks in oil, floats on water. About 0.92 SG for oil over water.", 0.38],
            ["Inactive zone at the bottom", "Not measurable. Handled with a level offset.", 0.06],
        ],
    },
}

_C = "#0c8599"
_T = "#0a5f6d"


def _t(x, y, s, size=13, w="600", fill=_T, anchor="start"):
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{size}" font-weight="{w}" fill="{fill}">{s}</text>'


def _probe():
    o = [arrow_defs(_C), '<defs><marker id="ahr" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#c92a2a"/></marker></defs>']
    # tank
    o.append('<rect x="250" y="70" width="300" height="400" fill="none" stroke="#868e96" stroke-width="2"/>')
    o.append('<rect x="252" y="210" width="296" height="258" fill="#fff3bf" opacity="0.8"/>')
    o.append('<rect x="252" y="350" width="296" height="118" fill="#d0ebff"/>')
    o.append(_t(540, 240, "Oil", 13, "600", "#8a6d00", "end"))
    o.append(_t(540, 380, "Water", 13, "600", "#1864ab", "end"))
    # head
    o.append(f'<rect x="355" y="10" width="90" height="50" rx="6" fill="{_C}"/>')
    o.append(_t(400, 32, "Electronics", 12, "700", "#fff", "middle"))
    o.append(_t(400, 48, "and pickup", 12, "700", "#fff", "middle"))
    o.append('<rect x="380" y="60" width="40" height="12" fill="#495057"/>')
    # tube
    o.append('<rect x="392" y="72" width="16" height="390" fill="#e9ecef" stroke="#495057" stroke-width="1.5"/>')
    o.append('<line x1="400" y1="74" x2="400" y2="452" stroke="#c92a2a" stroke-width="2"/>')
    o.append('<rect x="390" y="452" width="20" height="10" fill="#495057"/>')
    # floats
    for y, lab in ((200, "Product float"), (340, "Interface float")):
        o.append(f'<rect x="362" y="{y}" width="76" height="24" rx="10" fill="#fab005" stroke="#5c4800" stroke-width="1.5"/>')
        o.append(f'<rect x="384" y="{y + 6}" width="32" height="12" fill="#495057"/>')
        o.append(_t(452, y + 17, lab, 12, "700", "#343a40"))
    # dead zone
    o.append('<line x1="425" y1="74" x2="425" y2="104" stroke="#868e96" stroke-width="1.5"/>')
    o.append(_t(432, 94, "Dead zone", 11, "600", "#868e96"))
    # left labels
    o.append(f'<line x1="240" y1="140" x2="392" y2="140" stroke="#adb5bd" stroke-width="1"/>')
    o.append(_t(235, 136, "Waveguide wire", 12, "700", "#c92a2a", "end"))
    o.append(_t(235, 152, "inside a sensor tube", 12, "400", "#555", "end"))
    o.append(f'<line x1="240" y1="457" x2="390" y2="457" stroke="#adb5bd" stroke-width="1"/>')
    o.append(_t(235, 461, "Damper stops reflections", 12, "600", "#343a40", "end"))
    # pulses
    o.append(f'<line x1="585" y1="30" x2="585" y2="200" stroke="#c92a2a" stroke-width="2.5" marker-end="url(#ahr)"/>')
    o.append(_t(625, 90, "1. Current pulse", 13, "700", "#c92a2a"))
    o.append(_t(625, 108, "runs down the wire", 12, "400", "#555"))
    o.append(f'<line x1="610" y1="205" x2="610" y2="40" stroke="{_C}" stroke-width="2.5" marker-end="url(#ah)"/>')
    o.append(_t(625, 230, "2. Twist at the float", 13, "700", _T))
    o.append(_t(625, 248, "magnet (Wiedemann", 12, "400", "#555"))
    o.append(_t(625, 266, "effect) travels back up", 12, "400", "#555"))
    o.append(_t(625, 284, "at about 2,850 m/s", 12, "400", "#555"))
    o.append(_t(625, 320, "3. Elapsed time gives", 13, "700", _T))
    o.append(_t(625, 338, "the float distance", 12, "400", "#555"))
    return "".join(o)


BODY = [
    takeaways([
        "A current pulse and the float magnet's field twist the waveguide. The time the twist takes to return gives the float position.",
        "The torsional wave travels at roughly 2,850 m/s, so 1 mm of level is about 0.35 microseconds of time.",
        "Two floats of different density give total level and interface on one probe.",
        "Most bad readings come from a stuck or wrong float, a dead zone or stray magnetism, not the electronics.",
    ]),
    p("A <strong>magnetostrictive level transmitter</strong> reads the position of a magnetic float on a vertical probe with a timing measurement, which is why it resolves level to a millimetre or less. It suits inventory tanks, LPG and interface duty, and it can clamp to the side of a magnetic level gauge. SWME supplies " + link("/level-transmitters", "level transmitters") + " for these applications."),
    toc([("principle", "How the measurement works"), ("example", "Worked timing example"), ("interface", "Measuring interface with two floats"),
         ("specs", "Published specifications"), ("install", "Installation and dead zones"), ("compare", "Compared with other methods"),
         ("trouble", "Troubleshooting"), ("faq", "FAQ")]),
    h2("principle", "How a Magnetostrictive Level Transmitter Works"),
    p("ABB's white paper on its LMT series dates the technology to the 1970s. The probe holds a ferromagnetic wire called the waveguide. The electronics send a low energy current pulse down the wire at fixed intervals, and the pulse creates a magnetic field around it. A permanent magnet inside the float sets up a second field. Where the two fields meet, the wire twists. This is the Wiedemann effect, and the twist travels back along the wire as a torsional stress wave."),
    p("A pickup in the head converts the returning twist into an electrical pulse. The electronics measure the time between the start pulse and the return pulse, and since the wave speed in the waveguide is precisely known, that time gives the float distance from the head. A damper at the bottom end of the wire absorbs the wave so it does not reflect back and cause a false return. AMETEK says each cycle repeats ten times per second."),
    svg(_probe(), "Magnetostrictive probe with product and interface floats in an oil over water tank", 480),
    p("This " + ext("https://www.instrumentationblog.in/magnetostrictive-level-transmitter-working/", "step by step look at magnetostrictive level transmitter working") + " walks through the same sequence and gives the wave speed as roughly 2,800 m/s, far slower than the electrical pulse."),
    INFOGRAPHIC,
    h2("example", "Worked Timing Example"),
    p("One instrumentation textbook reference gives the torsional wave speed as 2,850 m/s. Take a 6.0 m probe whose float sits 2.0 m below the pickup:"),
    rows([
        ("Return time", "2.0 m ÷ 2,850 m/s = 0.000702 s, or about 702 microseconds."),
        ("Level", "6.0 m probe reference minus 2.0 m to the float = 4.0 m of liquid above the reference point."),
        ("Resolution", "1 mm ÷ 2,850 m/s = about 0.35 microseconds, which is why the timing circuit sets the resolution."),
        ("Output", "On a 0 to 6 m range, 4.0 m gives 4 + 16 × (4.0 ÷ 6.0) = 14.67 mA."),
    ]),
    p("The " + ext("https://zentacalculator.com/engineering/4-20ma-scaling/", "4 to 20 mA scaling calculator") + " checks that output at any level, and the " + ext("https://zentacalculator.com/engineering/vertical-tank-volume/", "vertical tank volume calculator") + " turns the level into stored volume. For irregular tanks, use a strapping table as described in our " + link("/tank-strapping-tables-explained", "tank strapping tables guide") + "."),
    h2("interface", "Measuring Interface with Two Floats"),
    p("A second float on the same probe gives a second return pulse, so one magnetostrictive level transmitter can report total level and the interface between two liquids. The floats work on buoyancy alone. APG notes that float sensors depend on the specific gravity difference between the two liquids and cannot tell liquids apart by any other property. For more on the alternatives, see our " + link("/interface-level-measurement-basics", "interface level measurement basics") + "."),
    rows([
        ("Product float", "Its specific gravity must be lower than that of the top liquid so it rides on the surface. For oil at about 0.7 SG, APG suggests a float below 0.7."),
        ("Interface float", "Heavy enough to sink through the top liquid but float on the bottom one. APG suggests about 0.92 SG for oil over water."),
        ("Minimum difference", "ABB's AT100 manual cites interface designs for specific gravity differences down to 0.04. APG suggests at least 0.05 between the two liquids."),
    ]),
    p("APG also points out that specific gravity changes with temperature, so check the float selection at the hottest and coldest process conditions. Its " + ext("https://apgsensors.com/buoyancy-and-specific-gravity-levels-for-float-transmitters/", "float buoyancy and specific gravity notes") + " show how float choice changes with the liquids involved."),
    dyk("Gustav Wiedemann discovered the twisting effect these probes rely on in 1858. A Machine Design article says the first commercial magnetostrictive position sensors arrived in 1975, built for hydraulic cylinders up to 300 in long."),
    h2("specs", "Published Specifications"),
    p("The figures below come from the makers' own pages and data sheets. Accuracy is often stated as a percentage of full scale or a fixed distance, whichever is greater."),
    table(["Model", "Accuracy", "Probe length", "Temperature"], [
        ["ABB LMT100", "±0.01% FS or 1.27 mm, whichever is greater", "0.3 to 9.14 m rigid; flexible up to 22.86 m", "Process −195.5 to 121.1 °C standard, up to 426.6 °C with options"],
        ["ABB LMT200 (mounts on a magnetic level gauge)", "±0.01% FS or 1.27 mm", "0.3 to 15.24 m", "Process up to 426.6 °C with options"],
        ["Temposonics Level Plus LLE", "Inherent ±0.5 mm, resolution 0.1 mm", "Rigid, 50 to 2,500 mm", "Electronics −40 to +75 °C"],
        ["Temposonics Tank SLAYER", "Inherent ±1 mm", "Flexible, 1,575 to 22,000 mm", "Sensing element −40 to 125 °C"],
        ["Emerson Magtech MLT 350", ".01% FS or 0.020 in, resolution 1 mm", "Up to 30 ft", "Sensor tube −50 to 150 °C"],
    ]),
    p("ABB lists repeatability for the " + ext("https://www.abb.com/global/en/areas/automation/measurement-analytics/instrumentation/level/magnetostrictive-level-transmitters/lmt100", "LMT100 magnetostrictive level transmitter") + " as ±0.005% of full scale or 0.305 mm, whichever is greater. Our " + link("/blog/level-transmitter-calibration-mistakes", "level transmitter calibration mistakes") + " article covers how to check such figures in the field."),
    h2("install", "Installation and Dead Zones"),
    p("Most magnetostrictive level transmitters mount through a top nozzle. Emerson shows a top mount with an elbow for sites with temperature or headroom problems. Neither end of the probe measures:"),
    rows([
        ("Top dead zone", "Emerson fixes a deadband of about 3 in next to the detector in software and says probe length should equal measuring range plus deadbands. The Tank SLAYER brochure lists 76 mm under 7.6 m length, 97 mm from 7.6 to 12.2 m and 120 mm from 12.3 to 20 m."),
        ("Bottom zone", "ABB describes an unmeasurable area at the bottom of the vessel that is handled with a level offset."),
        ("Stilling well", "Emerson's MLT 350 manual says stilling wells are required for transmitters over 10 ft."),
        ("On a level gauge", "ABB's LMT200, the Emerson LTM and AMETEK's Jupiter all mount externally on a magnetic level indicator, using its float instead of their own."),
    ]),
    p("Mounted this way, the transmitter adds a 4 to 20 mA output to a local gauge; see our guide on " + link("/how-a-magnetic-level-gauge-works", "how a magnetic level gauge works") + ". SWME supplies the matching " + link("/level-gauges", "level gauges") + "."),
    h2("compare", "Compared with Radar, Displacer and DP"),
    twocol([
        ("Magnetostrictive", "bi-magnet", [
            "ABB: signal not affected by foam, beam divergence or false echoes",
            "Only moving part is the float",
            "Process Engineering: can need more maintenance where coating builds up",
        ]),
        ("Other methods", "bi-broadcast", [
            "Guided wave radar: measures through most foam, but can struggle with a very thick emulsion",
            "Displacer: total level or interface, with moving parts",
            "DP and displacer: shift with specific gravity changes",
        ]),
    ]),
    p("AMETEK describes a refinery where a dielectric based device showed up to a 20% mismatch in interface level when salt changed the liquid's dielectric. The site moved to a float based magnetostrictive design. Compare the options in our " + link("/guided-wave-radar-level-measurement", "guided wave radar") + " and " + link("/displacer-level-transmitter-working-principle", "displacer level transmitter") + " guides."),
    h2("trouble", "Troubleshooting Common Faults"),
    mistakes([
        ("Stuck float.", "Emerson notes the transmitter keeps reporting the float position even if the float is stuck. Clean it, or fit a float with a wider inside diameter. APG warns against floats in sticky media where thick buildup is certain."),
        ("Reading jumps to end of range.", "The float has probably entered a dead zone. Emerson says readings may be erratic or go to fail mode there."),
        ("Steady negative error.", "A float that has taken in liquid sinks lower and reads low."),
        ("Erratic output after maintenance.", "Residual magnetism, for example from a magnetized tool, can disturb the return signal. ABB clears it by sliding a magnet along the tube; Emerson warns never to pull a magnet away at right angles to the tube."),
        ("Wrong float for the liquid.", "ABB's checklist starts with confirming the float suits the process specific gravity."),
    ]),
    h2("faq", "Frequently Asked Questions"),
    faq([
        ("How accurate is a magnetostrictive level transmitter?", "Published figures include ±0.01% of full scale or 1.27 mm (ABB LMT100) and an inherent ±0.5 mm (Temposonics LLE). Installed accuracy also depends on the float and on tank movement."),
        ("Can it measure interface?", "Yes, with a second float whose specific gravity sits between the two liquids. ABB cites differences down to 0.04; APG suggests at least 0.05."),
        ("Does foam affect the reading?", "ABB says foam does not affect the signal because the float rides in the liquid. Heavy buildup on the probe can stop the float, though."),
    ]),
]
