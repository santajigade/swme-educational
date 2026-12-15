META = {
    "category": "gas-detection-guides",
    "title": "Gas Detector Alarm Setpoints Explained",
    "keyword": "gas detector alarm setpoints",
    "subtitle": "Where low and high alarm levels for flammable, oxygen and toxic gases come from, the factory defaults of two common portable detectors, what HSE research recommends and how to set and review setpoints on site",
    "meta_title": "Gas Detector Alarm Setpoints: LEL, O2 and Toxic",
    "meta_description": "Gas detector alarm setpoints explained: 10% and 20% LEL, oxygen 19.5% and 23.5%, H2S and CO levels, HSE RR973 guidance, latching alarms and site review.",
    "summary": "How low and high gas alarm levels are chosen for flammable, oxygen and toxic gases, typical factory defaults, what HSE research report RR973 recommends and a checklist for setting and reviewing them.",
    "card_title": "Gas Detector Alarm Setpoints",
    "author": "SWME Technical Staff",
    "published": "2026-12-15",
    "status": "published",
    "sort_order": 20,
    "thumbnail": "thumbnail.webp",
}

_C = "#2b8a3e"
_TX = "#1f6a2f"


def _x(v, lo, hi, x0=60, x1=740):
    return x0 + (v - lo) / (hi - lo) * (x1 - x0)


def _mark(v, lo, hi, y, label, sub, col, up=True):
    x = _x(v, lo, hi)
    ty = y - 34 if up else y + 50
    sy = y - 18 if up else y + 66
    return (f'<line x1="{x:.0f}" y1="{y - 8}" x2="{x:.0f}" y2="{y + 30}" stroke="{col}" stroke-width="2.5"/>'
            f'<text x="{x:.0f}" y="{ty}" text-anchor="middle" font-size="13" font-weight="700" fill="{col}">{label}</text>'
            f'<text x="{x:.0f}" y="{sy}" text-anchor="middle" font-size="11" fill="#495057">{sub}</text>')


_SVG = (
    f'<text x="60" y="30" font-size="15" font-weight="700" fill="{_TX}">Flammable gas, % LEL</text>'
    f'<rect x="{_x(0,0,100):.0f}" y="80" width="{_x(10,0,100)-60:.0f}" height="22" fill="#d3f9d8"/>'
    f'<rect x="{_x(10,0,100):.0f}" y="80" width="{_x(20,0,100)-_x(10,0,100):.0f}" height="22" fill="#fff3bf"/>'
    f'<rect x="{_x(20,0,100):.0f}" y="80" width="{_x(100,0,100)-_x(20,0,100):.0f}" height="22" fill="#ffe3e3"/>'
    '<rect x="60" y="80" width="680" height="22" fill="none" stroke="#868e96"/>'
    + _mark(10, 0, 100, 80, "10", "Low", "#e67700")
    + _mark(20, 0, 100, 80, "20", "High", "#c92a2a")
    + _mark(60, 0, 100, 80, "60", "One F&amp;G action level", "#862e9c")
    + _mark(100, 0, 100, 80, "100", "LEL", "#212529")
    + '<text x="60" y="140" font-size="12" fill="#495057">0</text>'
    '<text x="400" y="140" text-anchor="middle" font-size="12" fill="#495057">RR973: flammable alarms typically set around 10 to 30% LFL</text>'
    f'<text x="60" y="200" font-size="15" font-weight="700" fill="{_TX}">Oxygen, % by volume</text>'
    f'<rect x="60" y="250" width="{_x(19.5,17,25)-60:.0f}" height="22" fill="#ffe3e3"/>'
    f'<rect x="{_x(19.5,17,25):.0f}" y="250" width="{_x(23.0,17,25)-_x(19.5,17,25):.0f}" height="22" fill="#d3f9d8"/>'
    f'<rect x="{_x(23.0,17,25):.0f}" y="250" width="{740-_x(23.0,17,25):.0f}" height="22" fill="#ffe3e3"/>'
    '<rect x="60" y="250" width="680" height="22" fill="none" stroke="#868e96"/>'
    + _mark(19.0, 17, 25, 250, "19.0", "BS 6164 second level", "#c92a2a", up=False)
    + _mark(19.5, 17, 25, 250, "19.5", "Deficiency low", "#e67700")
    + _mark(23.0, 17, 25, 250, "23.0", "MSA high", "#c92a2a")
    + _mark(23.5, 17, 25, 250, "23.5", "ISC high", "#c92a2a", up=False)
    + '<text x="60" y="310" font-size="12" fill="#495057">17</text>'
    '<text x="740" y="310" text-anchor="end" font-size="12" fill="#495057">25</text>'
    '<text x="400" y="355" text-anchor="middle" font-size="12" fill="#495057">Oxygen alarms work both ways: a falling level warns of deficiency, a rising one of enrichment</text>'
)

BODY = [
    takeaways([
        "Two common portable detectors ship with flammable alarms at 10% LEL (low) and 20% LEL (high), and an oxygen low alarm at 19.5% by volume.",
        "HSE research report RR973 says the occupational exposure limit should be the starting point for toxic alarm levels, and that setpoints should not be fit and forget.",
        "Factory defaults differ: CO low is 25 ppm on one detector and 35 ppm on another, so check what your instrument ships with.",
        "BS EN 45544 part 4 asks for setpoints as low as possible while avoiding false alarms. Drift, interferents and response time all push that balance.",
    ]),
    p("<strong>Gas detector alarm setpoints</strong> decide when people are warned and when the plant acts. Our " + link("/gas-detectors", "gas detectors") + " can be configured to any of the levels discussed here."),
    h2("defaults", "Factory Defaults in Two Portable Detectors"),
    p("Two makers publish the gas detector alarm setpoints their instruments leave the factory with. Both say the alarms are adjustable and that local rules decide the final values."),
    table(["Gas", "MSA ALTAIR 4XR (low / high)", "Industrial Scientific (low / high)", "Unit"],
          [["Flammable", "10 / 20", "10 / 20", "% LEL"],
           ["Oxygen", "19.5 / 23.0", "19.5 / 23.5", "% by volume"],
           ["H2S", "10 / 15", "10 / 20", "ppm"],
           ["CO", "25 / 100", "35 / 70", "ppm"],
           ["SO2", "2 / 5", "2.0 / 4.0", "ppm"],
           ["NO2", "2.5 / 5", "3.0 / 6.0", "ppm"]]),
    p("The " + ext("https://docs.msasafety.com/altair4xr/en-us/ALTAIR%204X%20R%20OPM%2010175896/Factory_set_Alarm_Thresh.htm", "MSA factory alarm table") + " sets every high alarm as latching, so it stays on until acknowledged. Its flammable range is adjustable from 5 to 60% LEL."),
    p("The " + ext("https://www.indsci.com/hubfs/Tip%20Sheets/default-instrument-alarm-settings.pdf", "Industrial Scientific default settings") + " base low alarms on OSHA PEL or NIOSH values and high alarms on twice the OSHA PEL. That explains its CO low of 35 ppm, the 1989 OSHA figure, against the current 50 ppm PEL."),
    h2("flammable", "Flammable Gas Alarms in % LEL"),
    svg(_SVG, "Published alarm levels on two scales. The flammable scale shows the portable defaults and one fixed fire and gas action level; the oxygen scale shows deficiency and enrichment alarms from MSA, Industrial Scientific (ISC) and BS 6164.", 370),
    p("HSE report RR973 says flammable alarms are typically set around 10 to 30% of the lower flammable limit, and that flammable gas detectors are normally set to alarm at 20% methane LFL. For hydrocarbons, typically 10% LEL is the alarm point."),
    p("Fixed systems can go higher for executive action. One " + ext("https://www.instrumentationblog.in/fire-and-gas-system-process-plants/", "fire and gas system overview") + " gives about 20% LEL for warning and 60% LEL for action, with each site setting its own values from hazard studies."),
    h3("Setpoint and response time"),
    p("HSE guidance quoted in RR973 notes that a slower response may be acceptable if the system alarms to evacuate at 10% LEL rather than 25% LEL. A lower setpoint buys time. Our guide to " + link("/lel-and-uel-explained", "LEL and UEL") + " explains the scale, and " + link("/combustible-gas-detector-response-factors", "response factors") + " show why a sensor calibrated on one gas reads another differently."),
    h2("toxic", "Oxygen and Toxic Gas Alarms"),
    h3("Oxygen"),
    p("Oxygen is the one gas with alarms in both directions. Both makers use 19.5% for the deficiency alarm.", "BS 6164 for tunnels, cited in RR973, adds a second deficiency level at 19.0%. Our " + link("/oxygen-deficiency-monitoring", "oxygen deficiency monitoring guide") + " covers where the oxygen goes."),
    h3("H2S and CO"),
    p("Offshore guidance in RR973 sets H2S at 10 ppm for local audible and visual alarms and 15 ppm for a general platform alarm; BS EN ISO 10418 uses the same pair. Portable CO detectors in mines are generally set at 10 ppm, below the 8 hour WEL of 30 ppm."),
    h3("Other published rules"),
    p("BS 6164 sets tunnel toxic alarms at 50% and 100% of the STEL. BS EN 378 part 3 alarms on refrigerants at 25% of the LFL or 50% of the ATEL/ODL. CCPS guidance puts the maximum low alarm at half the IDLH and the maximum high alarm at the IDLH."),
    p("Exposure limits behind these numbers are covered in our guide to " + link("/twa-and-stel-exposure-limits-for-gas-detectors", "TWA and STEL exposure limits") + ", and " + link("/h2s-gas-detection-basics", "H2S gas detection basics") + " covers that gas in detail."),
    h2("actions", "What Each Level Should Trigger"),
    p("The fire and gas overview describes a common pattern for fixed systems. One detector in alarm gives a warning, with a beacon and an operator sent to investigate. A second detector in the same zone confirms the gas and starts executive action such as ESD, ventilation shutdown or deluge."),
    p("That article treats a detector fault as a vote toward action."),
    dyk("RR973 gives a worked case of why two detectors may disagree. Hydrocarbon gas carrying 500 ppm H2S, diluted to 1% in air, contains only 5 ppm H2S, so the flammable detector alarms before the toxic one."),
    h2("review", "Setting and Reviewing Gas Detector Alarm Setpoints"),
    p("RR973 lists 13 factors to weigh. The " + ext("https://www.hse.gov.uk/research/rrpdf/rr973.pdf", "full HSE report") + " and a " + ext("https://ohsonline.com/Articles/2013/06/17/HSE-Reminds-Fixed-Gas-Detector-Users-to-Revisit-Alarm-Settings.aspx", "summary of its findings") + " set them out; the checklist below groups them."),
    checklist([
        ("Start from the limit", "Use the occupational exposure limit, or your company limit, as the starting point for toxic gases."),
        ("Know the detector", "Fixed or portable, point or open path, and how fast it responds, including any sampling delay."),
        ("Know the area", "Whether it is occupied, how hard escape is and how fast gas could build up."),
        ("Know the background", "Normal background variation, interfering gases and gas mixtures all cause spurious alarms."),
        ("Decide the levels", "Choose how many alarm levels you need, and whether each uses an instant reading or a TWA."),
        ("Write it down", "Record why each setpoint was chosen, and review it against alarm history over a suitable period."),
        ("Keep it honest", "RR973 names bump tests, calibration and operator training as vital; see " + link("/bump-test-vs-calibration-gas-detectors", "bump test vs calibration") + "."),
    ]),
    h2("faq", "Frequently Asked Questions"),
    faq([
        ("How is an alarm setpoint tested?", "BS EN 45544 part 1, cited in RR973, tests the alarm at 120% of the setpoint, plus or minus 10%."),
        ("Can I raise a setpoint to stop nuisance alarms?", "Only after finding the cause. HSE's principle is an alarm low enough to protect people but high enough to prevent false alarms, and RR973 lists interfering gases and instrumental false alarms among the factors to check, with bump tests and calibration named as vital."),
        ("Should fixed and portable detectors use the same setpoints?", "Not necessarily. RR973 puts fixed versus portable first among the 13 factors to weigh, so the same gas can justify different levels on each."),
    ]),
]
