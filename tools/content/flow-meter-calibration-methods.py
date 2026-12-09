META = {
    "category": "flow-measurement-guides",
    "title": "Flow Meter Calibration Methods",
    "keyword": "flow meter calibration",
    "subtitle": "Gravimetric, volumetric, prover, master meter, in situ and dry verification methods compared, with the uncertainty figures, test points and corrections a calibration lab works to",
    "meta_title": "Flow Meter Calibration Methods Explained",
    "meta_description": "Flow meter calibration methods: gravimetric, volumetric tank, pipe prover, master meter, in situ and dry verification, with test points and uncertainty.",
    "summary": "How flow meters are calibrated on gravimetric rigs, provers and master meters, what uncertainty each gives and which test points and corrections a lab uses.",
    "card_title": "Flow Meter Calibration",
    "author": "SWME Technical Staff",
    "published": "2026-12-09",
    "status": "published",
    "sort_order": 16,
    "thumbnail": "thumbnail.webp",
    "infographic": {
        "layout": "steps",
        "title": "How a Flow Meter Calibration Runs",
        "alt": "Infographic in four steps: choose a reference standard, set the flow points, run repeat measurements at each point, then correct the reference and report the meter error",
        "steps": [
            ["Choose the standard", "Ideally 10 times better than the meter. A factor of 3 is often all that is possible."],
            ["Set the flow points", "NIST normally uses 10, 30, 50, 75 and 100% of full scale."],
            ["Repeat each point", "NIST takes five readings per point on two occasions, typically within 48 hours."],
            ["Correct and report", "Correct the reference for buoyancy and temperature, then report the meter error."],
        ],
    },
}

_C = "#1971c2"
_T = "#14508a"


def _t(x, y, s, size=12, w="600", fill="#343a40", anchor="middle"):
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{size}" font-weight="{w}" fill="{fill}">{s}</text>'


def _rig():
    o = [arrow_defs(_C)]
    pipe = 'stroke="#495057" stroke-width="6" fill="none"'
    # supply tank
    o.append('<rect x="20" y="170" width="110" height="130" rx="6" fill="#e7f5ff" stroke="#495057" stroke-width="2"/>')
    o.append('<rect x="22" y="215" width="106" height="83" fill="#a5d8ff"/>')
    o.append(_t(75, 195, "Supply tank", 12, "700"))
    # pump
    o.append(f'<line x1="130" y1="270" x2="170" y2="270" {pipe}/>')
    o.append('<circle cx="190" cy="270" r="20" fill="#fff" stroke="#495057" stroke-width="2.5"/>')
    o.append('<path d="M180,260 L203,270 L180,280 z" fill="#495057"/>')
    o.append(_t(190, 312, "Pump", 12, "700"))
    o.append(f'<polyline points="210,270 240,270 240,110 290,110" {pipe}/>')
    # meter under test
    o.append(f'<line x1="290" y1="110" x2="470" y2="110" {pipe}/>')
    o.append(f'<rect x="320" y="88" width="90" height="44" rx="8" fill="{_C}" />')
    o.append(_t(365, 107, "Meter", 12, "700", "#fff"))
    o.append(_t(365, 123, "under test", 12, "700", "#fff"))
    o.append(_t(365, 70, "Pulses or 4 to 20 mA", 11, "500", "#495057"))
    # control valve
    o.append('<path d="M440,98 L460,122 L460,98 L440,122 z" fill="#fff" stroke="#495057" stroke-width="2"/>')
    o.append(_t(450, 148, "Flow control", 11, "500", "#495057"))
    # diverter
    o.append(f'<polyline points="470,110 560,110 560,150" {pipe}/>')
    o.append('<rect x="535" y="150" width="50" height="34" rx="4" fill="#fff4e6" stroke="#e67700" stroke-width="2"/>')
    o.append(_t(560, 172, "Diverter", 11, "700", "#a35400"))
    o.append(_t(640, 150, "Starts and stops", 11, "500", "#495057", "start"))
    o.append(_t(640, 165, "the timer", 11, "500", "#495057", "start"))
    # to weigh tank
    o.append(f'<polyline points="572,184 640,215" stroke="{_C}" stroke-width="3" fill="none" marker-end="url(#ah)"/>')
    o.append('<rect x="620" y="220" width="130" height="90" rx="4" fill="#fff" stroke="#495057" stroke-width="2"/>')
    o.append('<rect x="622" y="265" width="126" height="43" fill="#a5d8ff"/>')
    o.append(_t(685, 245, "Weigh tank", 12, "700"))
    o.append('<rect x="605" y="312" width="160" height="16" rx="3" fill="#495057"/>')
    o.append(_t(685, 348, "Weigh scale: mass and time give flow", 11, "600", _T))
    # bypass return
    o.append(f'<polyline points="548,184 548,215 130,215" stroke="{_C}" stroke-width="3" fill="none" stroke-dasharray="7 5" marker-end="url(#ah)"/>')
    o.append(_t(340, 207, "Return to supply tank between runs", 11, "500", "#495057"))
    return "".join(o)


BODY = [
    takeaways([
        "Flow meter calibration compares the meter with a reference that has a known, traceable uncertainty.",
        "The ECOMET guide says the reference should ideally be 10 times better than the meter, though a factor of 3 is often all that can be achieved.",
        "Gravimetric rigs weigh the liquid collected over a timed run. NIST's 15 kg/s standard reaches an expanded uncertainty of 0.022% for mass flow.",
        "Master meter, in situ and dry electronic checks are cheaper and quicker, but each has its own limits.",
    ]),
    p("<strong>Flow meter calibration</strong> means running a meter against a better reference and recording the difference at several flow rates. The method you pick sets the uncertainty you can claim and whether the meter has to leave the line. SWME supplies " + link("/flowmeters", "flow meters") + " and " + link("/test-calibration", "test and calibration equipment") + " for plant instrumentation."),
    toc([("basics", "What calibration means"), ("methods", "Flow meter calibration methods"), ("rig", "Inside a gravimetric rig"),
         ("points", "Test points and repeats"), ("corrections", "Corrections"), ("compare", "Methods compared"),
         ("interval", "Traceability and interval"), ("faq", "FAQ")]),
    h2("basics", "What Calibration Means"),
    p("The ECOMET " + ext("https://hub.unido.org/sites/default/files/publications/Guidelines%20on%20Calibration%20of%20Flow%20meters.pdf", "guidelines on calibration of flow meters") + " say the reference standard should have an uncertainty 10 times smaller than the requirement of the device, and that a factor of three is often all that can be achieved. Where the standard is no better than that, a verification rather than a calibration is often specified."),
    p("The same guide advises against adjusting the meter during calibration. Quote the result at actual conditions instead. The " + ext("https://zentacalculator.com/engineering/calibration-error/", "calibration error calculator") + " turns each reference and meter reading into an error in percent of reading or of span."),
    INFOGRAPHIC,
    h2("methods", "Flow Meter Calibration Methods"),
    h3("Gravimetric, static (standing start and stop)"),
    p("The flow is brought up from rest to the test rate, held, then stopped quickly, and the liquid collected is weighed. ECOMET says this method is generally preferred for quantity meters, which totalise volume or mass."),
    h3("Gravimetric, dynamic (flying start and stop)"),
    p("The flow runs steadily through the meter and a diverter switches it into the weigh tank for a timed period. ECOMET says this is generally preferred for flow rate meters such as differential pressure meters. NIST runs a variant without a diverter: its 15 kg/s liquid flow standard reads the weigh scale about five times per second and calculates flow from the rate of change of mass."),
    h3("Volumetric tank"),
    p("The liquid is collected in a calibrated tank, normally with standing start and finish. ECOMET says the drainage time must be defined and marked on the tank, and that liquids above 10 cSt cause problems with accuracy and repeatability."),
    h3("Pipe and ball provers"),
    p("A displacer is pushed through a calibrated length of pipe, and the known volume between two detector switches is compared with the meter pulses counted. In the ABB " + ext("https://library.e.abb.com/public/e66dcb7643124e32900957fe5ceb1ba0/TD_FLOCAL_STO-EN_A.pdf", "flow calibration facility description") + ", the sphere is 3% larger in diameter than the pipe, and the flow is reversed to repeat the cycle. ABB accepts two or more consecutive runs that fall within 0.02% of the average base volume."),
    h3("Master meter comparison"),
    p("The meter under test sits in series with a reference meter and the two outputs are averaged over the run. ABB runs comparisons for 5 minutes and quotes a resulting error of less than ±0.15% of reading. Its transfer standard meters must have an uncertainty below 0.1% of the measured value."),
    h3("In situ and dry verification"),
    p("ECOMET describes in situ comparison with a portable meter, noting that a non intrusive ultrasonic meter fits well because the process does not have to stop. Our " + link("/clamp-on-ultrasonic-flow-meter-basics", "clamp on ultrasonic flow meter basics") + " guide covers that kind of check. Dry electronic verification uses simulated signals and does not include a wet test of the meter."),
    h2("rig", "Inside a Gravimetric Rig"),
    svg(_rig(), "Dynamic gravimetric rig: the diverter sends flow from the meter under test into a weigh tank for a timed run", 365),
    p("In the ABB rig, the timer starts as the diverter switches flow to the weigh tank and stops when the target weight is reached. Weighed collections are normally about 25% of the tank capacity, volumetric collections 100%, and a run at high flow must last at least 30 seconds. ABB's 3,000 kg weigh scale has an uncertainty of ±0.102 kg, and its accredited calibrations reach accuracies better than 0.2%, depending on meter size and rig."),
    dyk("NIST's 15 kg/s liquid flow standard has an expanded uncertainty of 0.022% for mass flow and 0.023% for volume flow at a 95% confidence level, from 0.22 to 15 kg/s. For the best customer meters NIST reports a meter factor uncertainty of 0.035% for mass flow."),
    h2("points", "Test Points and Repeats"),
    p("NIST normally calibrates a meter at five flows: 10, 30, 50, 75 and 100% of full scale. It takes five consecutive measurements at each flow on two separate occasions, typically within 48 hours, giving 50 measurements in all. NIST says it rarely runs a calibration with fewer than three flow set points and two sets of three measurements. Its " + ext("https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.250-98.pdf", "NIST SP 250 98 description of the liquid flow standard") + " sets out the full procedure."),
    p("Spreading the points over the range shows how the error changes with flow. Our guide to " + link("/flow-meter-accuracy-percent-of-reading-vs-full-scale", "percent of reading vs full scale accuracy") + " explains why. For pulse output meters, the " + ext("https://zentacalculator.com/engineering/flow-meter-k-factor/", "flow meter K factor calculator") + " gives the K factor from the collected volume and the pulse count."),
    h2("corrections", "Corrections"),
    rows([
        ("Air buoyancy", "Weigh scales are adjusted to a conventional density of 8,000 kg/m³. ECOMET says the buoyancy effect is around 0.1% for water, so it has to be corrected."),
        ("Temperature", "ECOMET calls thermal expansion the most important correction for volumetric standards, with reference temperatures of 15 °C or 20 °C."),
        ("Density", "NIST measures density with a vibrating tube densimeter to convert mass to volume."),
        ("Timing", "ECOMET says matching the response time of the meter to the method is a vital part of the process."),
    ]),
    h2("compare", "Methods Compared"),
    table(["Method", "Best suited to", "Figure from the sources"], [
        ["Gravimetric, static", "Quantity meters", "Preferred for totalising meters (ECOMET)"],
        ["Gravimetric, dynamic", "Flow rate meters", "0.022% mass flow, k = 2 (NIST)"],
        ["Volumetric tank", "Low viscosity liquids", "Problems above 10 cSt (ECOMET)"],
        ["Ball prover", "Pulse output meters", "Runs within 0.02% of base volume (ABB)"],
        ["Master meter", "Fast lab or field checks", "Error below ±0.15% of reading (ABB)"],
        ["In situ, dry check", "Meters that cannot be removed", "No wet test for dry checks (ECOMET)"],
    ]),
    h2("interval", "Traceability and Interval"),
    p("ECOMET says every measurement in the system must be traceable to higher level measurements and ultimately to national and international standards, through comparisons with better calibrations and not to an accreditation body. ABB calibrates to ISO 17025 and checks its reference standards every 2 months. ECOMET leaves the interval to the user, who should set it to limit the risk of a wrong reading affecting the process."),
    checklist([
        ("Name the accuracy you need", "Then find a lab or method whose uncertainty is at least three times better."),
        ("Match method to output", "Totalisers suit standing start runs; rate meters suit flying start runs."),
        ("Ask for the test points", "Five points across the range, with repeats, show linearity and repeatability."),
        ("Check the certificate", "It should state uncertainty, traceability and the conditions of the test."),
        ("Plan the next check", "In situ comparison or dry verification suits a meter that cannot come out of the line."),
    ]),
    p("If readings drift between calibrations, our blog on " + link("/blog/flow-meter-incorrect-readings-causes-fixes", "flow meter incorrect readings") + " lists the usual causes, and these " + ext("https://www.instrumentationblog.in/category/process-instrumentation/calibration/", "instrument calibration articles") + " cover the wider practice."),
    h2("faq", "Frequently Asked Questions"),
    faq([
        ("What is the most accurate flow meter calibration method?", "Gravimetric rigs give the lowest uncertainty. NIST reports 0.022% for mass flow on its 15 kg/s liquid standard."),
        ("How many points should a flow meter calibration have?", "NIST normally uses five flows, 10 to 100% of full scale, and rarely fewer than three set points."),
        ("Is a dry verification the same as a calibration?", "No. ECOMET notes that it uses simulated signals and does not include a wet test of the meter."),
    ]),
]
