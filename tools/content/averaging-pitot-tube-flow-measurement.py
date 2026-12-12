META = {
    "category": "flow-measurement-guides",
    "title": "Pitot Tube and Averaging Pitot Tube Flow Measurement Explained",
    "keyword": "averaging pitot tube",
    "subtitle": "How a pitot tube turns velocity into differential pressure, why an averaging pitot tube samples across the whole pipe, probe shapes and turndown, straight runs, mounting position and the installation errors that cost the most",
    "meta_title": "Averaging Pitot Tube Flow Measurement Explained",
    "meta_description": "How pitot and averaging pitot tube flow meters work, the velocity formula with a worked example, probe shapes, turndown, straight runs and installation errors.",
    "summary": "The velocity formula, what an averaging probe adds, the turndown each probe shape gives, how to mount it for gas, liquid and steam, and the mistakes that spoil the reading.",
    "card_title": "Averaging Pitot Tubes",
    "author": "SWME Technical Staff",
    "published": "2026-12-11",
    "status": "published",
    "sort_order": 17,
    "thumbnail": "thumbnail.webp",
}

_C = "#1971c2"
_T = "#14508a"


def _diagram():
    o = [arrow_defs(_C)]
    # pipe, horizontal, cross section of probe spanning diameter (side view)
    o.append('<rect x="40" y="110" width="560" height="220" fill="#eef5fd" stroke="#495057" stroke-width="3"/>')
    o.append('<line x1="40" y1="110" x2="600" y2="110" stroke="#495057" stroke-width="6"/>')
    o.append('<line x1="40" y1="330" x2="600" y2="330" stroke="#495057" stroke-width="6"/>')
    # velocity profile
    o.append(f'<path d="M110,114 Q200,220 110,326" fill="none" stroke="{_C}" stroke-width="2" stroke-dasharray="5 4"/>')
    for yy in (150, 190, 220, 250, 290):
        ln = 60 if yy == 220 else (48 if yy in (190, 250) else 30)
        o.append(f'<line x1="60" y1="{yy}" x2="{60 + ln}" y2="{yy}" stroke="{_C}" stroke-width="2" marker-end="url(#ah)"/>')
    o.append(f'<text x="60" y="350" font-size="12" fill="{_T}">Flow, velocity profile</text>')
    # probe
    o.append('<rect x="330" y="60" width="28" height="270" rx="4" fill="#dbeafa" stroke="#14508a" stroke-width="2"/>')
    for yy in (138, 176, 220, 264, 302):
        o.append(f'<circle cx="330" cy="{yy}" r="5" fill="#e67700"/>')
    o.append('<circle cx="358" cy="220" r="5" fill="#2b8a3e"/>')
    o.append('<text x="300" y="86" text-anchor="end" font-size="12" fill="#a35400" font-weight="700">Upstream ports face the flow:</text>')
    o.append('<text x="300" y="101" text-anchor="end" font-size="12" fill="#a35400">impact pressure, averaged (H)</text>')
    o.append('<text x="372" y="236" font-size="12" fill="#1f6a2f" font-weight="700">Downstream port:</text>')
    o.append('<text x="372" y="252" font-size="12" fill="#1f6a2f">static pressure (L)</text>')
    o.append('<text x="372" y="322" font-size="12" fill="#495057">Probe spans the full bore</text>')
    # head and transmitter
    o.append('<rect x="316" y="30" width="56" height="30" rx="4" fill="#fff" stroke="#14508a" stroke-width="2"/>')
    o.append('<text x="344" y="50" text-anchor="middle" font-size="12" fill="#14508a" font-weight="700">Head</text>')
    o.append('<line x1="372" y1="38" x2="640" y2="38" stroke="#a35400" stroke-width="2.5"/>')
    o.append('<line x1="372" y1="52" x2="640" y2="52" stroke="#1f6a2f" stroke-width="2.5"/>')
    o.append('<text x="500" y="32" text-anchor="middle" font-size="12" fill="#a35400">H</text>')
    o.append('<text x="500" y="68" text-anchor="middle" font-size="12" fill="#1f6a2f">L</text>')
    o.append('<rect x="640" y="20" width="140" height="50" rx="8" fill="#eef5fd" stroke="#1971c2" stroke-width="2"/>')
    o.append('<text x="710" y="42" text-anchor="middle" font-size="13" fill="#14508a" font-weight="700">DP transmitter</text>')
    o.append('<text x="710" y="60" text-anchor="middle" font-size="12" fill="#14508a">flow ∝ √DP</text>')
    o.append('<text x="700" y="200" text-anchor="middle" font-size="13" fill="#343a40" font-weight="700">Q = K × A × v</text>')
    o.append('<text x="700" y="222" text-anchor="middle" font-size="12" fill="#495057">v from √(2 ΔP / ρ)</text>')
    o.append('<text x="700" y="244" text-anchor="middle" font-size="12" fill="#495057">K from the maker\'s</text>')
    o.append('<text x="700" y="262" text-anchor="middle" font-size="12" fill="#495057">water flow tests</text>')
    return "".join(o)


BODY = [
    takeaways([
        "A pitot tube reads velocity from the difference between stagnation (impact) pressure and static pressure: v = C × √(2ΔP / ρ).",
        "An averaging pitot tube spans the whole pipe and averages impact pressure from several ports, so one transmitter sees an average of the profile.",
        "Quoted accuracy is about ±0.75% to ±1% of reading when installed as the maker instructs; turndown runs from 4:1 for round probes to 17:1 for elliptical ones.",
        "Most errors come from installation: wrong hole size, wrong pipe schedule, poor orientation and unsupported probes.",
    ]),
    p("Henri Pitot published the pitot tube in 1732 after his work on aqueducts, and Henry Darcy modified it to its modern form in 1858, according to Wikipedia's article on the "
      + ext("https://en.wikipedia.org/wiki/Pitot_tube", "pitot tube") + ". The <strong>averaging pitot tube</strong> is its industrial descendant: an insertion probe across the pipe that feeds a differential pressure transmitter. "
      "We supply both parts of that loop, from " + link("/flowmeters", "flow meters") + " to " + link("/differential-pressure-transmitters", "differential pressure transmitters") + "."),
    h2("principle", "From Velocity to Differential Pressure"),
    p("A tube pointing into the flow sees the stagnation pressure, where the fluid is brought to rest. A port at right angles to the flow sees the static pressure. The difference is the dynamic pressure, and from Bernoulli the velocity is v = √(2ΔP / ρ), as the Engineering ToolBox page on "
      + ext("https://www.engineeringtoolbox.com/pitot-tubes-d_612.html", "pitot tubes") + " sets out. The same page warns that pitot tubes do not suit low velocities, because the dynamic pressure becomes too small to read accurately."),
    p("A single point tube measures one velocity. To get flow from it you traverse the pipe: the ToolBox gives ten points at 2%, 8%, 15%, 23%, 34%, 66%, 77%, 85%, 92% and 98% of the diameter for round ducts over 10 inches. "
      "An averaging probe does this sampling in hardware. Its upstream ports average the impact pressure across the bore and its downstream port senses static pressure, so the transmitter reads one averaged differential. "
      "Dave Thomas of Meriam, writing on how to " + ext("https://www.chemicalprocessing.com/articles/2005/505", "get the most from averaging pitot tubes")
      + ", describes the result as a square root device: flow equals average velocity times pipe area times a flow coefficient K, which the maker finds by NIST traceable water tests."),
    svg(_diagram(), "Averaging pitot tube in a horizontal pipe. Ports on the upstream face average the impact pressure across the velocity profile; a downstream port senses static pressure; the head sends both to a DP transmitter.", 370,
        "Diagram of an averaging pitot tube spanning a pipe, with five upstream impact ports, one downstream static port, and high and low impulse lines from the head to a differential pressure transmitter"),
    h2("example", "Worked Example and the Square Root Law"),
    p("The " + ext("https://zentacalculator.com/engineering/pitot-tube-velocity/", "pitot tube velocity formula") + " v = C × √(2ΔP / ρ) gives, for air at 20 °C (ρ = 1.2 kg/m³) and 500 Pa, a velocity of 28.9 m/s with C = 1. "
      "For water at 998 kg/m³ and 2,000 Pa, v = √(4,000 / 998) = 2.0 m/s. Doubling the flow needs four times the differential pressure, so at a quarter of full flow the transmitter sees only 1/16, or 6.25%, of its full scale DP."),
    p("So at low flow the transmitter has very little signal to work with, which limits the useful turndown of the whole loop, not only the probe. The same square root relation applies to orifice plates; the "
      + ext("https://zentacalculator.com/engineering/dp-flow-square-root/", "DP flow square root calculator") + " converts between percent DP and percent flow when you set the transmitter range."),
    p("Use the calculator below to work out velocity from the measured differential pressure and density, or the differential you should expect at a target velocity."),
    '<div class="my-4"><iframe src="https://zentacalculator.com/embed/engineering/pitot-tube-velocity/" title="Pitot Tube Velocity Calculator" width="100%" height="640" loading="lazy" style="border:1px solid #e2e5ee;border-radius:12px;max-width:720px;"></iframe>'
    '<p>' + ext_nf("https://zentacalculator.com/engineering/pitot-tube-velocity/", "Pitot Tube Velocity Calculator") + ' by ' + ext_nf("https://zentacalculator.com/", "Zenta Calculator") + '</p></div>',
    h2("shapes", "Averaging Pitot Tube Shapes, Accuracy and Pressure Loss"),
    p("Thomas puts advertised probe accuracy at ±3/4% to ±1% of reading, with repeatability around 0.1%, and notes that K can shift by ±2% with Reynolds number unless the transmitter corrects for it. Emerson gives the same ±0.75% to ±1% of flow rate for its "
      + ext("https://www.emerson.com/en-au/automation/measurement-instrumentation/flow-measurement/differential-pressure-dp-flow/about-annubar-pitot-tube-technology", "Annubar averaging pitot tubes")
      + ". ABB's " + ext("https://library.e.abb.com/public/0a7a578aaf2a477f9e3da0d08f1042a3/DS_FPD350-EN_M.pdf", "Torbar datasheet") + " claims ±1% with 95% confidence only if the probe is installed strictly to its instructions."),
    table(["Probe shape", "Turndown (Thomas, Meriam)", "Notes"],
          [["Round", "4:1", "Conventional probe, lowest cost"],
           ["Diamond or bullet", "10:1", "Non round, so the shape premium applies"],
           ["Elliptical", "17:1", "Highest turndown Thomas lists"],
           ["T shaped (Emerson 485)", "Not stated", "Flat leading edge deflects particles from the slots"]]),
    p("Thomas adds that accuracy varies little between shapes, so the premium for a non round probe, about 8% to 10% in stainless steel and 20% to 40% in exotic alloys, mainly buys turndown. "
      "Pressure loss is the other selling point. In an Emerson case described in " + ext("https://www.powermag.com/maximize-flow-measurement-performance-while-minimizing-energy-loss-with-annubar-averaging-pitot-technology/", "POWER magazine")
      + ", replacing main steam flow nozzles cut the permanent pressure loss from about 8.2 psi to 0.73 psi, with savings the vendor put at about $43,000 a year. For the loss figures of other primary elements, see our "
      + link("/venturi-tube-vs-orifice-plate", "venturi tube vs orifice plate") + " comparison and " + link("/orifice-plate-flow-measurement-basics", "orifice plate basics") + "."),
    h2("install", "Straight Runs and Mounting Position"),
    p("Averaging pitot tubes need less straight pipe than most other meters, according to Good and Cisar's Plant Services article on "
      + ext("https://www.plantservices.com/home/article/11342290/averaging-pitot-tubes", "averaging pitot tube installation")
      + ", but valves still matter: maker charts can ask for 24 diameters after a valve, and a modulating or butterfly valve disturbs the profile far more than a fully open gate or ball valve. "
      "ABB allows a Torbar 2 diameters downstream of a 90° elbow at a reduced accuracy of ±3% to ±5%. General straight run rules for other meters are in our guide to "
      + link("/straight-pipe-run-requirements-for-flow-meters", "straight pipe run requirements") + "."),
    rows([
        ("Gas in a horizontal pipe", "Mount in the upper 160° of the pipe so condensate drains away from the impulse lines and transmitter."),
        ("Liquid in a horizontal pipe", "Mount in the lower 160° so air cannot collect in the lines."),
        ("Steam", "Treat as a liquid because the impulse lines fill with condensate; ABB says the head and fitting must be well lagged."),
        ("Vertical pipe", "Any position around the circumference; tilt 5° for gas with high moisture so it drains."),
    ], "Orientation, from Good and Cisar"),
    p("Thomas lists plugging in dirty service, where purge systems help, and probe vibration as limits. ABB requires a resonance frequency check for every gas and vapour duty; for liquids the maximum allowable DP is reached first. Probes can also go in through a wet tap where the process cannot be shut down."),
    h2("mistakes", "Installation Errors That Cost the Most"),
    mistakes([
        ("Oversized hole", "Good and Cisar describe a 1 3/8 inch hole cut for a 7/8 inch probe in a 6 inch pipe, giving an error of 8% to 10%."),
        ("Wrong pipe schedule", "A 6 inch Schedule 40 pipe has an inside diameter 5% larger than Schedule 80, which becomes an 11% flow error. Confirm the schedule before ordering."),
        ("Probe left cantilevered", "An unsupported probe withstands about half the velocity of one bottomed against the far wall, and the authors call this the leading cause of pitot tube breakage."),
        ("Condensate in a steam head", "ABB says a Torbar will not work correctly with condensate in the head; lag the head and use condensate pots."),
        ("Buying turndown you do not need", "Thomas warns that intuition can lead you to pay for range the process never uses."),
    ]),
    p("If the reading still looks wrong after installation, our post on " + link("/blog/flow-meter-incorrect-readings-causes-fixes", "flow meter incorrect readings") + " runs through the usual causes, and the "
      + ext("https://www.instrumentationblog.in/category/process-instrumentation/flow-measurement/", "flow measurement articles") + " cover other DP primary elements in more depth."),
]
