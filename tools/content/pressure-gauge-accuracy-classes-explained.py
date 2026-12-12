META = {
    "category": "pressure-measurement-guides",
    "title": "Pressure Gauge Accuracy Classes Explained: EN 837 and ASME B40.100",
    "keyword": "pressure gauge accuracy class",
    "subtitle": "What class 1.0 or Grade A really allows, how error as a percent of span turns into bar at your working point, the temperature effect, and how to pick a range and a test standard",
    "meta_title": "Pressure Gauge Accuracy Classes: EN 837 vs ASME",
    "meta_description": "Pressure gauge accuracy class explained: EN 837 classes, ASME B40.100 grades, percent of span vs reading, temperature error, range choice and test gauges.",
    "summary": "How EN 837 classes and ASME B40.100 grades define the error a pressure gauge may show, and how to turn that into a real tolerance at your working pressure.",
    "card_title": "Pressure Gauge Accuracy Classes Explained",
    "author": "SWME Technical Staff",
    "published": "2026-12-02",
    "status": "published",
    "sort_order": 11,
    "thumbnail": "thumbnail.webp",
    "infographic": {
        "layout": "steps",
        "title": "From Accuracy Class to Real Tolerance",
        "alt": "Infographic in four steps showing how to turn a pressure gauge accuracy class into a tolerance: take the span, apply the class, check where the reading sits on the scale, then add the temperature effect",
        "steps": [
            ["Take the span", "Class and grade figures are a percent of the full scale range, not of the reading."],
            ["Apply the class", "Class 1.6 on a 0 to 10 bar gauge allows ±0.16 bar anywhere on the dial."],
            ["Check the scale position", "ASME Grades A to C allow more error in the first and last quarter than in the middle half."],
            ["Add temperature", "Away from 20 °C a typical EN 837 gauge can drift a further 0.4% of span for every 10 K."],
        ],
    },
}

_C = "#5f3dc4"
_T = "#3b2a8c"


def _t(x, y, s, size=13, w="700", fill=_T, anchor="middle"):
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{size}" font-weight="{w}" fill="{fill}">{s}</text>'


# x: 0% of scale at 100, 100% at 700 (6 px per %). y: zero error at 190, 1% of span = 40 px
def _x(pct):
    return 100 + pct * 6


_band = (
    f'<polygon points="{_x(0)},110 {_x(25)},110 {_x(25)},150 {_x(75)},150 {_x(75)},110 {_x(100)},110 '
    f'{_x(100)},270 {_x(75)},270 {_x(75)},230 {_x(25)},230 {_x(25)},270 {_x(0)},270" fill="#ece8fb" stroke="{_C}" stroke-width="2"/>'
)

_diag = (
    _band
    + f'<rect x="{_x(0)}" y="150" width="600" height="80" fill="none" stroke="#e67700" stroke-width="2.5" stroke-dasharray="8,5"/>'
    + f'<line x1="{_x(0)}" y1="190" x2="{_x(100)}" y2="190" stroke="#495057" stroke-width="1.5"/>'
    + "".join(f'<line x1="{_x(p)}" y1="270" x2="{_x(p)}" y2="282" stroke="#495057" stroke-width="1.5"/>'
              + _t(_x(p), 300, f"{p}%", 12, "600", "#495057") for p in (0, 25, 50, 75, 100))
    + _t(400, 325, "Position on the dial, percent of full scale", 13, "700", "#495057")
    # y labels
    + _t(90, 115, "±2%", 12, "700", _T, "end")
    + _t(90, 155, "±1%", 12, "700", _T, "end")
    + _t(90, 195, "0", 12, "700", "#495057", "end")
    # zone labels
    + _t(_x(12.5), 132, "First quarter", 12, "700", _T)
    + _t(_x(12.5), 212, "±2% of span", 12, "600", _T)
    + _t(_x(50), 182, "Middle half", 12, "700", _T)
    + _t(_x(50), 212, "±1% of span", 12, "600", _T)
    + _t(_x(87.5), 132, "Last quarter", 12, "700", _T)
    + _t(_x(87.5), 212, "±2% of span", 12, "600", _T)
    # legend
    + f'<rect x="120" y="28" width="26" height="14" fill="#ece8fb" stroke="{_C}" stroke-width="2"/>'
    + _t(156, 40, "ASME B40.100 Grade A: permitted error band", 13, "700", _T, "start")
    + f'<line x1="120" y1="66" x2="146" y2="66" stroke="#e67700" stroke-width="2.5" stroke-dasharray="8,5"/>'
    + _t(156, 71, "EN 837 class 1.0: ±1% of span over the whole scale", 13, "700", "#a35400", "start")
)

_embed = (
    '<div class="my-4"><iframe src="https://zentacalculator.com/embed/engineering/instrument-accuracy/" '
    'title="Instrument Accuracy Calculator (% of Span vs % of Reading)" width="100%" height="640" loading="lazy" '
    'style="border:1px solid #e2e5ee;border-radius:12px;max-width:720px;"></iframe>'
    '<p>' + ext_nf("https://zentacalculator.com/engineering/instrument-accuracy/", "Instrument Accuracy Calculator (% of Span vs % of Reading)")
    + ' by ' + ext_nf("https://zentacalculator.com/", "Zenta Calculator") + '</p></div>'
)

BODY = [
    takeaways([
        "A pressure gauge accuracy class is a plus or minus percent of the full scale range, so the error in bar is the same at every point on the dial.",
        "EN 837 classes run 0.1, 0.25, 0.6, 1, 1.6, 2.5 and 4. ASME B40.100 grades run from 4A (0.1%) to D (5%).",
        "ASME Grades A, B and C are tighter in the middle half of the scale, which is one reason to run the gauge at 25 to 75% of its range.",
        "Ambient temperature adds error: about 0.4% of span per 10 K away from 20 °C on a typical EN 837 gauge.",
    ]),
    p("The <strong>pressure gauge accuracy class</strong> on a dial tells you how far the pointer may sit from the true pressure. The figure is a percent of span, not of reading, and EN 837 and ASME B40.100 define it differently. SWME supplies " + link("/pressure-gauges", "pressure gauges") + " built to both standards."),
    toc([("class", "What the accuracy class means"), ("en837", "EN 837 classes"), ("asme", "ASME B40.100 grades"),
         ("example", "Worked example"), ("range", "Choosing the range"), ("temp", "Temperature effect"),
         ("test", "Test gauges and calibration"), ("dial", "Reading the dial"), ("mistakes", "Common mistakes"), ("faq", "FAQ")]),
    h2("class", "What a Pressure Gauge Accuracy Class Means"),
    p("WIKA defines the class as the permissible deviation of the display in percent of the full scale value, and gives the example of a 0 to 100 psi gauge at ±1.0%, where a true 50 psi may read anywhere from 49 to 51 psi. The ±1 psi holds at 10 psi and at 90 psi alike, so as pressure falls the error grows as a share of the reading."),
    INFOGRAPHIC,
    h2("en837", "EN 837 Accuracy Classes"),
    p("EN 837 has three parts: Part 1 covers Bourdon tube gauges, Part 2 selection and installation, and Part 3 diaphragm and capsule gauges. The " + ext("https://knowledge.bsigroup.com/products/pressure-gauges-bourdon-tube-pressure-gauges-dimensions-metrology-requirements-and-testing?version=standard", "EN 837 Part 1 listing at BSI") + " covers nominal sizes 40 to 250 and ranges up to 1600 bar, for industrial and test gauges."),
    p("WIKA data sheet IN 00.02 lists the classes 0.1, 0.25, 0.6, 1, 1.6, 2.5 and 4. Class 1.6 means ±1.6% of the scale range, at a reference temperature of 20 °C. With a pointer stop the class applies from 10 to 100% of the scale; with a free zero it applies from 0 to 100%. Dial size limits the class you can buy: one WIKA stainless steel family is class 1.6 at NS 63 and class 1.0 at NS 100 and NS 160."),
    h2("asme", "ASME B40.100 Accuracy Grades"),
    p("ASME grades 4A to 1A hold one tolerance across the whole dial. Grades A to D split the scale into quarters and a middle half, and for Grades A to C the middle half is tighter, as Ashcroft notes. The full list below is from Boshart's note on " + ext("https://support.boshart.com/what-is-3-2-3-gauge-accuracy-and-how-is-it-different-from-full-scale-accuracy", "split scale gauge accuracy") + "."),
    table(["ASME grade", "First quarter", "Middle half", "Last quarter", "Typical use"], [
        ["4A", "±0.1%", "±0.1%", "±0.1%", "Reference grade test instruments"],
        ["3A", "±0.25%", "±0.25%", "±0.25%", "High accuracy test gauges"],
        ["2A", "±0.5%", "±0.5%", "±0.5%", "Process"],
        ["1A", "±1%", "±1%", "±1%", "Process"],
        ["A", "±2%", "±1%", "±2%", "Industrial"],
        ["B", "±3%", "±2%", "±3%", "General purpose"],
        ["C", "±4%", "±3%", "±4%", "General purpose"],
        ["D", "±5%", "±5%", "±5%", "General purpose"],
    ]),
    p("Percentages are of span. Uses for 4A and 3A are from Ashcroft's article on " + ext("https://blog.ashcroft.com/what-are-asme-accuracy-grades-for-mechanical-pressure-gauges", "ASME accuracy grades for mechanical gauges") + "; the rest follow the bands in its selection guide."),
    svg(_diag, "ASME B40.100 Grade A allows ±2% of span in the first and last quarter and ±1% in the middle half, while EN 837 class 1.0 allows ±1% of span over the whole scale", 340),
    p("Ashcroft's comparison of " + ext("https://blog.ashcroft.com/asme-vs-en-standards", "ASME B40.100 and EN 837") + " notes that a 3½ inch ASME gauge is about the size of a 100 mm EN gauge, and a 6 inch one about the size of 160 mm. Some gauges carry both ratings: WIKA lists NS 100 and NS 160 as EN class 1.0 and ASME Grade 1A, and NS 63 as class 1.6 and Grade A."),
    twocol([
        ("EN 837", "bi-rulers", ["Classes 0.1 to 4", "One tolerance over the full scale", "Nominal size is the case diameter in mm", "Reference temperature 20 °C"]),
        ("ASME B40.100", "bi-speedometer2", ["Grades 4A to D", "Grades A to C are tighter in the middle half", "Nominal size is the dial diameter in inches", "Reference ambient 68 °F (20 °C)"]),
    ]),
    h2("example", "Worked Example: Class 1.6 on 0 to 10 bar"),
    p("Take a class 1.6 gauge with a 0 to 10 bar range. The permitted error is 1.6% × 10 bar = ±0.16 bar at any point on the dial. At 8 bar that is ±2% of the reading. At 5 bar it is ±3.2% of the reading, and at 2 bar it reaches ±8%."),
    p("On the same 5 bar process, a class 1.0 gauge on 0 to 10 bar allows ±0.10 bar, and a class 1.6 gauge on 0 to 25 bar allows ±0.40 bar. Use the calculator below to get the error band in units and as a percent of reading for your own range, reading and class."),
    _embed,
    h2("range", "Choosing the Range to Protect Accuracy"),
    p("Ashcroft's guide to " + ext("https://blog.ashcroft.com/select-pressure-gauge-range", "selecting a pressure gauge range") + " says operating pressure should sit at 25 to 75% of the scale, with the range about twice the operating pressure so that normal pressure shows near 12 o'clock. Where the pressure pulsates, the maximum operating pressure should not exceed 50% of full scale. "),
    p("Our " + link("/how-to-select-a-pressure-gauge", "pressure gauge selection guide") + " covers the other choices, and the " + link("/pressure-gauge-snubbers-siphons-and-gauge-valves", "snubbers and siphons guide") + " covers pulsating service."),
    dyk("Under EN 837, a serial number on the dial is mandatory for class 0.1 and 0.25 gauges and optional for classes 0.6 to 4."),
    h2("temp", "Temperature Effect on Accuracy"),
    p("The class holds only at the reference temperature. A WIKA EN 837 data sheet gives a temperature error of up to ±0.4% of full scale per 10 °C away from +20 °C, and a WIKA gauge built to ASME B40.100 quotes ±0.4% of span for every 18 °F (10 K). For example, a class 1.0 gauge at 50 °C ambient is 30 K away from reference, which can add up to ±1.2% of span on top of the class."),
    p("Ashcroft's note on " + ext("https://blog.ashcroft.com/temperature-effects-pressure-gauges", "temperature effects on pressure gauges") + " says a temperature compensated movement cuts the error to under 0.005% per °F. A WIKA class 0.1 test gauge quotes ±0.1% of full scale per 10 K."),
    h2("test", "Test Gauges and Calibration"),
    p("Ashcroft's selection guide recommends a reference standard at least four times more accurate than the gauge under test. A 0 to 100 psi gauge at ±1% (±1.0 psi) therefore needs a standard of ±0.25 psi or better. The same guide groups accuracy by use:"),
    rows([
        ("±0.25% of span or better", "Test and measurement. Test gauges and standards run ±0.25% to ±0.05% of span."),
        ("±0.5 to ±1.0%", "Process gauges."),
        ("±1.6 to ±2.5%", "Industrial gauges of mid accuracy."),
        ("±3.0% or more", "General purpose gauges."),
    ], "Accuracy bands by use"),
    p("When you calibrate, take readings with pressure rising and falling, because hysteresis makes the output depend on the history of past inputs, as Beamex explains in its note on " + ext("https://blog.beamex.com/hysteresis-in-pressure-calibration", "hysteresis in pressure calibration") + ". Beamex also notes that a 5° change in mounting position typically may shift the reading by up to half the class, so calibrate in the service position. Our step by step " + link("/how-to-calibrate-a-pressure-gauge", "pressure gauge calibration guide") + " covers the procedure, and the " + ext("https://zentacalculator.com/engineering/calibration-error/", "calibration error calculator") + " tells you how much of the tolerance each as found reading uses. SWME also supplies " + link("/test-calibration", "test and calibration equipment") + "."),
    h2("dial", "Reading the Class on the Dial"),
    p("Under EN 837 the class is printed on the dial, for example 0.6. A guide to " + ext("https://instrumentationtools.com/pressure-gauge-dial/", "EN 837 dial markings") + " adds that gauges of class 0.1, 0.25 or 0.6 that are accurate only for gas or only for liquid must be marked to say so. Digital gauges are graded under ASME B40.7 instead; our " + link("/digital-vs-analog-pressure-gauges", "digital vs analog pressure gauge guide") + " compares the two."),
    h2("mistakes", "Common Mistakes to Avoid"),
    mistakes([
        ("Reading the class as a percent of reading.", "It is a percent of span, so the error in bar is fixed and the relative error grows at low pressure."),
        ("Oversizing the range.", "A 0 to 25 bar gauge on a 5 bar line allows 2.5 times the error of a 0 to 10 bar gauge of the same class."),
        ("Ignoring ambient temperature.", "A hot skid in summer can add more error than the class itself."),
        ("Calibrating with a reference that is too close in accuracy.", "Keep at least a 4 to 1 ratio between the standard and the gauge."),
    ]),
    p("For more background, browse these " + ext("https://www.instrumentationblog.in/category/process-instrumentation/pressure-measurement/", "pressure measurement articles") + "."),
    h2("faq", "Frequently Asked Questions"),
    faq([
        ("Is EN 837 class 1.0 the same as ASME Grade 1A?", "Both allow ±1% of span over the whole scale, and WIKA dual rates some gauges that way. Grade A allows ±2% in the first and last quarter."),
        ("Which pressure gauge accuracy class do I need for a test gauge?", "Ashcroft groups ±0.25% of span or better as test and measurement, and recommends the standard be at least four times more accurate than the gauge you test."),
        ("Does the class apply near zero?", "Under EN 837 a gauge with a pointer stop is held to its class from 10 to 100% of scale. Without a stop it applies from 0 to 100%."),
    ]),
]
