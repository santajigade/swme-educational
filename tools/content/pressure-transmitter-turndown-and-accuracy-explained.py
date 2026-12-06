META = {
    "category": "pressure-measurement-guides",
    "title": "Pressure Transmitter Turndown and Accuracy Explained, with Datasheet Formulas",
    "keyword": "pressure transmitter turndown",
    "subtitle": "What URL, LRL, span and turndown mean, how manufacturers state accuracy once a transmitter is turned down, a worked example from a real datasheet and how to add up total probable error",
    "meta_title": "Pressure Transmitter Turndown and Accuracy Explained",
    "meta_description": "Pressure transmitter turndown explained: URL, span, datasheet accuracy formulas from ABB and Yokogawa, a worked example and total probable error by RSS.",
    "summary": "How turning a transmitter down to a small span changes its accuracy, read from real datasheet formulas, with a worked example and total probable error.",
    "card_title": "Pressure Transmitter Turndown and Accuracy",
    "author": "SWME Technical Staff",
    "published": "2026-12-06",
    "status": "published",
    "sort_order": 14,
    "thumbnail": "thumbnail.webp",
    "infographic": {
        "layout": "flow",
        "title": "From Sensor Limit to Real Accuracy",
        "alt": "Infographic in four steps: a Yokogawa EJX110S M capsule has a 100 kPa URL, it is calibrated 0 to 10 kPa for a 10 to 1 turndown, its reference accuracy of 0.035 percent of span holds down to a 5 kPa span, and adding temperature and static pressure effects by root sum square gives about 0.15 percent of span",
        "steps": [
            ["Sensor limit", "The M capsule has a URL of 100 kPa."],
            ["Calibrated span", "Set 0 to 10 kPa, so turndown is 100 ÷ 10 = 10:1."],
            ["Reference accuracy", "±0.035% of span holds down to a 5 kPa span (20:1)."],
            ["Real accuracy", "Add temperature and static pressure by RSS: about ±0.15% of span."],
        ],
    },
}

_C = "#5f3dc4"
_T = "#3b2a8c"
_G = "#868e96"


def _t(x, y, s, size=13, w="400", fill="#343a40", anchor="middle", extra=""):
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{size}" font-weight="{w}" fill="{fill}"{extra}>{s}</text>'


def _x(td):
    return 90 + td * 6.5


def _y(acc):
    return 330 - acc * 433.33


_grid = "".join(
    f'<line x1="90" y1="{_y(a):.1f}" x2="740" y2="{_y(a):.1f}" stroke="#e9ecef" stroke-width="1"/>'
    + _t(82, _y(a) + 4, f"{a:.1f}", 12, "400", "#495057", "end")
    for a in (0.1, 0.2, 0.3, 0.4, 0.5, 0.6)
) + "".join(
    f'<line x1="{_x(t):.1f}" y1="330" x2="{_x(t):.1f}" y2="336" stroke="#495057" stroke-width="1"/>'
    + _t(_x(t), 352, f"{t}:1" if t else "0", 12, "400", "#495057")
    for t in (0, 10, 20, 30, 40, 50, 60, 70, 80, 90, 100)
)

_abb = [(1, 0.06), (10, 0.06), (100, 0.6)]
_yok = [(1, 0.035), (20, 0.035), (100, 0.175)]


def _pl(pts, col, dash=""):
    s = " ".join(f"{_x(t):.1f},{_y(a):.1f}" for t, a in pts)
    return f'<polyline points="{s}" fill="none" stroke="{col}" stroke-width="3"{dash}/>'


_chart = (
    _grid
    + '<line x1="90" y1="330" x2="740" y2="330" stroke="#495057" stroke-width="1.5"/>'
    + '<line x1="90" y1="330" x2="90" y2="50" stroke="#495057" stroke-width="1.5"/>'
    + _t(82, 334, "0", 12, "400", "#495057", "end")
    + _t(415, 378, "Turndown (URL ÷ calibrated span)", 13, "700", "#343a40")
    + _t(30, 190, "Reference accuracy, ± % of span", 13, "700", "#343a40", "middle", ' transform="rotate(270 30 190)"')
    + _pl(_abb, _C)
    + _pl(_yok, "#e67700")
    + f'<circle cx="{_x(10):.1f}" cy="{_y(0.06):.1f}" r="5" fill="{_C}"/>'
    + f'<circle cx="{_x(20):.1f}" cy="{_y(0.035):.1f}" r="5" fill="#e67700"/>'
    + f'<circle cx="{_x(50):.1f}" cy="{_y(0.30):.1f}" r="5" fill="{_C}"/>'
    + _t(_x(50) - 10, _y(0.30) - 12, "50:1 gives ±0.30%", 12, "700", _T, "end")
    + f'<line x1="{_x(10):.1f}" y1="{_y(0.06) - 6:.1f}" x2="{_x(10) + 6:.1f}" y2="246" stroke="{_C}" stroke-width="1"/>'
    + _t(_x(10) + 8, 240, "ABB knee at 10:1", 12, "700", _T, "start")
    + _t(_x(20) + 8, 290, "Yokogawa knee at 20:1", 12, "700", "#a35400", "start")
    # legend
    + '<rect x="110" y="62" width="300" height="62" rx="8" fill="#fff" stroke="#dee2e6"/>'
    + f'<line x1="124" y1="84" x2="154" y2="84" stroke="{_C}" stroke-width="3"/>'
    + _t(162, 88, "ABB 266DSH, sensors F to P", 12, "400", "#343a40", "start")
    + '<line x1="124" y1="108" x2="154" y2="108" stroke="#e67700" stroke-width="3"/>'
    + _t(162, 112, "Yokogawa EJX110S, M capsule", 12, "400", "#343a40", "start")
    + _t(_x(100) - 4, _y(0.6) - 10, "±0.60%", 12, "700", _T, "end")
    + _t(_x(100) - 4, _y(0.175) - 10, "±0.175%", 12, "700", "#a35400", "end")
)

BODY = [
    takeaways([
        "Turndown is the upper range limit (URL) divided by the calibrated span. A 100 kPa sensor set to 0 to 10 kPa runs at 10:1.",
        "Reference accuracy is quoted in percent of span and holds only down to a stated turndown. Beyond that, datasheets switch to a formula that grows with URL ÷ span.",
        "Temperature and stability errors are partly fixed in percent of URL, so they grow as a share of a small span.",
        "Compare transmitters on total probable error, the root sum square of reference accuracy, ambient temperature effect and static pressure effect.",
    ]),
    p("<strong>Pressure transmitter turndown</strong> is how far you shrink the calibrated span below the sensor's full range. It decides how much of the headline accuracy you actually get, because datasheet accuracy only holds near full range. SWME supplies " + link("/pressure-transmitters", "pressure transmitters") + " and " + link("/differential-pressure-transmitters", "differential pressure transmitters") + ". The formulas below are taken from published manufacturer datasheets."),
    toc([("terms", "URL, LRL, span and turndown"), ("effect", "How pressure transmitter turndown affects accuracy"),
         ("datasheets", "Reading datasheet formulas"), ("example", "Worked example"), ("tpe", "Total probable error"),
         ("select", "Choosing range and turndown"), ("mistakes", "Common mistakes"), ("faq", "FAQ")]),
    h2("terms", "URL, LRL, Span and Turndown"),
    rows([
        ("URL and LRL", "The upper and lower range limits: the highest and lowest pressure the sensor was designed to measure."),
        ("URV and LRV", "The upper and lower range values you set at calibration. On a 4 to 20 mA output, the LRV gives 4 mA and the URV gives 20 mA."),
        ("Calibrated span", "URV minus LRV."),
        ("Turndown", "URL divided by the calibrated span. Fuji Electric gives it as URL over the minimum calibrated span when quoting a sensor's limit."),
    ], "Terms used in every datasheet"),
    p("The control.com textbook on " + ext("https://control.com/textbook/instrument-calibration/instrument-turndown/", "instrument turndown") + " gives a simple case: a 0 to 1000 PSI unit with a 20:1 limit cannot be ranged 50 to 90 PSI, because that 40 PSI span is below its 50 PSI minimum. It also notes that accuracy generally gets worse the further an instrument is turned down. Our guide on " + link("/what-is-a-pressure-transmitter", "what a pressure transmitter is") + " covers the sensor basics."),
    h2("effect", "How Pressure Transmitter Turndown Affects Accuracy"),
    p("Reference accuracy is a percentage of the calibrated span. Emerson and Yokogawa both state that it covers terminal based linearity, hysteresis and repeatability. Some errors stay roughly fixed in pressure units, so manufacturers write them as a percent of URL. Divide a fixed error by a smaller span and its share rises, which is why pressure transmitter turndown costs accuracy."),
    INFOGRAPHIC,
    p("So each datasheet has a knee: above a given span accuracy is a flat percent of span, and below it the figure grows with URL ÷ span."),
    svg(_chart, "Reference accuracy against turndown from two datasheets: ABB 266DSH holds ±0.06% of span to 10:1 and then follows ±(0.006 × TD)%, while the Yokogawa EJX110S M capsule holds ±0.035% to 20:1 and then follows ±(0.00175 × URL/span)%", 390),
    h2("datasheets", "Reading Datasheet Formulas"),
    table(["Transmitter", "Flat accuracy", "Knee", "Formula past the knee"], [
        ["ABB 266DSH, sensors F to P", "±0.06% of calibrated span", "10:1", "±(0.006 × TD)% from 10:1 to 100:1"],
        ["Yokogawa EJX110S, M capsule (URL 100 kPa)", "±0.035% of span", "5 kPa span, which is 20:1", "±(0.00175 × URL/span)%"],
        ["Siemens SITRANS P DS III, DP (FI 01 catalogue, 2009)", "≤ 0.075%", "r = 10", "≤ (0.0029 × r + 0.071)% for 10 &lt; r ≤ 30"],
        ["Rosemount 3051C, ranges 2 to 4", "±0.04% of span", "10:1", "Separate equation in the data sheet for spans less than 10:1"],
    ]),
    p("The Siemens r is maximum span ÷ set span, the same idea as turndown. The " + ext("https://library.e.abb.com/public/f0fc555c818b4db7b60e3ad68f96f4df/DS_266DSH-EN_S_04_2023.pdf", "ABB 266DSH data sheet") + " gives sensor F a URL of 40 kPa and a minimum span of 0.4 kPa, its 100:1 limit, and tells you to select the sensor code with the lowest turndown possible."),
    p("Yokogawa adds a warning in its " + ext("https://www.yokogawa.com/us/library/resources/faqs/what-is-the-reference-accuracy-span-of-the-eja110e-and-the-eja115e/", "answer on reference accuracy") + ": the figure excludes temperature and static pressure effects and is commonly misused to compare transmitters."),
    h2("example", "Worked Example: Yokogawa EJX110S at Three Spans"),
    p("Take the M capsule from the " + ext("https://web-material3.yokogawa.com/GS01C33C10-01EN.pdf", "EJX110S general specifications") + ", URL 100 kPa. Per 28 °C change the ambient effect is ±(0.04% span + 0.009% URL); per 6.9 MPa static pressure change the span effect is ±0.075% of span. Multiply 0.009 by the turndown to put the URL term in percent of span."),
    p("At 10:1 (0 to 10 kPa), reference accuracy is ±0.035% because 10 kPa is above the 5 kPa knee. The temperature term is 0.04 + 0.009 × 10 = 0.13%. Total probable error is √(0.035² + 0.13² + 0.075²) = ±0.15% of span, or about 0.015 kPa."),
    p("At 50:1 (0 to 2 kPa), reference accuracy becomes 0.00175 × 50 = ±0.0875%. The temperature term is 0.04 + 0.009 × 50 = 0.49%. Total probable error is √(0.0875² + 0.49² + 0.075²) = ±0.50% of span."),
    table(["Turndown", "Span", "Reference", "Ambient, 28 °C", "Static span, 6.9 MPa", "TPE, % of span"], [
        ["5:1", "0 to 20 kPa", "±0.035%", "±0.085%", "±0.075%", "±0.12%"],
        ["10:1", "0 to 10 kPa", "±0.035%", "±0.13%", "±0.075%", "±0.15%"],
        ["50:1", "0 to 2 kPa", "±0.0875%", "±0.49%", "±0.075%", "±0.50%"],
    ]),
    p("The 5:1 row matches the ±0.12% of span Yokogawa publishes as total probable error for 1:1 to 5:1. At 50:1 the temperature term, not reference accuracy, sets the result. The " + ext("https://zentacalculator.com/engineering/instrument-accuracy/", "instrument accuracy calculator") + " turns any percent of span figure into an error band in kPa and a percent of reading at your operating point."),
    h2("tpe", "Total Probable Error"),
    p("Fuji Electric explains " + ext("https://www.fujielectric.fr/en/blog/how-calculate-accuracy-pressure-transmitter-and-what-total-probable-error/", "total probable error for pressure transmitters") + " as ±√(E1² + E2² + E3²): reference accuracy, ambient temperature effect and static pressure effect. Its FKC example, 0 to 100 mbar on a 320 mbar cell with a 28 °C swing and 69 bar static pressure, gives ±0.179 mbar."),
    dyk("The Rosemount 3051 data sheet changes the ambient temperature effect with turndown. For ranges 2 to 5 it is ±(0.0125% URL + 0.0625% span) per 28 °C from 1:1 to 5:1, then doubles to ±(0.025% URL + 0.125% span) from 5:1 to 150:1. Its total performance figure of ±0.14% of span is stated for 1:1 to 5:1 rangedown only."),
    p("Emerson uses the same root sum square in its " + ext("https://d1-live.emerson.com/documents/automation/technical-note-how-to-calculate-pressure-transmitter-calibration-intervals-en-7432098.pdf", "technical note on calibration intervals") + ". A Rosemount 3051S Ultra range 3 sensor (1000 inH2O URL) ranged to 250 inH2O at a ±50 °F change and 1400 psig gives ±0.155% of span, or 0.387 inH2O. With 1.25 inH2O allowed and stability of 0.00833 inH2O per month, the interval is (1.25 minus 0.387) ÷ 0.00833 = 104 months. Our " + link("/how-to-calibrate-a-pressure-transmitter", "pressure transmitter calibration guide") + " covers the test, and these " + ext("https://www.instrumentationblog.in/category/process-instrumentation/calibration/", "calibration procedures and checklists") + " cover other instruments."),
    h2("select", "Choosing Range and Turndown"),
    twocol([
        ("Low turndown, near full range", "bi-check2-circle", [
            "Flat reference accuracy applies",
            "URL based temperature and stability terms stay small",
            "Datasheet total performance figures, often quoted to 5:1, apply",
        ]),
        ("High turndown, small span", "bi-exclamation-triangle", [
            "Past the knee, accuracy grows with URL ÷ span",
            "Temperature effect can dominate the total",
            "Stability in % of URL eats into the span",
        ]),
    ]),
    p("Stability is quoted in percent of URL too: ±0.1% per 20 years for most EJX110S capsules, ±0.15% over ten years for the 266DSH and ±0.2% over 10 years for 3051C ranges 2 to 5. At 10:1 pressure transmitter turndown, that 3051C figure becomes 2% of span."),
    checklist([
        ("Fix the range", "Normal, minimum and maximum pressure, plus static pressure on a DP cell."),
        ("Pick the smallest sensor", "The lowest turndown that still covers the maximum."),
        ("Find the knee", "Is your span above the datasheet threshold?"),
        ("Work out TPE", "Root sum square at your actual pressure transmitter turndown."),
        ("Check stability", "Convert % of URL to % of span and set the calibration interval."),
        ("Mind DP flow", "The square root makes low flow worse again."),
    ]),
    p("The " + ext("https://zentacalculator.com/engineering/turndown-ratio/", "turndown ratio calculator") + " works out the ratio from a maximum and minimum, and our guide to " + link("/flow-meter-accuracy-percent-of-reading-vs-full-scale", "percent of reading versus full scale accuracy") + " shows what a percent of span figure means at low flow. For reference standards, see our " + link("/test-calibration", "test and calibration equipment") + "."),
    h2("mistakes", "Common Mistakes to Avoid"),
    mistakes([
        ("Quoting reference accuracy as installed accuracy.", "It excludes temperature and static pressure effects."),
        ("Ignoring the knee.", "A ±0.06% transmitter at 50:1 is ±0.30% on reference accuracy alone, per the ABB formula."),
        ("Buying the widest range for flexibility.", "A large URL means high turndown and larger URL based errors on a small span."),
        ("Comparing TPE at different conditions.", "Use the same span, temperature change and static pressure for every bid, and state the pressure transmitter turndown."),
    ]),
    h2("faq", "Frequently Asked Questions"),
    faq([
        ("What is a good turndown for a pressure transmitter?", "Most datasheets hold flat accuracy to 10:1 or 20:1 and allow 100:1 or more. Where you can, keep the turndown below the knee."),
        ("Is turndown the same as rangeability?", "Fuji Electric calls them often synonymous: the ratio of the maximum to the minimum span a transmitter can measure accurately."),
        ("Why does temperature error grow at high turndown?", "Part of it is fixed in percent of URL. On the EJX110S M capsule that term is 0.009% of URL, which is 0.45% of a 2 kPa span."),
    ]),
]
