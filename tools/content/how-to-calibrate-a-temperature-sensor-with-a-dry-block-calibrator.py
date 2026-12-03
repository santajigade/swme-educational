META = {
    "category": "temperature-measurement-guides",
    "title": "How to Calibrate a Temperature Sensor with a Dry Block Calibrator",
    "keyword": "dry block calibrator",
    "subtitle": "Choosing the block and insert, immersion depth, internal vs external reference, stabilisation, test points, loop checks on transmitters and the mistakes that add whole degrees of error",
    "meta_title": "Dry Block Calibrator: How to Calibrate a Temperature Sensor",
    "meta_description": "How to calibrate RTDs, thermocouples and transmitters with a dry block calibrator: insert fit, immersion depth, external reference, test points and mistakes.",
    "summary": "A practical procedure for checking RTDs, thermocouples and temperature transmitters in a dry block, with the immersion, insert and reference rules that decide the result.",
    "card_title": "Calibrating with a Dry Block Calibrator",
    "author": "SWME Technical Staff",
    "published": "2026-12-03",
    "status": "published",
    "sort_order": 12,
    "thumbnail": "thumbnail.webp",
    "infographic": {
        "layout": "flow",
        "title": "Dry Block Calibration in Four Moves",
        "alt": "Infographic in four connected boxes: fit the insert, immerse deep enough, wait for stability, then compare and adjust",
        "steps": [
            ["Fit the insert", "Hole no more than 0.5 mm larger than the probe."],
            ["Immerse deep enough", "At least 15 diameters plus the element length."],
            ["Wait for stability", "Read only when the reference and sensor have settled."],
            ["Compare and adjust", "As found, adjust, as left, at 3 to 5 points."],
        ],
    },
}

_C = "#d9480f"
_T = "#a33608"


def _t(x, y, s, size=13, w="700", fill=_T, anchor="middle"):
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{size}" font-weight="{w}" fill="{fill}">{s}</text>'


def _probe(x, col, handle):
    return (
        f'<rect x="{x - 14}" y="30" width="28" height="56" rx="6" fill="{handle}" stroke="#495057" stroke-width="1.5"/>'
        + f'<rect x="{x - 4}" y="86" width="8" height="214" fill="#adb5bd" stroke="#495057" stroke-width="1"/>'
        + f'<rect x="{x - 4}" y="262" width="8" height="38" fill="{col}"/>'
    )


_diag = (
    arrow_defs("#495057")
    # housing
    + '<rect x="230" y="110" width="340" height="245" rx="10" fill="#f1f3f5" stroke="#868e96" stroke-width="2"/>'
    # block
    + '<rect x="270" y="118" width="260" height="212" fill="#dee2e6" stroke="#495057" stroke-width="2"/>'
    # heaters
    + "".join(f'<rect x="{x}" y="140" width="10" height="170" rx="3" fill="#ffd8a8" stroke="{_C}" stroke-width="1.5"/>' for x in (276, 514))
    # insert
    + '<rect x="330" y="118" width="140" height="196" fill="#f8f9fa" stroke="#495057" stroke-width="2"/>'
    # wells
    + '<rect x="361" y="118" width="18" height="186" fill="#ffffff" stroke="#868e96" stroke-width="1"/>'
    + '<rect x="421" y="118" width="18" height="186" fill="#ffffff" stroke="#868e96" stroke-width="1"/>'
    # control sensor in block body
    + '<rect x="302" y="190" width="8" height="120" fill="#495057"/>'
    # probes
    + _probe(370, "#1971c2", "#d0ebff")
    + _probe(430, _C, "#ffe3d5")
    # homogeneous zone
    + '<rect x="334" y="258" width="132" height="46" fill="none" stroke="#2b8a3e" stroke-width="2" stroke-dasharray="6,4"/>'
    # immersion arrow
    + '<line x1="215" y1="118" x2="330" y2="118" stroke="#868e96" stroke-width="1" stroke-dasharray="3,3"/>'
    + '<line x1="215" y1="300" x2="360" y2="300" stroke="#868e96" stroke-width="1" stroke-dasharray="3,3"/>'
    + '<line x1="215" y1="124" x2="215" y2="294" stroke="#495057" stroke-width="2" marker-end="url(#ah)"/>'
    + _t(200, 200, "Immersion depth", 13, "700", "#343a40", "end")
    + _t(200, 218, "at least 15 × diameter", 12, "600", "#343a40", "end")
    + _t(200, 234, "plus element length", 12, "600", "#343a40", "end")
    # labels left
    + _t(70, 50, "External reference", 13, "700", "#1864ab", "start")
    + _t(70, 66, "probe (PRT)", 13, "700", "#1864ab", "start")
    + f'<line x1="160" y1="60" x2="354" y2="60" stroke="#1971c2" stroke-width="1.2"/>'
    + _t(70, 340, "Internal control sensor", 12, "700", "#343a40", "start")
    + _t(70, 356, "in the block body", 12, "600", "#343a40", "start")
    + f'<line x1="212" y1="330" x2="302" y2="300" stroke="#495057" stroke-width="1.2"/>'
    # labels right
    + _t(600, 50, "Sensor under test", 13, "700", _T, "start")
    + f'<line x1="596" y1="46" x2="446" y2="46" stroke="{_C}" stroke-width="1.2"/>'
    + _t(600, 150, "Removable insert", 13, "700", "#343a40", "start")
    + f'<line x1="596" y1="146" x2="470" y2="160" stroke="#495057" stroke-width="1.2"/>'
    + _t(600, 200, "Heated metal block", 13, "700", "#343a40", "start")
    + f'<line x1="596" y1="196" x2="530" y2="210" stroke="#495057" stroke-width="1.2"/>'
    + _t(600, 270, "Homogeneous zone,", 13, "700", "#2b8a3e", "start")
    + _t(600, 286, "typically 40 to 60 mm", 12, "600", "#2b8a3e", "start")
    + _t(600, 302, "above the bottom", 12, "600", "#2b8a3e", "start")
    + f'<line x1="596" y1="276" x2="466" y2="280" stroke="#2b8a3e" stroke-width="1.2"/>'
)

BODY = [
    takeaways([
        "A dry block calibrator heats or cools a metal block with a removable insert, and you compare the sensor under test with a reference at several temperatures.",
        "Immerse the probe at least 15 times its diameter plus the length of its sensing element. A short probe can read wrong by whole degrees.",
        "An external reference probe in the insert beats the block's internal sensor. In a Fluke test the loading error fell from ±0.100 °C to ±0.002 °C.",
    ]),
    p("A <strong>dry block calibrator</strong> lets you check RTDs, thermocouples, temperature switches and transmitters on site without a liquid bath. Insert fit, immersion depth and stabilisation decide whether the result means anything. SWME supplies field " + link("/test-calibration", "test and calibration equipment") + " along with the " + link("/rtd-thermocouples", "RTDs and thermocouples") + " you will be checking."),
    toc([("what", "What a dry block calibrator is"), ("specs", "Reading the specification"), ("insert", "Choosing the insert"),
         ("immersion", "Immersion depth"), ("reference", "Internal vs external reference"), ("procedure", "Step by step procedure"),
         ("loop", "Calibrating a transmitter loop"), ("accept", "Pass or fail limits"), ("bath", "Dry block vs bath"),
         ("mistakes", "Common mistakes"), ("faq", "FAQ")]),
    h2("what", "What a Dry Block Calibrator Is"),
    p("A dry block, also called a dry well, is a metal block with heaters or Peltier elements, a controller and a removable insert drilled with holes for the probes. Fluke's comparison of " + ext("https://fluke.com/en/learn/blog/calibration/dry-block-calibrator-vs-temperature-bath", "dry block calibrators and temperature baths") + " lists its own range: dry blocks from minus 95 °C to 700 °C, well depths from 89 mm to 203 mm, and a typical load of 1 to 3 RTD probes or up to 36 sheathed thermocouples. Higher still, the WIKA CTD9100 reaches 1100 °C, with ±3 K accuracy."),
    INFOGRAPHIC,
    h2("specs", "Reading a Dry Block Calibrator Specification"),
    p("EURAMET guide cg 13 lists what a block calibrator is tested for: axial homogeneity, the difference between borings, loading effect, stability over time and heat conduction. Beamex explains these terms in its article on " + ext("https://blog.beamex.com/uncertainty-components-temperature-calibration-dry-block", "uncertainty components of a dry block") + ". The Fluke 9142 field block shows typical values:"),
    table(["Parameter", "Fluke 9142 value"], [
        ["Range", "minus 25 °C to 150 °C"],
        ["Display accuracy", "±0.2 °C"],
        ["Stability", "±0.01 °C"],
        ["Axial uniformity (along the bottom 40 mm)", "±0.05 °C"],
        ["Radial uniformity (between holes)", "±0.01 °C"],
        ["Loading effect", "±0.006 °C"],
        ["Well depth", "150 mm"],
    ]),
    p("UKAS document TPS 38, which applies cg 13, asks for stability to be checked over at least 30 minutes. Fluke advises choosing a dry well at least twice as accurate as the sensors under test, and a calibration standard at least four times more accurate than the device being calibrated."),
    h2("insert", "Choosing the Insert"),
    p("Air is a poor conductor, so the gap between probe and hole matters. Isotech, citing the EURAMET guide, says the hole should be no more than 0.5 mm larger than the probe's outside diameter, with typical clearances of 0.2 to 0.5 mm, in its note on " + ext("https://isotech.co.uk/isotech-number-one-for-dry-block-inserts/", "dry block inserts") + ". Beamex warns that a loose boring may stabilise slowly or never reach the insert temperature. Use a multi hole insert drilled for both the reference and the sensor under test, so both sit in the same metal. Keep inserts clean, and do not add oil or other liquids to improve contact."),
    h2("immersion", "Immersion Depth"),
    p("On a short immersion, heat conducted along the sheath pulls the reading toward ambient. Beamex's guide on " + ext("https://blog.beamex.com/how-to-calibrate-temperature-sensors", "how to calibrate temperature sensors") + " gives the EURAMET rule for dry blocks: immerse at least 15 times the sensor diameter plus the length of the sensing element. For example, a 6 mm probe with a 40 mm element needs 130 mm. In a stirred bath, 5 diameters plus the element length is enough for 1% accuracy."),
    svg(_diag, "Dry block cross section: the reference probe and the sensor under test sit side by side in a close fitting insert, with their sensing elements in the homogeneous zone near the bottom and the control sensor in the block body", 380),
    p("Fluke warns that a 2 inch sensor in a 6 inch well can read up to 10 °C wrong. For short probes, compare against a reference of similar size at the same depth instead of trusting the block display. A quick test for stem conduction: raise the probe 10 mm, let it settle and read again. If the reading moves toward ambient, the immersion is not enough."),
    dyk("The homogeneous zone of a dry block is typically only 40 to 60 mm deep, at the bottom of the insert. That is why Beamex recommends aligning the middle of the reference element with the middle of the element under test."),
    h2("reference", "Internal vs External Reference"),
    p("The internal control sensor sits in the block body, not in the insert, so it does not see the gradient between block and insert or the cooling effect of the probes. An external reference probe placed in the insert next to the sensor under test does. Fluke's work on " + ext("https://www.fluke.com/en/learn/blog/temperature-calibration/dry-well-thermometer-calibrators", "dry well calibrator testing") + " measured a loading error of ±0.100 °C when reading the block display and ±0.002 °C with an external SPRT. Fluke also says an external reference can improve dry block accuracy more than five times. In addition, only the probe then needs recalibration, though the axial gradient must still be checked."),
    h2("procedure", "Step by Step Procedure"),
    checklist([
        ("Plan the points", "Choose 3 to 5 points across the range the sensor is used over. Avoid running an RTD at the top of its range, which can cause drift."),
        ("Fit the insert", "Use the hole sizes that match the probes and confirm the immersion depth."),
        ("Set the first point and wait", "Read only when both the reference and the sensor under test are stable. The block display shows the block body, not the insert."),
        ("Record as found readings", "Write down reference, sensor and error at every point before any adjustment."),
        ("Adjust if needed", "Trim the transmitter or instrument, or enter new coefficients."),
        ("Record as left readings", "Repeat the points and keep both sets on the certificate."),
    ]),
    p("Beamex shows why waiting matters: after a step from 10 °C to 150 °C, a reading taken at 10 minutes was about 85 °C wrong and still about 20 °C wrong at 15 minutes. Keep RTD excitation at 2 mA or less to limit self heating. Our guide to " + link("/temperature-sensor-response-time", "temperature sensor response time") + " explains why thicker probes take longer to settle."),
    h2("loop", "Calibrating a Transmitter Loop"),
    p("To check the whole loop, place the RTD in the block, read the transmitter's mA output with a loop calibrator and compare it with the reference. Fluke gives the error as percent of span = ((I − 4) ÷ 16 − T ÷ Tspan) × 100. For example, on a 0 to 150 °C transmitter with the block at 75 °C, an output of 12.08 mA gives (8.08 ÷ 16 − 0.5) × 100 = 0.5% of span. The " + ext("https://zentacalculator.com/engineering/calibration-error/", "calibration error calculator") + " shows how much of your tolerance each as found reading uses, and the " + ext("https://zentacalculator.com/engineering/five-point-calibration/", "five point calibration calculator") + " builds the 0, 25, 50, 75 and 100% test table."),
    p("Fluke's article on " + ext("https://www.fluke.com/en-gb/learn/blog/calibration/eliminating-sensor-error-in-temperature-controll-loop-calibrations", "eliminating sensor error in loop calibrations") + " shows the gain from matching: a standard RTD and transmitter with ±1.06 °C total error dropped to ±0.23 °C once the sensor's own coefficients were loaded into the transmitter. Our " + link("/temperature-transmitter-basics", "temperature transmitter guide") + " covers ranging and wiring, and SWME supplies " + link("/temperature-transmitters", "temperature transmitters") + "."),
    h2("accept", "Setting Pass or Fail Limits"),
    p("For a Pt100, IEC 60751 sets the tolerance. Class A allows ±(0.15 + 0.002|t|) °C, which is ±0.35 °C at 100 °C. Class B allows ±(0.3 + 0.005|t|) °C, which is ±0.80 °C at 100 °C. With the 4 to 1 rule, checking a class B sensor at 100 °C calls for a reference uncertainty of 0.2 °C or better. The " + ext("https://zentacalculator.com/engineering/pt100-resistance/", "Pt100 resistance calculator") + " gives the resistance you should see at each test point. Our " + link("/how-an-rtd-works", "RTD guide") + " explains the classes in more detail."),
    h2("bath", "Dry Block vs Liquid Bath"),
    twocol([
        ("Dry block", "bi-box", ["Portable and quick to heat", "No fluid to spill or handle", "Needs a close fitting insert for each probe size", "Best for straight probes of known diameter"]),
        ("Liquid bath", "bi-water", ["Better stability and uniformity", "Less sensitive to loading", "Takes dial thermometers, transmitter heads and odd shapes", "Heavier, with fluid to manage"]),
    ]),
    p("For infrared thermometers, an infrared calibrator such as the Fluke 4180 covers minus 15 °C to 120 °C with a 152.4 mm target. For more background, browse these " + ext("https://www.instrumentationblog.in/category/process-instrumentation/calibration/", "calibration articles") + "."),
    h2("mistakes", "Common Mistakes to Avoid"),
    mistakes([
        ("Reading before the sensor has settled.", "Minutes too early can mean tens of degrees of error."),
        ("Using the block display as the reference for short probes.", "Use an external reference of similar size at the same depth."),
        ("Probe in an oversized hole.", "The air gap slows the response and may stop the probe reaching block temperature."),
        ("Calibrating the transmitter but not the sensor.", "Put the sensor in the block so the whole loop is checked."),
    ]),
    h2("faq", "Frequently Asked Questions"),
    faq([
        ("How deep should the probe go in a dry block calibrator?", "At least 15 times the probe diameter plus the element length, per EURAMET as quoted by Beamex and Fluke."),
        ("Can I use thermal paste or oil in the insert?", "Manufacturers advise against oil. Use an insert with holes no more than 0.5 mm larger than the probe."),
        ("How many test points do I need?", "Beamex suggests 3 to 5 points across the range the sensor is used over."),
    ]),
]
