META = {
    "category": "pressure-measurement-guides",
    "title": "Vacuum Gauge Types Explained",
    "keyword": "vacuum gauge",
    "subtitle": "Bourdon, capacitance diaphragm, Pirani, hot cathode and cold cathode gauges compared on measuring range, gas dependence and accuracy, with a range chart and a selection checklist",
    "meta_title": "Vacuum Gauge Types Explained: Ranges and Selection",
    "meta_description": "Vacuum gauge types compared: Bourdon, capacitance manometer, Pirani, hot and cold cathode ionization gauges, their ranges, gas sensitivity and accuracy.",
    "summary": "Which vacuum gauge reads which part of the vacuum range, why indirect gauges depend on the gas, and how to combine gauges across 15 decades.",
    "card_title": "Vacuum Gauge Types",
    "author": "SWME Technical Staff",
    "published": "2026-12-09",
    "status": "published",
    "sort_order": 16,
    "thumbnail": "thumbnail.webp",
    "infographic": {
        "layout": "compare",
        "title": "Direct vs Indirect Vacuum Gauges",
        "alt": "Infographic comparing direct vacuum gauges, which read force on a surface and do not depend on the gas, with indirect gauges, which read a gas property and need gas specific calibration",
        "columns": [
            ["Direct gauges", [
                "Read the force of the gas on a surface",
                "Bourdon tube, capsule, capacitance diaphragm",
                "Same reading for any gas",
                "Down to about 10⁻⁵ mbar (capacitance)",
            ]],
            ["Indirect gauges", [
                "Read heat loss or ionization of the gas",
                "Pirani, hot cathode, cold cathode",
                "Reading depends on the gas species",
                "Down to about 10⁻¹² Torr (cold cathode)",
            ]],
        ],
    },
}

_C = "#5f3dc4"
_T = "#3b2a8c"


def _t(x, y, s, size=12, w="600", fill="#343a40", anchor="start"):
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{size}" font-weight="{w}" fill="{fill}">{s}</text>'


def _ranges():
    # log axis: 10^-12 Torr at x=200, 10^3 Torr at x=770 (38 px per decade)
    def X(e):
        return 200 + (e + 12) * 38
    o = []
    # vacuum regions (MKS definitions)
    o.append(f'<rect x="{X(-12) - 30}" y="30" width="30" height="300" fill="#f8f9fa"/>')
    o.append(f'<rect x="{X(-12)}" y="30" width="{X(-9) - X(-12)}" height="300" fill="#f3f0ff"/>')
    o.append(f'<rect x="{X(-9)}" y="30" width="{X(-3) - X(-9)}" height="300" fill="#ece8fb"/>')
    o.append(_t(X(-12) - 15, 48, "XHV", 11, "700", _T, "middle"))
    o.append(_t((X(-12) + X(-9)) / 2, 48, "Ultra high", 11, "700", _T, "middle"))
    o.append(_t((X(-9) + X(-3)) / 2, 48, "High vacuum", 11, "700", _T, "middle"))
    o.append(_t((X(-3) + X(3)) / 2, 48, "Toward atmosphere", 11, "700", "#868e96", "middle"))
    bars = [
        ("Bourdon tube", 1.0, 2.88, "#868e96", "10 mbar to atmosphere (Edwards)"),
        ("Capacitance", -5, 3, _C, "10⁻⁵ Torr up, about 4 decades per head"),
        ("Pirani, convection", -4, 2.88, "#1971c2", "10⁻⁴ to 760 Torr"),
        ("Hot cathode (BA)", -11, -2, "#d9480f", "10⁻¹¹ to 10⁻² Torr"),
        ("Cold cathode", -12, -2, "#2b8a3e", "10⁻¹² to 10⁻² Torr"),
    ]
    for i, (name, a, b, col, note) in enumerate(bars):
        y = 80 + i * 48
        o.append(_t(20, y + 15, name, 13, "700", "#343a40"))
        o.append(f'<rect x="{X(a):.0f}" y="{y}" width="{X(b) - X(a):.0f}" height="20" rx="6" fill="{col}" opacity="0.85"/>')
        nx = X(a) - 8 if X(b) > 600 else X(b) + 8
        anchor = "end" if X(b) > 600 else "start"
        if X(b) > 600 and X(a) < 420:
            nx, anchor = X(a) + 8, "start"
            o.append(_t(nx, y + 15, note, 11, "600", "#ffffff", anchor))
        else:
            o.append(_t(nx, y + 15, note, 11, "500", "#495057", anchor))
    o.append(f'<line x1="{X(-12)}" y1="330" x2="{X(3)}" y2="330" stroke="#495057" stroke-width="1.5"/>')
    for e in range(-12, 4, 3):
        o.append(f'<line x1="{X(e)}" y1="330" x2="{X(e)}" y2="336" stroke="#495057" stroke-width="1.5"/>')
        sup = str(e).replace("-", "⁻").translate(str.maketrans("0123456789", "⁰¹²³⁴⁵⁶⁷⁸⁹"))
        o.append(_t(X(e), 352, "10" + sup, 12, "600", "#495057", "middle"))
    o.append(f'<line x1="{X(2.88):.0f}" y1="60" x2="{X(2.88):.0f}" y2="330" stroke="#c92a2a" stroke-width="1.5" stroke-dasharray="5 4"/>')
    o.append(_t(X(2.88) - 4, 72, "760 Torr", 11, "700", "#c92a2a", "end"))
    o.append(_t(485, 376, "Pressure in Torr (log scale). Lower pressure to the left.", 12, "600", "#555", "middle"))
    return "".join(o)


BODY = [
    takeaways([
        "No single vacuum gauge covers the whole range. Edwards puts that range at atmosphere down to 10⁻¹² mbar, and says no one gauge reads accurately across all of it.",
        "Direct gauges (Bourdon, capsule, capacitance diaphragm) read the force of the gas and give the same answer for any gas.",
        "Indirect gauges (Pirani, hot cathode, cold cathode) read a property of the gas, so MKS says they always need gas specific calibration.",
        "A Pirani calibrated for nitrogen can show 10 Torr when argon is actually at 1,000 Torr.",
    ]),
    p("A <strong>vacuum gauge</strong> is chosen by the part of the vacuum range it has to read and by the gas it will see. Mechanical gauges read near atmosphere, thermal gauges read from about 10⁻⁴ Torr upward, and ionization gauges handle high and ultra high vacuum. SWME supplies " + link("/pressure-gauges", "pressure and vacuum gauges") + " and " + link("/digital-pressure-gauges", "digital pressure gauges") + " for process and utility service."),
    toc([("ranges", "Vacuum ranges"), ("direct", "Direct and indirect gauges"), ("types", "Vacuum gauge types one by one"),
         ("compare", "Comparison table"), ("gas", "Gas dependence"), ("choose", "How to choose"), ("mistakes", "Common mistakes"), ("faq", "FAQ")]),
    h2("ranges", "Vacuum Ranges"),
    p("MKS defines high vacuum as below 10⁻³ down to 10⁻⁹ Torr, ultra high vacuum (UHV) as 1 × 10⁻⁹ to 1 × 10⁻¹² Torr and extremely high vacuum (XHV) as below 1 × 10⁻¹² Torr. A Torr is exactly 1/760 of normal atmospheric pressure at sea level, and a millitorr is a thousandth of a Torr. Our " + link("/pressure-units-and-conversions", "pressure units and conversions") + " guide covers mbar, Pa and the other units you will meet on vacuum data sheets."),
    p("Vacuum is usually read as absolute pressure, measured from a perfect vacuum. The difference between absolute, gauge and differential readings is explained in " + link("/gauge-vs-absolute-vs-differential-pressure", "gauge vs absolute vs differential pressure") + ", and the " + ext("https://zentacalculator.com/engineering/absolute-gauge-pressure/", "absolute and gauge pressure calculator") + " converts a gauge reading to absolute for your local atmospheric pressure."),
    svg(_ranges(), "Typical measuring ranges of common vacuum gauge types on a log scale, from MKS and Edwards data", 390),
    h2("direct", "Direct and Indirect Gauges"),
    p("Edwards splits vacuum gauges into two groups. A direct gauge measures pressure independently of the gas species: the gas pushes on a tube or diaphragm and the gauge reads the deflection. An indirect gauge measures a physical effect that is proportional to pressure, such as how fast a hot wire loses heat or how many ions form in the gas. Edwards names the Pirani, the hot cathode ionization gauge and the cold cathode ionization gauge as the three main indirect types."),
    INFOGRAPHIC,
    p("Below about 10⁻⁴ Torr, MKS says direct methods such as capacitance manometers and Pirani gauges no longer work well, and gauges that read gas density take over."),
    h2("types", "Vacuum Gauge Types One by One"),
    h3("Bourdon tube and capsule gauges"),
    p("Edwards calls the Bourdon gauge the simplest and most common direct gauge. A tube bent into an arc flexes as the pressure changes and moves a pointer. Edwards says it can roughly determine pressures between 10 mbar and atmospheric pressure. A capsule gauge uses a sealed, evacuated, thin walled capsule, so its reading does not shift when atmospheric pressure changes. For the mechanical side of gauge selection, see " + link("/how-to-select-a-pressure-gauge", "how to select a pressure gauge") + "."),
    h3("Capacitance diaphragm gauges (capacitance manometers)"),
    p("A thin diaphragm sits between the process and a reference chamber. As it deflects, the capacitance between the diaphragm and a fixed electrode changes. MKS says the reference cavity is evacuated to below 10⁻⁷ Torr and held there by a getter pump, and that the deflection does not depend on the gas species. Edwards gives the family a range from 10⁻⁵ mbar to well above atmospheric pressure, using diaphragms of different thicknesses. Each MKS head covers about 4 decades, with a 0 to 10 V DC output."),
    p("MKS rates capacitance gauges as excellent for accuracy. It says heated versions are most accurate and reliable above 0.1% of full scale and unheated versions above 0.5% of full scale."),
    h3("Pirani and thermal conductivity gauges"),
    p("A heated filament forms one arm of a Wheatstone bridge. Gas molecules carry heat away from it, and the bridge voltage needed to hold the filament balanced gives the pressure. Thermocouple and thermistor gauges belong to the same thermal conductivity family. Edwards gives the Pirani a range of 10⁻⁴ mbar to atmosphere. MKS says a conventional Pirani tops out at about 10 Torr, while a convection enhanced design reads from 10⁻⁴ Torr to atmosphere and responds in a tenth of a second or less. Accuracy falls off below about 10⁻⁴ Torr."),
    h3("Hot cathode ionization gauges"),
    p("Electrons from a heated filament ionize gas molecules, and the ion current at the collector is proportional to pressure. MKS lists typical electrode voltages of 180 V on the anode and 30 V on the filament, with the collector at ground. The Bayard Alpert design, which Edwards says was invented in 1950, has an effective range of 10⁻¹¹ to 10⁻² Torr according to MKS. MKS quotes a repeatability of 1 to 2% and a sensor to sensor reproducibility of typically about 2%."),
    h3("Cold cathode ionization gauges"),
    p("A cold cathode or Penning gauge has no filament. Edwards says modern versions commonly use the inverted magnetron principle and need up to 3.5 kV DC to strike the discharge, with a magnetic field keeping it going at low pressure. MKS gives an effective range of 10⁻¹² to 10⁻² Torr, a repeatability of about ±5%, a sensor to sensor spread of 30% and some drift in indication over time."),
    dyk("The spinning rotor gauge is used as a reference standard. MKS describes a steel ball levitated by magnets and set spinning; the rate at which gas friction slows it gives the gas density."),
    h2("compare", "Vacuum Gauge Comparison Table"),
    table(["Gauge", "Principle", "Typical range", "Gas dependence", "Accuracy (MKS rating)"], [
        ["Bourdon tube", "Tube deflection", "10 mbar to atmosphere", "None", "Poor to good (mechanical)"],
        ["Capacitance diaphragm", "Diaphragm deflection", "10⁻⁵ mbar to above atmosphere", "None", "Excellent"],
        ["Pirani", "Heat loss from a wire", "10⁻⁴ mbar to atmosphere", "High", "Fair"],
        ["Hot cathode (BA)", "Ion current from a filament", "10⁻¹¹ to 10⁻² Torr", "High", "Fair"],
        ["Cold cathode", "Magnetron discharge current", "10⁻¹² to 10⁻² Torr", "High", "Fair"],
    ]),
    p("Ranges in mbar are from Edwards and ranges in Torr from MKS. MKS also combines gauges in one housing; for example, a cold cathode with a MicroPirani reads from 1 × 10⁻⁸ Torr to atmosphere."),
    h2("gas", "Gas Dependence"),
    p("MKS states that indirect readings are always gas species dependent, so every indirect gauge needs gas specific calibration. Pirani gauges are normally calibrated for nitrogen. MKS gives an example: an indicated argon pressure of 10 Torr on a Pirani represents a true pressure of 1,000 Torr. Cold cathode gauges also need different correction factors from hot cathode gauges. The " + ext("https://www.edwardsvacuum.com/it/knowledge/applications/gas-sensitivity-of-vacuum-gauges", "Edwards note on gas sensitivity of vacuum gauges") + " adds that gauges which depend on molecular properties may not suit processes where the residual gas is unknown."),
    p("So if you vent or backfill with argon, or any gas other than the one the gauge was calibrated for, read it with a direct gauge or apply a correction. The " + ext("https://www.mks.com/n/introduction-to-vacuum-pressure-measurement", "MKS introduction to vacuum pressure measurement") + " goes through each gauge family in more detail."),
    h2("choose", "How to Choose a Vacuum Gauge"),
    checklist([
        ("Write down the pressure range", "Note the lowest and highest pressure the gauge must read, then pick a type whose range covers both, or plan a combination."),
        ("Check the gas", "If the gas changes or is unknown, use a direct gauge such as a capacitance diaphragm gauge, or apply the maker's correction factors."),
        ("Decide the accuracy you need", "MKS rates capacitance gauges as excellent for accuracy and ionization and thermal gauges as fair."),
        ("Think about the filament", "Hot cathode gauges need a filament; cold cathode gauges avoid it but drift more."),
        ("Plan the output", "For a 4 to 20 mA loop or a PLC, a " + link("/pressure-transmitters", "pressure transmitter") + " with an absolute range may suit rough vacuum duty."),
    ]),
    p("The " + ext("https://zentacalculator.com/engineering/manometer/", "manometer calculator") + " helps when you check a rough vacuum reading against a liquid column, and the " + ext("https://instrumentationblog.in/calculators/pressure/", "pressure unit calculators") + " convert Torr, mbar and Pa."),
    h2("mistakes", "Common Mistakes"),
    mistakes([
        ("Trusting a Pirani with the wrong gas.", "The reading can be off by a factor of 100 with argon, as the MKS example shows."),
        ("Using a Bourdon gauge below its range.", "Edwards says it only roughly reads down to 10 mbar."),
        ("Running a capacitance head near the bottom of its scale.", "MKS gives the lower limit for best accuracy as 0.1% of full scale for heated heads."),
        ("Expecting cold cathode gauges to match.", "MKS reports a 30% spread from sensor to sensor."),
    ]),
    p("More background on pressure instruments is in these " + ext("https://www.instrumentationblog.in/category/process-instrumentation/pressure-measurement/", "pressure measurement articles") + ", and the " + ext("https://www.edwardsvacuum.com/it/knowledge/applications/direct-vs-indirect-gauges", "Edwards guide to direct and indirect gauges") + " has diagrams of each sensor."),
    h2("faq", "Frequently Asked Questions"),
    faq([
        ("Which vacuum gauge reads down to the lowest pressure?", "Of the common types, the cold cathode gauge reads down to about 10⁻¹² Torr and the Bayard Alpert hot cathode gauge to about 10⁻¹¹ Torr, according to MKS."),
        ("Why does my Pirani read differently from my capacitance gauge?", "The Pirani depends on the gas and is usually calibrated for nitrogen. The capacitance gauge reads force and does not depend on the gas."),
        ("Can a Bourdon gauge measure vacuum?", "Yes, roughly. Edwards gives its range as 10 mbar to atmospheric pressure, so it suits rough vacuum only."),
    ]),
]
