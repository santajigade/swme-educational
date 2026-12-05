META = {
    "category": "flow-measurement-guides",
    "title": "Thermal Mass Flow Meter Working Principle: Heated Sensors, Accuracy and Installation",
    "keyword": "thermal mass flow meter",
    "subtitle": "How a heated RTD and a reference RTD measure gas mass flow, constant temperature difference vs constant power, insertion and inline designs, real accuracy figures, gas composition and straight runs",
    "meta_title": "Thermal Mass Flow Meter Working Principle",
    "meta_description": "How a thermal mass flow meter works: heated and reference RTDs, constant delta T, insertion vs inline, accuracy, gas composition and installation.",
    "summary": "How a thermal mass flow meter measures gas mass flow with a heated sensor, what limits its accuracy, and how to install insertion and inline meters.",
    "card_title": "Thermal Mass Flow Meter Working Principle",
    "author": "SWME Technical Staff",
    "published": "2026-12-05",
    "status": "published",
    "sort_order": 13,
    "thumbnail": "thumbnail.webp",
    "infographic": {
        "layout": "flow",
        "title": "From Heat Loss to Mass Flow",
        "alt": "Infographic flow in four steps: a reference RTD reads gas temperature, a heated RTD is held a fixed amount hotter, gas molecules carry heat away, and the power needed becomes the mass flow signal",
        "steps": [
            ["Reference RTD", "Reads the gas temperature."],
            ["Heated RTD", "Held a constant difference above it, typically 20 to 100 K."],
            ["Gas carries heat", "More molecules flowing past take away more heat."],
            ["Power to flow", "The power needed to hold the difference is the mass flow signal."],
        ],
    },
}

_C = "#1971c2"
_T = "#14508a"


def _t(x, y, s, size=13, w="700", fill=_T, anchor="start"):
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{size}" font-weight="{w}" fill="{fill}">{s}</text>'


_diag = (
    '<defs><marker id="tmf" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto">'
    '<path d="M0,0 L10,5 L0,10 z" fill="#1971c2"/></marker>'
    '<marker id="tmh" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto">'
    '<path d="M0,0 L10,5 L0,10 z" fill="#e8590c"/></marker></defs>'
    # pipe
    + '<rect x="20" y="170" width="760" height="150" fill="#eef5fd" stroke="#495057" stroke-width="3"/>'
    + '<line x1="20" y1="245" x2="780" y2="245" stroke="#adb5bd" stroke-width="1" stroke-dasharray="6,6"/>'
    + _t(775, 262, "Pipe centreline", 11, "400", "#868e96", "end")
    # flow arrows
    + ''.join(f'<line x1="40" y1="{y}" x2="170" y2="{y}" stroke="{_C}" stroke-width="3" marker-end="url(#tmf)"/>' for y in (200, 245, 290))
    + _t(105, 190, "Gas flow", 13, "700", _T, "middle")
    # probe stem and transmitter head
    + '<rect x="345" y="70" width="110" height="18" fill="#adb5bd" stroke="#495057" stroke-width="2"/>'
    + '<rect x="375" y="88" width="50" height="100" fill="#ced4da" stroke="#495057" stroke-width="2"/>'
    + '<rect x="300" y="10" width="200" height="60" rx="10" fill="#fff" stroke="#1971c2" stroke-width="2.5"/>'
    + _t(400, 35, "Electronics", 13, "700", _T, "middle")
    + _t(400, 55, "power to hold ΔT", 12, "400", "#343a40", "middle")
    # sensors
    + '<line x1="385" y1="188" x2="385" y2="240" stroke="#495057" stroke-width="3"/>'
    + '<rect x="379" y="225" width="12" height="30" rx="4" fill="#74c0fc" stroke="#1864ab" stroke-width="2"/>'
    + '<line x1="415" y1="188" x2="415" y2="240" stroke="#495057" stroke-width="3"/>'
    + '<rect x="409" y="225" width="12" height="30" rx="4" fill="#ff8787" stroke="#c92a2a" stroke-width="2"/>'
    # heat arrows from heated sensor downstream
    + ''.join(f'<path d="M424,{y} q20,-8 40,0 t40,0" fill="none" stroke="#e8590c" stroke-width="2" marker-end="url(#tmh)"/>' for y in (232, 248))
    + _t(560, 230, "Heat carried away", 12, "700", "#e8590c")
    + _t(560, 246, "by the gas molecules", 12, "400", "#e8590c")
    # labels
    + '<line x1="379" y1="262" x2="250" y2="350" stroke="#1864ab" stroke-width="1.2"/>'
    + _t(150, 368, "Reference RTD: gas temperature T", 12, "700", "#1864ab")
    + '<line x1="421" y1="262" x2="520" y2="350" stroke="#c92a2a" stroke-width="1.2"/>'
    + _t(470, 368, "Heated RTD: held at T + ΔT", 12, "700", "#c92a2a")
    + _t(400, 395, "More mass flow means more heat lost, so more power is needed", 13, "700", "#343a40", "middle")
)

BODY = [
    takeaways([
        "A heated RTD is held a fixed temperature difference above a reference RTD, and the power needed to do that tracks gas mass flow.",
        "Mass flow comes from the heat the gas molecules carry away, so no external pressure or temperature compensation is needed.",
        "Calibration depends on the gas: a meter set up for one gas will not read another accurately unless it is configured for it.",
        "Thermal meters suit clean, dry gases at low velocity; liquids and gas carrying condensed moisture are poor applications.",
    ]),
    p("A <strong>thermal mass flow meter</strong> measures gas flow by how fast the gas cools a heated sensor. It is common on compressed air, natural gas, biogas, combustion air, flare gas and aeration headers. SWME supplies " + link("/flowmeters", "flowmeters") + " for gas and liquid service, and our " + link("/types-of-flow-meters", "overview of flow meter types") + " shows where thermal meters sit among the other technologies."),
    toc([("principle", "How a thermal mass flow meter works"), ("modes", "Constant ΔT vs constant power"), ("designs", "Insertion, inline and capillary designs"),
         ("specs", "Typical specifications"), ("example", "Worked accuracy example"), ("gas", "Gas composition and moisture"),
         ("compare", "Thermal vs DP and vortex"), ("install", "Installation"), ("mistakes", "Common mistakes"), ("faq", "FAQ")]),
    h2("principle", "How a Thermal Mass Flow Meter Works"),
    p("Endress+Hauser describes the usual arrangement: two RTDs in the gas stream. One is a separate RTD that measures gas temperature. The other, the velocity sensor, is heated, and the electronics adjust its power to keep a constant temperature difference between the two. Sierra's " + ext("https://www.sierrainstruments.com/userfiles/file/advances-in-thermal-dispersion-part-1.pdf", "technical paper on thermal dispersion") + " gives that difference as usually 20 to 100 K, uses 50 K in its examples, and states that the output signal is the electrical power supplied to the heated sensor."),
    p("Sierra explains that because the gas molecules, which carry its mass, are what take the heat away, these meters measure mass flow rate directly. ABB says the same and notes there is no need for pressure compensation. The meter still corrects for gas temperature, but it does so internally with the reference RTD, so no separate pressure or temperature transmitters are needed."),
    INFOGRAPHIC,
    svg(_diag, "Insertion thermal mass flow meter: the reference RTD reads gas temperature, the heated RTD is held ΔT above it, and the power needed rises with mass flow", 410),
    h2("modes", "Constant ΔT vs Constant Power"),
    p("In constant ΔT mode the temperature difference is held and the power varies. Constant power or constant current designs hold the heat input and measure the temperature difference instead. Sierra reports that constant current is slower, with a response of 3 s compared with 1.2 s for constant ΔT. Omega adds that constant power designs have no feedback, an unstable zero and a slow response. The principle itself goes back to L. V. King's 1914 work on a heated wire in a flowing fluid."),
    h2("designs", "Insertion, Inline and Capillary Designs"),
    twocol([
        ("Insertion probe", "bi-arrow-down-square", [
            "Fits large pipes and ducts through a single fitting",
            "FCI ST100 probes adjust from 1 to 60 in (25 to 1,524 mm)",
            "Sensor goes at the centre of the pipe",
        ]),
        ("Inline spool", "bi-distribute-horizontal", [
            "Complete meter body with its own flow section",
            "FCI's ST100AL comes in 1, 1½ and 2 in schedule 40 pipe",
            "Its spool is 9 diameters long",
        ]),
    ]),
    p("A third type, the capillary or bypass meter, sends a small share of the flow through a thin walled tube of about 0.125 in diameter in the laminar region. Omega notes a pressure drop of up to 45 psi, heating of about 160 °F above ambient at no flow and 2% of full scale accuracy. These are popular in semiconductor processing and are sold as complete control loops with a valve."),
    h2("specs", "Typical Specifications"),
    table(["Model", "Accuracy", "Turndown or range", "Limits"], [
        ["Sierra QuadraTherm 640i (insertion)", "±0.75% of reading above 50% of full scale", "100:1; 0 to 305 standard m/s", "−40 to 200 °C"],
        ["FCI ST100A", "±0.75% of reading ±0.5% of full scale", "Up to 100:1, up to 1000:1 with factory evaluation", "Up to 454 °C; 70 bar(g)"],
        ["Endress+Hauser F 300", "1.0% of reading (10 to 100% of full scale); 0.1% of full scale below 10%", "0.5 to 3,750 kg/h", "−40 to +180 °C; PN40 or Class 300"],
        ["Kurz 454FTB", "±(1% of reading + 20 SFPM)", "0 to 325 normal m/s", "Up to 500 °C; 20 barg"],
    ]),
    p("All four offer 4 to 20 mA with HART. FCI quotes its air ranges at 70 °F and 14.7 psia, or 0 °C and 1.01325 bar(a) in metric, so check which reference conditions the flow units use before comparing meters. The " + ext("https://www.fluidcomponents.com/products/mass-flow-meters/st-series-flow-meters/st100-mass-flow-meter", "FCI ST100 product page") + " lists the full options."),
    h2("example", "Worked Accuracy Example"),
    p("The two ways of stating accuracy give very different results at low flow. Using the FCI and Endress+Hauser figures above, here is the error at three flow rates, as a percent of the actual reading:"),
    table(["Flow, % of full scale", "±0.75% of reading ±0.5% of full scale", "1.0% of reading, 0.1% of full scale below 10%"], [
        ["100%", "±1.25% of reading", "±1.0% of reading"],
        ["50%", "±1.75% of reading", "±1.0% of reading"],
        ["10%", "±5.75% of reading", "±1.0% of reading"],
        ["5%", "±10.75% of reading", "±2.0% of reading"],
    ]),
    p("Our guide to " + link("/flow-meter-accuracy-percent-of-reading-vs-full-scale", "percent of reading vs full scale accuracy") + " explains the arithmetic, and the " + ext("https://zentacalculator.com/engineering/mass-flow-rate/", "Mass Flow Rate Calculator") + " converts a volumetric flow and gas density into the mass flow your meter should show."),
    h2("gas", "Gas Composition and Moisture"),
    p("Sierra states that heat transfer depends on the properties of the gas, so its composition must be known. A meter calibrated for one gas will not read another accurately unless it is configured for it, and calibration is done either on the actual gas or by equivalency to air. Endress+Hauser notes that changes in a mixture's composition change its overall properties. Sierra's 640i lets users change gas composition in the field."),
    p("Condensed moisture touching the heated sensor rapidly increases heat transfer and causes spikes in the reading. Fixes in " + ext("https://www.processingmagazine.com/process-control-automation/instrumentation/flow-measurement/article/55350292/5-factors-that-impact-thermal-mass-flowmeter-accuracy-flow-profile-and-conditioning", "this review of thermal meter accuracy factors") + " include angling the sensor at 45°, a knockout drum and heat tape. Sierra adds that thermal dispersion is not well suited to liquid flow."),
    dyk("FCI notes that 40 to 50 percent of a wastewater plant's total energy use can be attributed to aeration, which is why thermal meters with virtually no pressure drop and 100:1 turndown are common on aeration air headers."),
    h2("compare", "Thermal vs DP and Vortex Meters"),
    rows([
        ("Turndown", "DP meters are below 10:1, compared with 100:1 for thermal."),
        ("Mass flow", "DP and vortex meters infer mass flow and need extra pressure and temperature sensors."),
        ("Low flow", "Sierra gives detection down to about 0.1 standard m/s (20 standard ft/min)."),
        ("Pressure drop", "ABB quotes a minimum pressure drop of 1 mbar for thermal meters."),
        ("Moist gas", "Badger Meter finds vortex comparable in cost and accuracy, and needing less maintenance in moist gas."),
    ], "How thermal compares on gas service"),
    p("Our guides to " + link("/vortex-flow-meter-working-principle", "vortex flow meters") + " and " + link("/coriolis-mass-flow-meter-explained", "Coriolis mass flow meters") + " cover the alternatives, and the " + ext("https://www.instrumentationblog.in/category/process-instrumentation/flow-measurement/", "flow measurement articles") + " in this collection go deeper on each principle."),
    h2("install", "Installing a Thermal Mass Flow Meter"),
    p("FCI's " + ext("https://www.fluidcomponents.com/assets/media/Manuals-Guides/General/Best-Practices-Engineering-Guide-RevB.pdf", "best practices engineering guide") + " sets default straight runs of 20 pipe diameters upstream and 10 downstream for pipes under 6 in, and 15 upstream and 7.5 downstream for 6 in and larger. With a Vortab flow conditioner this drops to 6 upstream and 2 downstream. An elbow in the same plane needs 25 diameters upstream. Our " + link("/straight-pipe-run-requirements-for-flow-meters", "straight pipe run guide") + " covers other meter types."),
    checklist([
        ("Centre the sensor", "Sage asks for the sensor in the centre of the pipe on insertion meters."),
        ("Follow the flow arrow", "The Magnetrol TA2 is calibrated left to right and has a flow arrow on the probe."),
        ("Check reference conditions", "Confirm the standard or normal conditions behind the flow units."),
        ("Confirm the gas", "Give the supplier the actual gas composition for calibration."),
        ("Plan for moisture", "Use a knockout drum, heat tape or a 45° sensor angle where condensate is possible."),
    ]),
    h2("mistakes", "Common Mistakes to Avoid"),
    mistakes([
        ("Ordering an air calibration for a different gas.", "The reading will be off unless the meter is configured for the actual gas."),
        ("Ignoring the full scale term.", "At 10% of full scale a ±0.5% of full scale term becomes 5% of reading."),
        ("Installing on wet gas without protection.", "Condensate on the heated sensor causes spikes."),
    ]),
    h2("faq", "Frequently Asked Questions"),
    faq([
        ("Does a thermal mass flow meter need pressure compensation?", "No external compensation is needed. It measures mass flow directly and corrects for gas temperature internally."),
        ("Can a thermal mass flow meter measure liquids?", "Sierra states thermal dispersion is not well suited to liquid flow; it is a gas technology."),
        ("Why does my thermal meter read high on biogas?", "Biogas is often dirty and wet, and condensed moisture on the heated sensor raises heat transfer and causes spikes."),
    ]),
]
