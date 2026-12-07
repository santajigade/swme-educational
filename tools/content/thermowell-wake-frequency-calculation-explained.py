META = {
    "category": "temperature-measurement-guides",
    "title": "Thermowell Wake Frequency Calculation Explained",
    "keyword": "wake frequency",
    "subtitle": "Why flow makes a thermowell vibrate, the Strouhal formula, the ASME PTC 19.3 TW frequency limits, three worked examples and what to change when a thermowell fails the check",
    "meta_title": "Thermowell Wake Frequency Calculation Explained",
    "meta_description": "Thermowell wake frequency calculation explained: vortex shedding, Strouhal formula, ASME PTC 19.3 TW limits, worked examples and fixes when a thermowell fails.",
    "summary": "How vortex shedding loads a thermowell, how to calculate the shedding frequency, the ASME limits it must meet, and the design changes that fix a failing well.",
    "card_title": "Thermowell Wake Frequency",
    "author": "SWME Technical Staff",
    "published": "2026-12-07",
    "status": "published",
    "sort_order": 15,
    "thumbnail": "thumbnail.webp",
    "infographic": {
        "layout": "steps",
        "title": "Running a Wake Frequency Check",
        "alt": "Infographic in four steps: collect process and thermowell data, calculate the shedding frequency with fs = St × V ÷ B, compare it with the installed natural frequency, then complete the stress and pressure checks",
        "steps": [
            ["Collect the data", "Velocity, density, viscosity, pressure, temperature, material and the well's length, root, tip and bore."],
            ["Shedding frequency", "fs = St × V ÷ B, with St = 0.22 as a conservative value."],
            ["Frequency limit", "Compare fs and 2fs with the installed natural frequency fnc."],
            ["Stress and pressure", "Dynamic stress, static stress and pressure rating must also pass."],
        ],
    },
}

_C = "#d9480f"
_T = "#a33608"


def _t(x, y, s, size=13, w="600", fill="#343a40", anchor="start"):
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{size}" font-weight="{w}" fill="{fill}">{s}</text>'


def _well():
    o = [arrow_defs(_C)]
    # pipe
    o.append('<rect x="40" y="110" width="720" height="230" fill="#e7f5ff" stroke="#868e96" stroke-width="2"/>')
    o.append('<rect x="40" y="96" width="720" height="14" fill="#adb5bd"/>')
    o.append('<rect x="40" y="340" width="720" height="14" fill="#adb5bd"/>')
    # flow arrows
    for y in (150, 225, 300):
        o.append(f'<line x1="60" y1="{y}" x2="140" y2="{y}" stroke="#1864ab" stroke-width="2.5" marker-end="url(#ah)"/>')
    o.append(_t(60, 135, "Flow, velocity V", 13, "700", "#1864ab"))
    # flange / nozzle
    o.append('<rect x="210" y="40" width="80" height="20" fill="#495057"/>')
    o.append('<rect x="225" y="60" width="50" height="36" fill="#868e96"/>')
    # tapered well: root A at y=96, tip B at y=270
    o.append('<polygon points="232,96 268,96 262,270 238,270" fill="#ced4da" stroke="#343a40" stroke-width="2"/>')
    o.append('<path d="M238,270 Q250,284 262,270" fill="#ced4da" stroke="#343a40" stroke-width="2"/>')
    o.append('<line x1="250" y1="60" x2="250" y2="262" stroke="#343a40" stroke-width="1" stroke-dasharray="4,3"/>')
    # dims
    o.append('<line x1="200" y1="110" x2="200" y2="276" stroke="#495057" stroke-width="1.2"/>')
    o.append('<line x1="194" y1="110" x2="206" y2="110" stroke="#495057"/><line x1="194" y1="276" x2="206" y2="276" stroke="#495057"/>')
    o.append(_t(190, 200, "L", 15, "700", "#343a40", "end"))
    o.append(_t(218, 82, "A root", 12, "700", "#343a40", "end"))
    o.append(_t(250, 300, "B tip diameter", 12, "700", "#343a40", "middle"))
    # vortex street
    for i, x in enumerate(range(320, 700, 70)):
        y = 200 if i % 2 == 0 else 250
        o.append(f'<ellipse cx="{x}" cy="{y}" rx="22" ry="14" fill="none" stroke="#5c7cfa" stroke-width="2"/>')
        o.append(f'<path d="M{x - 10},{y} a10,7 0 1,1 10,7" fill="none" stroke="#5c7cfa" stroke-width="1.5"/>')
    o.append(_t(500, 160, "Vortices shed alternately from each side", 13, "600", "#364fc7", "middle"))
    o.append(_t(500, 178, "at frequency fs (Von Kármán trail)", 12, "400", "#555", "middle"))
    # motion arrows at tip
    o.append(f'<circle cx="300" cy="318" r="9" fill="#fff" stroke="{_C}" stroke-width="2"/>')
    o.append(f'<line x1="294" y1="312" x2="306" y2="324" stroke="{_C}" stroke-width="2"/><line x1="306" y1="312" x2="294" y2="324" stroke="{_C}" stroke-width="2"/>')
    o.append(f'<line x1="330" y1="318" x2="370" y2="318" stroke="{_C}" stroke-width="2.5" marker-end="url(#ah)"/>')
    o.append(_t(280, 322, "Motion at tip:", 11, "600", _T, "end"))
    o.append(_t(400, 392, "Transverse (lift) vibration at fs: across the flow, into the page", 13, "700", _T, "middle"))
    o.append(_t(400, 412, "In line (drag) vibration at about 2fs: along the flow", 13, "700", _T, "middle"))
    return "".join(o)


_EX = [("ASME steam example", 0.358, 0.358), ("WIKA sample report", 0.16, 0.16), ("Zenta length example", 1.19, 1.19)]


def _ratios():
    o = []
    x0, k, y0 = 230, 360, 50
    for v, lab, col in ((0.4, "0.4", "#2b8a3e"), (0.8, "0.8", "#c92a2a")):
        x = x0 + v * k
        o.append(f'<line x1="{x:.0f}" y1="{y0 - 10}" x2="{x:.0f}" y2="{y0 + 140}" stroke="{col}" stroke-width="2" stroke-dasharray="6,4"/>')
        o.append(_t(f"{x:.0f}", y0 - 16, lab + " fnc", 12, "700", col, "middle"))
    for i, (lab, v, _) in enumerate(_EX):
        y = y0 + i * 45
        col = "#c92a2a" if v > 0.8 else _C
        o.append(_t(x0 - 10, y + 20, lab, 13, "600", "#343a40", "end"))
        o.append(f'<rect x="{x0}" y="{y}" width="{v * k:.0f}" height="28" rx="3" fill="{col}"/>')
        if v > 0.3:
            o.append(_t(f"{x0 + v * k - 8:.0f}", y + 20, f"{v}", 13, "700", "#fff", "end"))
        else:
            o.append(_t(f"{x0 + v * k + 8:.0f}", y + 20, f"{v}", 13, "700", "#343a40"))
    o.append(_t(400, y0 + 170, "Ratio of shedding frequency fs to installed natural frequency fnc", 13, "600", "#343a40", "middle"))
    return "".join(o)


BODY = [
    takeaways([
        "Flow past a thermowell sheds vortices that push it back and forth. If the shedding frequency approaches the well's natural frequency, it resonates and can break by fatigue.",
        "Shedding frequency is fs = St × V ÷ B. ASME uses a Strouhal number of 0.22 as a conservative value.",
        "ASME PTC 19.3 TW checks frequency, dynamic stress, static stress and pressure. A thermowell must pass all four.",
        "The usual fix is a shorter insertion length or a thicker shank. Collars are not recommended.",
    ]),
    p("A <strong>wake frequency</strong> calculation tells you whether a thermowell will survive the flow it sits in. It compares the rate at which vortices leave the well with the well's own natural frequency, then checks stresses and pressure. SWME supplies " + link("/thermowells", "thermowells") + " with calculations to ASME PTC 19.3 TW, and our guide on " + link("/what-is-a-thermowell", "what a thermowell is") + " covers the basics."),
    toc([("why", "Why thermowells vibrate"), ("formula", "The wake frequency formula"), ("limits", "ASME PTC 19.3 TW limits"),
         ("examples", "Worked examples"), ("inputs", "Data you need"), ("fixes", "What to change when a well fails"),
         ("mistakes", "Common mistakes"), ("faq", "FAQ")]),
    h2("why", "Why Thermowells Vibrate"),
    p("Emerson's thermowell white paper explains that low pressure vortices form on the downstream side of the well in laminar, turbulent and transitional flow. Ashcroft calls the pattern vortex shedding or a Von Kármán trail. Each vortex pushes the well sideways, so the well feels an alternating lift force across the flow at the shedding frequency fs and a drag force along the flow at about twice that rate."),
    svg(_well(), "Vortex shedding behind a tapered thermowell, with insertion length L, root diameter A and tip diameter B", 430),
    p("The danger is resonance. When the forcing frequency matches the installed natural frequency of the well, small forces build into large deflections and fatigue cracks at the root. Emerson gives a typical shedding range of 50 to 1,500 Hz."),
    h2("formula", "The Wake Frequency Formula"),
    p("ASME's worked example for PTC 19.3 TW writes the shedding rate as:"),
    rows([
        ("Formula", "fs = St × V ÷ B"),
        ("St", "Strouhal number. ASME's example uses 0.22. The 1974 code fixed it at 0.22; Emerson says the newer code lets designers conservatively approximate it as 0.22."),
        ("V", "Fluid velocity past the well, at the highest flow the plant will see."),
        ("B", "Tip diameter of the thermowell, in the same length unit as V."),
    ]),
    p("Shedding frequency rises in step with velocity and falls as the tip gets thicker. The " + ext("https://zentacalculator.com/engineering/vortex-shedding-frequency/", "vortex shedding frequency calculator") + " computes fs for any velocity and tip diameter. If you only know the flow rate, the " + ext("https://zentacalculator.com/engineering/pipe-flow-velocity/", "pipe flow velocity calculator") + " gives V, and the " + ext("https://zentacalculator.com/engineering/reynolds-number/", "Reynolds number calculator") + " shows which flow regime you are in."),
    INFOGRAPHIC,
    h2("limits", "ASME PTC 19.3 TW Frequency Limits"),
    p("Emerson's " + ext("https://d1-auth.emerson.com/documents/automation/white-paper-thermowell-calculations-rosemount-en-89838.pdf", "white paper on thermowell calculations") + " lists the four checks a well must pass:"),
    table(["Check", "Requirement"], [
        ["Frequency limit", "The resonant frequency of the thermowell must be sufficiently high."],
        ["Dynamic stress", "Maximum primary dynamic stress must not exceed the allowable fatigue stress."],
        ["Static stress", "Maximum steady state stress must not exceed the allowable stress."],
        ["Hydrostatic pressure", "External pressure must not exceed the pressure rating."],
    ]),
    p("For the frequency check, Emerson summarises the limits against the installed natural frequency fnc:"),
    rows([
        ("Transverse", "fs below 0.8 fnc."),
        ("In line", "2fs below 0.8 fnc."),
        ("Steady state", "fs below 0.4 fnc, or between 0.6 fnc and 0.8 fnc."),
        ("Passing through resonance", "Under the 2016 edition, a well in gas service may pass through the in line resonance, provided the plant does not operate continuously inside it. A Scruton number below 2.5 means there is no intrinsic damping."),
    ]),
    dyk("The current method exists because of a broken thermowell. On 8 December 1995, sodium leaked at Japan's Monju reactor after a thermowell failed by fatigue from flow induced in line vibration, a mode the 1974 code did not cover. ASME PTC 19.3 TW was released in July 2010 to replace it."),
    h2("examples", "Worked Wake Frequency Examples"),
    table(["Case", "Inputs", "fs", "fnc", "fs ÷ fnc", "Result"], [
        ["ASME steam example", "Steam at 235 psig, 450 °F; V = 295 ft/s; B = 1.0 in; L = 4.06 in; A105", "778.8 Hz", "2,176 Hz", "0.358", "Passes the strictest limit, 0.4 fnc"],
        ["WIKA sample report", "300 °C, 10 bar g, 4 m/s, 316L, 250 mm insertion", "46 Hz", "289 Hz", "0.16", "Passes; Scruton number 2.89"],
        ["Zenta calculator example", "25 m/s, 19 mm tip, St = 0.2, 250 mm well", "263 Hz", "221 Hz", "1.19", "Fails; about 205 mm length suggested"],
    ]),
    p("You can check the ASME figure by hand: 0.22 × (295 × 12 in/s) ÷ 1.0 in = 778.8 Hz. The WIKA case works backwards the same way: 46 Hz at 4 m/s with St = 0.22 implies a tip of about 19 mm. The full " + ext("https://Asme.org/wwwasmeorg/media/ResourceFiles/AboutASME/PTC-19-3-TW-Example_Problem.pdf", "ASME thermowell example problem") + " also works through the stress checks."),
    svg(_ratios(), "Frequency ratio fs ÷ fnc for the three examples against the 0.4 and 0.8 limits", 260),
    h2("inputs", "Data You Need for the Calculation"),
    p("Yokogawa notes that shedding frequency depends on well diameter, velocity, density and Reynolds number, while natural frequency depends on the size, shape and material of the well. WIKA's calculator asks for:"),
    twocol([
        ("Process data", "bi-water", [
            "Maximum velocity",
            "Density and viscosity",
            "Operating pressure and temperature",
        ]),
        ("Thermowell data", "bi-rulers", [
            "Insertion length, root and tip diameters, bore",
            "Material",
            "Mounting, since support stiffness changes fnc",
        ]),
    ]),
    p("WIKA offers a free " + ext("https://www.wika.com/en-us/software_thermowell.WIKA", "online thermowell calculator") + " for single wells to the 2016 edition."),
    h2("fixes", "What to Change When a Thermowell Fails"),
    checklist([
        ("Shorten the insertion length", "Ashcroft calls this the most typical fix. ABB notes a sensor within the middle third of the pipe has no expected accuracy penalty."),
        ("Thicken the shank or change material", "A larger root or tip, or a stronger material, raises natural frequency or stress margin."),
        ("Change the style or location", "Emerson suggests a different thermowell style, or installing at an angle or in an elbow."),
        ("Avoid velocity collars", "TW 2010 says support collars are not generally recommended, and Emerson says a machined collar leaves a small gap."),
        ("Consider a vortex suppressing design", "WIKA claims its ScrutonWell cuts oscillation amplitude by more than 90%, and Emerson claims its Twisted Square damps dynamic stress by over 90%. WIKA still recommends a calculation for critical duties."),
    ]),
    p("A shorter, thicker well responds more slowly, so check the effect with our " + link("/temperature-sensor-response-time", "temperature sensor response time") + " guide. Where no well will pass, " + link("/surface-temperature-measurement-on-pipes", "surface temperature measurement on pipes") + " avoids putting anything in the flow. SWME also supplies matching " + link("/rtd-thermocouples", "RTDs and thermocouples") + "."),
    h2("mistakes", "Common Mistakes"),
    mistakes([
        ("Using normal flow instead of maximum flow.", "Shedding frequency rises with velocity, so check the highest velocity the plant will see."),
        ("Checking only the transverse limit.", "Monju failed in line, at about twice the shedding frequency."),
        ("Relying on the 1974 method.", "NIST found the old code fails to guarantee conservative velocity ratings for shorter thermowells."),
    ]),
    h2("faq", "Frequently Asked Questions"),
    faq([
        ("What is thermowell wake frequency?", "It is the frequency at which vortices shed from a thermowell in flow, fs = St × V ÷ B. It must stay well clear of the well's natural frequency."),
        ("Which standard covers the calculation?", "ASME PTC 19.3 TW, first released in July 2010 and revised in 2016. It replaced the 1974 method."),
        ("Do velocity collars fix a failing well?", "They are not recommended. Shorten the well, thicken it or use a vortex suppressing design instead."),
    ]),
]
