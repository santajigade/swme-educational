META = {
    "category": "temperature-measurement-guides",
    "title": "Mineral Insulated Thermocouple Cable Explained: Sheath, Junctions and Insulation Testing",
    "keyword": "mineral insulated thermocouple",
    "subtitle": "How MI cable is built, how sheath diameter and material set the temperature limit, grounded vs ungrounded vs exposed junctions, bend radius rules, moisture and the end seal, and how to test insulation resistance",
    "meta_title": "Mineral Insulated Thermocouple Cable Explained",
    "meta_description": "Mineral insulated thermocouple cable explained: MgO construction, sheath limits by diameter, junction types, bend radius, moisture sealing and IR testing.",
    "summary": "How MI thermocouple cable is built, how to pick sheath size, material and junction, and how to keep moisture out and prove it with an insulation resistance test.",
    "card_title": "Mineral Insulated Thermocouple Cable",
    "author": "SWME Technical Staff",
    "published": "2026-12-06",
    "status": "published",
    "sort_order": 14,
    "thumbnail": "thumbnail.webp",
    "infographic": {
        "layout": "compare",
        "title": "MI Thermocouple Junction Types Compared",
        "alt": "Infographic comparing grounded, ungrounded and exposed junctions in a mineral insulated thermocouple: grounded is fastest but picks up sheath noise, ungrounded is isolated and can be insulation tested, exposed is fastest of all but unprotected",
        "columns": [
            ["Grounded", [
                "Junction welded to the sheath tip",
                "Faster response",
                "Sheath noise and ground loops reach the signal",
                "Insulation resistance cannot be checked",
            ]],
            ["Ungrounded", [
                "Junction isolated from the sheath in MgO",
                "Slower; DwyerOmega multiplies time constants by 1.5",
                "Blocks ground loops and noise",
                "Insulation resistance can be tested",
            ]],
            ["Exposed", [
                "Wires extend past the sheath end",
                "Quick response",
                "Open to oxidation, corrosion and noise",
                "Not offered on the smallest sheaths",
            ]],
        ],
    },
}

_C = "#d9480f"
_T = "#a33608"
_G = "#495057"
_MGO = "#f1f3f5"
_P = "#343a40"   # positive leg
_N = "#e67700"   # negative leg


def _t(x, y, s, size=13, w="700", fill=_T, anchor="middle"):
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{size}" font-weight="{w}" fill="{fill}">{s}</text>'


def _tip(y, kind):
    """Longitudinal section of a sheath tip, cable centre line at y, sheath from x=330."""
    x0, x1 = 330, 640
    out = []
    if kind == "exposed":
        # open sheath end, MgO up to the end, sealed face
        out.append(f'<rect x="{x0}" y="{y - 26}" width="{x1 - x0}" height="52" fill="{_MGO}"/>')
        out.append(f'<line x1="{x0}" y1="{y - 26}" x2="{x1}" y2="{y - 26}" stroke="{_G}" stroke-width="6"/>')
        out.append(f'<line x1="{x0}" y1="{y + 26}" x2="{x1}" y2="{y + 26}" stroke="{_G}" stroke-width="6"/>')
        out.append(f'<line x1="{x1}" y1="{y - 23}" x2="{x1}" y2="{y + 23}" stroke="{_C}" stroke-width="4"/>')
        out.append(f'<path d="M{x0},{y - 9} L{x1 + 40},{y - 9} L{x1 + 62},{y}" fill="none" stroke="{_P}" stroke-width="3"/>')
        out.append(f'<path d="M{x0},{y + 9} L{x1 + 40},{y + 9} L{x1 + 62},{y}" fill="none" stroke="{_N}" stroke-width="3"/>')
        out.append(f'<circle cx="{x1 + 62}" cy="{y}" r="7" fill="{_C}"/>')
        return "".join(out)
    # closed tip: sheath with end cap
    out.append(f'<path d="M{x0},{y - 26} L{x1},{y - 26} Q{x1 + 34},{y - 26} {x1 + 34},{y} Q{x1 + 34},{y + 26} {x1},{y + 26} L{x0},{y + 26}" '
               f'fill="{_MGO}" stroke="{_G}" stroke-width="6"/>')
    jx = x1 + 22 if kind == "grounded" else x1 - 6
    out.append(f'<path d="M{x0},{y - 9} L{jx - 22},{y - 9} L{jx},{y}" fill="none" stroke="{_P}" stroke-width="3"/>')
    out.append(f'<path d="M{x0},{y + 9} L{jx - 22},{y + 9} L{jx},{y}" fill="none" stroke="{_N}" stroke-width="3"/>')
    if kind == "grounded":
        out.append(f'<ellipse cx="{x1 + 25}" cy="{y}" rx="10" ry="12" fill="{_C}"/>')
    else:
        out.append(f'<circle cx="{jx}" cy="{y}" r="7" fill="{_C}"/>')
    return "".join(out)


_diag = (
    # cross section
    _t(150, 32, "Cross section", 15, "700", _T)
    + '<circle cx="150" cy="170" r="100" fill="#adb5bd" stroke="#495057" stroke-width="2"/>'
    + f'<circle cx="150" cy="170" r="86" fill="{_MGO}" stroke="#868e96" stroke-width="1"/>'
    + ''.join(f'<circle cx="{150 + dx}" cy="{170 + dy}" r="1.6" fill="#ced4da"/>'
              for dx, dy in ((-50, -40), (-20, -60), (30, -55), (55, -25), (60, 30), (20, 60), (-30, 55), (-60, 20), (0, -25), (5, 30), (-45, -5), (45, 5)))
    + f'<circle cx="115" cy="170" r="18" fill="{_P}"/>'
    + f'<circle cx="185" cy="170" r="18" fill="{_N}"/>'
    + _t(115, 175, "+", 16, "700", "#fff")
    + _t(185, 176, "minus", 9, "700", "#fff")
    # leaders
    + '<line x1="150" y1="63" x2="150" y2="74" stroke="#495057" stroke-width="1.2"/>'
    + _t(150, 58, "Metal sheath: 316 SS or Alloy 600", 12, "600", _G)
    + '<line x1="150" y1="235" x2="150" y2="298" stroke="#495057" stroke-width="1.2"/>'
    + _t(150, 314, "Compacted MgO powder", 12, "600", _G)
    + _t(150, 332, "insulates wire to wire and to sheath", 11, "400", _G)
    + _t(150, 362, "Two conductors: + and minus legs", 12, "600", _G)
    + _t(150, 380, "(simplex; duplex has four)", 11, "400", _G)
    # divider
    + '<line x1="305" y1="20" x2="305" y2="390" stroke="#dee2e6" stroke-width="2"/>'
    + _t(545, 32, "Longitudinal section of the tip", 15, "700", _T)
    # three tips
    + _t(330, 72, "Grounded: junction welded into the sheath end cap", 13, "700", _T, "start")
    + _tip(112, "grounded")
    + _t(330, 182, "Ungrounded: junction surrounded by MgO, isolated", 13, "700", _T, "start")
    + _tip(222, "ungrounded")
    + _t(330, 292, "Exposed: junction outside the sheath, end sealed", 13, "700", _T, "start")
    + _tip(332, "exposed")
)

BODY = [
    takeaways([
        "MI cable is thermocouple conductors in compacted magnesium oxide inside a metal sheath. IEC 61515 asks for at least 96 % insulation purity.",
        "Sheath diameter sets the temperature limit as much as the alloy does. DwyerOmega rates Type K at 920 °C in a 1.6 mm sheath and 1,150 °C in a 6.3 mm sheath.",
        "Grounded junctions respond faster. Ungrounded junctions stop ground loops and let you test insulation resistance.",
        "MgO absorbs moisture. Keep cut ends sealed and prove the cable dry with a dc insulation resistance test.",
    ]),
    p("A <strong>mineral insulated thermocouple</strong> has its conductors packed in compacted ceramic powder inside a thin metal sheath, so the probe can be bent to suit the installation. SWME supplies " + link("/rtd-thermocouples", "RTDs and thermocouples") + " with matching " + link("/thermowells", "thermowells") + " and head mounted " + link("/temperature-transmitters", "temperature transmitters") + "."),
    toc([("construction", "How MI cable is built"), ("junctions", "Junction types compared"), ("limits", "Sheath diameter and temperature limits"),
         ("example", "Worked selection example"), ("bending", "Bend radius and installation"), ("moisture", "Moisture and the end seal"),
         ("testing", "Testing insulation resistance"), ("mistakes", "Common mistakes"), ("faq", "FAQ")]),
    h2("construction", "How Mineral Insulated Thermocouple Cable Is Built"),
    p("Pyromation describes its cable as a thermocouple element swaged in hard packed, standard purity (96 %) magnesium oxide inside a metal sheath, with 99.4 % high purity MgO as an option. WIKA's SensyMIC cable uses MgO or aluminium oxide better than 99 % pure."),
    p("IEC 61515 covers simplex, duplex and triplex MIMS cable for the base metal Types T, J, E, K and N. For simplex cable the sheath wall must be at least 10 % of the outside diameter and each conductor at least 15 %, as these sizes from its Table 1 show. The thermocouple alloys themselves are covered in our guide to " + link("/thermocouple-types-explained", "thermocouple types") + "."),
    table(["Simplex sheath OD", "Min. sheath wall", "Min. conductor diameter"], [
        ["1.0 mm", "0.10 mm", "0.15 mm"], ["3.0 mm", "0.30 mm", "0.45 mm"], ["6.0 mm", "0.60 mm", "0.90 mm"],
    ]),
    h2("junctions", "Grounded, Ungrounded and Exposed Junctions"),
    p("The measuring junction is welded to the sheath, isolated in the MgO, or left outside the sheath. Each choice trades speed against isolation."),
    INFOGRAPHIC,
    svg(_diag, "Mineral insulated thermocouple cable: cross section showing sheath, compacted MgO and two conductors, and longitudinal sections of grounded, ungrounded and exposed junctions", 400),
    rows([
        ("Grounded", "DwyerOmega says it responds faster, but noise picked up by the sheath appears in the signal. Ashcroft adds that ground loops cause noise and the insulation cannot be inspected."),
        ("Ungrounded", "Ashcroft calls it the best way to isolate the sensor circuit, and it allows an insulation resistance check. DwyerOmega multiplies its time constants by 1.5 for ungrounded junctions."),
        ("Exposed", "Quick, but DwyerOmega notes it is open to oxidation, corrosion, contamination and noise. Pyromation does not offer it on 1/16 in sheath."),
    ]),
    p("Ashcroft's comparison of " + ext("https://blog.ashcroft.com/grounded-vs-ungrounded-thermocouple-junctions", "grounded and ungrounded junctions in MI thermocouples") + " suggests a smaller sheath when an ungrounded junction is too slow. Our guide to " + link("/temperature-sensor-response-time", "temperature sensor response time") + " explains t63 and t90; the " + ext("https://zentacalculator.com/engineering/sensor-response-time/", "sensor response time calculator") + " estimates settling time after a step change."),
    h2("limits", "Sheath Diameter and Temperature Limits"),
    p("Two limits apply: the sheath alloy and the conductor size inside it. DwyerOmega gives continuous maximums of 925 °C for 316 SS, 900 °C for 304 SS, 1,150 °C for 310 SS and Inconel, and 1,200 °C for Hastelloy X."),
    p("Thin sheaths carry thin conductors, so DwyerOmega publishes " + ext("https://www.dwyeromega.com/en-au/resources/thermocouples-sheath-material-and-temperature-limits", "upper temperature limits by sheath diameter") + ":"),
    table(["Sheath OD", "Type K and N", "Type J", "Type E", "Type T"], [
        ["0.5 to 1.0 mm", "700 °C", "260 °C", "300 °C", "260 °C"],
        ["1.6 mm", "920 °C", "440 °C", "510 °C", "260 °C"],
        ["2.4 mm", "1,000 °C", "480 °C", "580 °C", "260 °C"],
        ["3.2 mm", "1,070 °C", "520 °C", "650 °C", "315 °C"],
        ["4.8 mm", "1,150 °C", "620 °C", "730 °C", "370 °C"],
        ["6.3 mm", "1,150 °C", "720 °C", "820 °C", "370 °C"],
    ]),
    twocol([
        ("316 stainless steel", "bi-droplet", [
            "DwyerOmega: 925 °C continuous",
            "WIKA: resists aggressive chemical media, vapour and combustion gases",
        ]),
        ("Alloy 600", "bi-fire", [
            "Tempco: 1,177 °C; DwyerOmega: 1,150 °C for Inconel",
            "DwyerOmega: oxidizing, vacuum or inert atmospheres only",
        ]),
    ]),
    h2("example", "Worked Selection Example"),
    p("Suppose a furnace needs a Type K <strong>mineral insulated thermocouple</strong> running continuously at 1,000 °C. From the DwyerOmega table, 1.6 mm (920 °C) is too small and 2.4 mm sits exactly on its 1,000 °C limit with no margin. Choose 3.2 mm (0.125 in), rated 1,070 °C. 316 SS (925 °C) is ruled out, so the sheath is Alloy 600."),
    p("IEC 61515 then requires at least 0.32 mm wall and 0.48 mm conductors for 3.2 mm simplex cable. Tempco's acceptance figure for sheaths of 0.100 in and larger is at least 100 MΩ at 100 VDC at room temperature, wire to wire and wire to sheath. An ungrounded junction lets you repeat that test at every shutdown."),
    h2("bending", "Bend Radius and Installation"),
    p("Published bend minimums differ by manufacturer, so follow your supplier's figure:"),
    rows([
        ("Pyromation", "Can be bent to a radius of twice the sheath diameter."),
        ("Tempco", "Around a mandrel four times the sheath diameter without loss of insulation resistance."),
        ("WIKA SensyMIC", "Ductility test uses a bending diameter of three times the outside diameter."),
        ("WIKA assemblies", "Minimum bending radius of five times the sheath diameter."),
    ], "Published bend rules"),
    p("WIKA's guide to " + ext("https://www.wika.com/en-gb/lp_sheathed_thermocouples.WIKA", "sheathed thermocouples") + " gives the five times rule for finished probes: at least 16 mm for the 3.2 mm example. Tempco also warns that brazing or solder flux must never touch the MgO."),
    h2("moisture", "Moisture and the Cold End Seal"),
    p("MgO is hygroscopic. DwyerOmega says humidity can ruin a MIMS assembly in minutes, so hermetic seals need protection during shipping and installation. ASTM E608 requires all exposed MgO or Al2O3 to be sealed from moisture."),
    p("Tempco says cut ends should be squared and resealed immediately. Its " + ext("https://www.tempco.com/Tempco/Resources/14-Temp-Sensors-Resources/MICableforSensorsCatalogPages.pdf", "MI cable handling notes") + " give a recovery method. For slight moisture, cut about 3 in from each end, heat to about 300 °F toward the open end, cool to about 180 °F and reseal. For deeper penetration, bake the whole length with both ends open for 24 hours at 250 to 300 °F, and discard it if insulation resistance does not recover."),
    dyk("WIKA says its SensyMIC cable leaves the factory with insulation resistance above 30 GΩ at room temperature, which is 300 times Tempco's 100 MΩ acceptance minimum."),
    h2("testing", "Testing Insulation Resistance"),
    p("ASTM E780 is the room temperature test method for MIMS thermocouples and cable. It applies to sealed bulk cable and ungrounded junctions of 0.5 mm diameter and larger. The " + ext("https://store.astm.org/e0780-17r21.html", "ASTM E780 test method") + " sets out these steps:"),
    checklist([
        ("Test in dry conditions", "22 ± 5 °C and no more than 50 % RH at 22 °C, with clean, dry end seals."),
        ("Set the voltage from the product specification", "The megohmmeter covers 50 to 500 VDC. Tempco uses 50 VDC up to 0.093 in and 100 VDC from 0.100 in."),
        ("Connect with the right polarity", "Positive to the conductors, negative to the grounded sheath."),
        ("Read and discharge", "Hold until stable or for 1 minute, record, then discharge."),
        ("Judge the trend", "E780 notes that readings above 1 × 10⁸ Ω can differ by an order of magnitude between tests."),
    ]),
    p("SWME's " + link("/test-calibration", "test and calibration equipment") + " covers the calibrators for checking the sensor, and these " + ext("https://www.instrumentationblog.in/category/process-instrumentation/temperature-measurements/", "temperature measurement articles") + " cover the rest of the loop."),
    h2("mistakes", "Common Mistakes to Avoid"),
    mistakes([
        ("Choosing a sheath by speed alone.", "A 1.0 mm Type K sheath is rated only 700 °C by DwyerOmega."),
        ("Leaving a cut end open.", "DwyerOmega says humidity can ruin a MIMS assembly in minutes."),
        ("Using a grounded junction on a noisy or grounded input.", "Ashcroft warns of ground loops and stray currents, and the insulation can no longer be tested."),
        ("Testing small cable at 500 V by habit.", "Tempco specifies 50 VDC for 0.093 in and smaller; E780 says use the voltage in the invoking specification."),
    ]),
    h2("faq", "Frequently Asked Questions"),
    faq([
        ("What is inside mineral insulated thermocouple cable?", "Thermocouple conductors in compacted MgO inside a metal sheath, with at least 96 % purity under IEC 61515."),
        ("Grounded or ungrounded junction?", "Grounded for speed. Ungrounded for isolation from ground loops and to allow insulation resistance testing."),
        ("What insulation resistance should a new MI thermocouple have?", "Tempco's minimum is 100 MΩ at 50 or 100 VDC depending on diameter. WIKA quotes above 30 GΩ for new SensyMIC cable."),
    ]),
]
