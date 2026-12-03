META = {
    "category": "pressure-measurement-guides",
    "title": "Liquid Filled vs Dry Pressure Gauges: When to Fill and With What",
    "keyword": "liquid filled pressure gauge",
    "subtitle": "What case filling does against vibration and pulsation, glycerine, silicone and halocarbon fills and their temperature limits, venting, oxidising media and when a dry gauge is the better buy",
    "meta_title": "Liquid Filled vs Dry Pressure Gauges: How to Choose",
    "meta_description": "Liquid filled pressure gauge vs dry gauge: vibration test data, glycerine and silicone limits, venting, oxygen service, case safety and when dry is enough.",
    "summary": "When a pressure gauge needs a liquid filled case, which fill suits your temperature and medium, how to vent it, and where a dry gauge does the job for less.",
    "card_title": "Liquid Filled vs Dry Pressure Gauges",
    "author": "SWME Technical Staff",
    "published": "2026-12-03",
    "status": "published",
    "sort_order": 12,
    "thumbnail": "thumbnail.webp",
    "infographic": {
        "layout": "compare",
        "title": "Liquid Filled vs Dry Gauges",
        "alt": "Infographic comparing liquid filled and dry pressure gauges on vibration, temperature range, oxidising media and cost",
        "columns": [
            ["Liquid filled", ["Fill damps pointer flutter from vibration and pulsation", "Lubricates the movement and keeps out moisture", "Glycerine fill is limited by cold and by heat", "Costs more up front"]],
            ["Dry", ["Lower cost, can often be filled later", "Suits steady pressure with little vibration", "Ashcroft rates dry cases from minus 40 to 121 °C", "No fill to react with oxygen or chlorine"]],
        ],
    },
}

_C = "#5f3dc4"
_T = "#3b2a8c"


def _t(x, y, s, size=13, w="700", fill=_T, anchor="middle"):
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{size}" font-weight="{w}" fill="{fill}">{s}</text>'


def _x(t):
    # minus 50 °C at 190, 130 °C at 770
    return 190 + (t + 50) * (580 / 180)


_bars = [
    ("Glycerine fill", -18, 66, "#ece8fb"),
    ("Silicone fill", -40, 66, "#e5dbff"),
    ("Halocarbon fill", -40, 66, "#d0bfff"),
    ("Dry case", -40, 121, "#fff4e6"),
]

_diag = "".join(
    f'<line x1="{_x(t):.0f}" y1="40" x2="{_x(t):.0f}" y2="250" stroke="#dee2e6" stroke-width="1"/>'
    + _t(f"{_x(t):.0f}", 272, ("−" + str(-t)) if t < 0 else str(t), 12, "600", "#495057")
    for t in range(-40, 140, 20)
)
_diag += f'<line x1="{_x(0):.0f}" y1="40" x2="{_x(0):.0f}" y2="250" stroke="#868e96" stroke-width="1.5" stroke-dasharray="4,4"/>'
for i, (lbl, lo, hi, fill) in enumerate(_bars):
    y = 55 + i * 48
    stroke = "#e67700" if lbl == "Dry case" else _C
    _diag += (
        _t(175, y + 22, lbl, 13, "700", _T, "end")
        + f'<rect x="{_x(lo):.0f}" y="{y}" width="{_x(hi) - _x(lo):.0f}" height="32" rx="6" fill="{fill}" stroke="{stroke}" stroke-width="2"/>'
        + _t(f"{(_x(lo) + _x(hi)) / 2:.0f}", y + 21, f"{'minus ' + str(-lo) if lo < 0 else lo} to {hi} °C", 12, "700", "#a35400" if lbl == "Dry case" else _T)
    )
_diag += _t(480, 300, "Storage temperature limit, °C (Ashcroft)", 13, "700", "#495057")

BODY = [
    takeaways([
        "In a WIKA vibration endurance test the liquid filled pressure gauge still worked after 200 hours with a 0.8% zero offset; the dry gauge had drifted 3.0%.",
        "Glycerine suits most plant duty. Silicone oil takes over in the cold or above about 60 °C, and halocarbon is used for oxygen and chlorine.",
        "Gauges with ranges of 300 psi (about 20 bar) or less need the case vented after installation, or temperature swings shift the reading.",
        "On steady pressure without vibration, condensation or extreme temperature, a cheaper dry gauge does the job.",
    ]),
    p("A <strong>liquid filled pressure gauge</strong> has glycerine, silicone oil or another fluid in its case to damp the pointer and protect the movement; a dry gauge has air. Vibration, pulsation, ambient temperature and the medium decide which you need. SWME supplies both in its range of " + link("/pressure-gauges", "industrial pressure gauges") + "."),
    toc([("why", "What the fill does"), ("test", "Vibration test results"), ("fluids", "Fill fluids and temperature limits"),
         ("vent", "Venting the case"), ("dry", "When a dry gauge is enough"), ("alt", "Other ways to handle pulsation"),
         ("oxy", "Oxygen and oxidising media"), ("safety", "Case safety"), ("select", "Selection checklist"),
         ("mistakes", "Common mistakes"), ("faq", "FAQ")]),
    h2("why", "What the Fill in a Liquid Filled Pressure Gauge Does"),
    p("WIKA names vibration and pulsation as the main reason gauges fail. The fill damps pressure peaks, shocks and vibration; without it the pointer can flutter, and at resonance swing more than 180°. The liquid also lubricates the gears and pinion, and the sealed case keeps out moisture and dust, so no condensation forms to fog the window or freeze onto the movement."),
    p("WIKA fills the case to 80 to 90%, leaving room for the liquid to expand with temperature and with water it absorbs from humid air, as its note on " + ext("https://blog.wika.com/products/filling-liquids-pressure-gauges-usage-advantages/", "filling liquids for pressure gauges") + " explains."),
    INFOGRAPHIC,
    h2("test", "Vibration Test: Filled, Dry and Dampened Movement"),
    p("WIKA published the zero offset of three gauge versions after 50 and 200 hours of vibration in its article on " + ext("https://blog.wika.com/en/knowhow/vibration-protection-case-filling-vs-dampened-movement/", "case filling vs dampened movement") + "."),
    table(["Gauge version", "Zero offset after 50 h", "Zero offset after 200 h", "State at 200 h"], [
        ["Unfilled (dry)", "2.3%", "3.0%", "Working, with offset"],
        ["Dampened movement only", "2.3%", "66%", "No longer working"],
        ["Liquid filled", "0.6%", "0.8%", "Fully working"],
    ]),
    p("A dampened movement steadies the pointer, but the other moving parts still wear quickly; the fill protects the whole movement. A class 1.0 gauge is allowed ±1% of span, so the dry gauge's 3.0% offset is three times that. Our guide to " + link("/pressure-gauge-accuracy-classes-explained", "pressure gauge accuracy classes") + " explains how the class turns into bar at your working point."),
    h2("fluids", "Fill Fluids and Their Temperature Limits"),
    p("Glycerine with water suits most applications; WIKA moves to silicone oil above +60 °C or below minus 20 °C. Ashcroft's note on " + ext("https://blog.ashcroft.com/fill-fluid-options-pressure-instruments", "fill fluid options") + " says ASME recommends glycerine and silicone as the two main case fills, and that inert halocarbon serves oxidising media but is uncommon because of cost."),
    table(["Fill", "Typical ambient range", "Use", "Source"], [
        ["Glycerine", "minus 20 to +60 °C", "Most general applications", "Tameson"],
        ["Glycerine with up to 35% distilled water", "down to minus 40 °C", "Cold outdoor duty", "McDaniel Controls"],
        ["Silicone oil", "minus 40 to +140 °C", "Cold climates and hot ambient", "Tameson"],
        ["Halocarbon", "minus 20 to +60 °C", "Oxygen, hydrogen peroxide, chlorine", "Tameson"],
    ]),
    p("Published glycerine limits vary: 0 °C undiluted per " + ext("https://www.mcdanielcontrols.com/features/choicefilling.cfm", "McDaniel Controls on choosing a fill") + ", minus 18 °C in Ashcroft's storage figures, minus 20 °C in WIKA examples. Go by the gauge datasheet. McDaniel adds that the case seal usually sets the upper limit."),
    svg(_diag, "Ashcroft storage temperature limits: glycerine minus 18 to 66 °C, silicone and halocarbon minus 40 to 66 °C, dry case minus 40 to 121 °C", 320),
    p("Glycerine thickens sharply well before it freezes, so in the cold the pointer turns sluggish. For gauges of 60 psi and under, Swagelok recommends low temperature glycerine or silicone because the pointer moves more easily through the thinner liquid. Heat has its own limit: Ashcroft rates dry gauges with glass windows to 121 °C continuous and liquid filled gauges to 93 °C, and glycerine and acrylic windows turn yellow. For process media hotter than that, Ashcroft points to a siphon, capillary or " + link("/diaphragm-seals", "diaphragm seal") + "."),
    h2("vent", "Venting the Case"),
    p("WIKA says gauges with ranges of 300 psi or less must be vented right after installation. The fill expands and contracts with temperature, the case pressure changes with it, and the pointer may not return to zero until the case is vented. Its guide on " + ext("https://blog.wika.com/us/products/pressure-products/vent-liquid-filled-gauge/", "how to vent a liquid filled gauge") + " adds that an upright gauge can stay vented, while one mounted any other way may weep a little fill."),
    rows([
        ("Lever plug", "A half turn valve on top of the case. Open it to vent."),
        ("Rubber fill plug", "Vented by cutting off its tip, as Boshart describes."),
        ("Closed vent", "Stops leaks, but the reading drifts as the case temperature changes."),
    ], "Vent types"),
    p("An unexplained zero offset on a filled gauge often comes from case pressure. Do not top up or change the fill; ICS Schneider warns that gauges with switch contacts may need an electrically insulating oil."),
    dyk("A normal gauge does not become a low temperature gauge just because it is filled with a thinner oil. WIKA builds a separate POLARgauge for ambient temperatures down to minus 70 °C."),
    h2("dry", "When a Dry Gauge Is Enough"),
    p("Swagelok's answer to " + ext("https://northerncal.swagelok.com/blog/bid/98706/FAQ-To-Fill-Or-Not-To-Fill-a-Swagelok-Pressure-Gauge", "whether to fill a pressure gauge") + " is that dry gauges suit little temperature change, little vibration and a steady medium. Tameson adds that they cost less up front but are replaced more often, and respond faster than filled gauges."),
    p("Many dry gauges can be filled later: NOSHOK fills its dry process gauges in the field, and Ashcroft lists the 1009, 1008S and 2008S as fillable. NOSHOK's 4½ inch series shows the trade off in its " + ext("https://www.noshok.com/products/pressure-level/pressure-gauges/dial-indicating/600-700-series-process-pressure-gauges-640-740-series-dry-660-760-series-liquid-filled/", "dry and liquid filled ratings") + ": minus 40 to 65 °C ambient for the dry stainless version and minus 20 to 65 °C for the glycerine filled one."),
    twocol([
        ("Choose liquid filled", "bi-droplet", ["Pumps, compressors and reciprocating machines", "Pulsating or vibrating lines", "Humid or condensing outdoor locations", "Where the dial must stay readable under vibration"]),
        ("Choose dry", "bi-wind", ["Steady pressure and little vibration", "Oxygen or chlorine, unless a halocarbon fill is specified", "Hot ambient above the fill rating", "Lowest first cost, with the option to fill later"]),
    ]),
    h2("alt", "Other Ways to Handle Pulsation"),
    p("Ashcroft's PLUS! Performance option coats the pinion with a thixotropic liquid inside a dry case, with a response time similar to a filled gauge. A snubber in the connection damps pulsation before it reaches the Bourdon tube; Tameson notes a filled gauge usually costs more than a dry gauge with a snubber, and the two can be combined. Our guide to " + link("/pressure-gauge-snubbers-siphons-and-gauge-valves", "snubbers, siphons and gauge valves") + " covers the options, and SWME stocks them as " + link("/gauge-accessories", "gauge accessories") + "."),
    h2("oxy", "Oxygen and Oxidising Media"),
    p("McDaniel Controls, citing ASME B40.1, says glycerine filled gauges must not be used with strong oxidisers such as chlorine, nitric acid or hydrogen peroxide, and NOSHOK rules them out for oxygen. Gauges for oxygen are cleaned to ASME B40.100 Cleanliness Level IV and marked \"for oxygen service, use no oil\", as Ashcroft explains in its note on " + ext("https://blog.ashcroft.com/cleaning-for-oxygen-service", "cleaning gauges for oxygen service") + ". For the PLUS! option on oxygen, Ashcroft offers a silicone free version."),
    h2("safety", "Case Safety and Filled Gauges"),
    p("EN 837 defines safety levels for the case. WIKA's " + ext("https://blog.wika.com/knowhow/stainless-steel-pressure-gauge-in-safety-version-selection-help/", "safety version selection help") + " sums them up: S1 has a blowout back, and S3 combines a solid baffle wall with a blowout back. On gas, use at least S1 up to 25 bar and S3 above 25 bar. Under EN 837 Part 2, a case filled gauge on a liquid medium should be at least S1."),
    h2("select", "Selection Checklist"),
    checklist([
        ("Check for vibration and pulsation", "Pumps and compressors point to a filled case, a snubber or both."),
        ("Check the ambient range", "Glycerine for normal plant duty; silicone for cold or hot ambient; read the datasheet limits."),
        ("Check the process temperature", "Above the case rating, add a siphon, capillary or diaphragm seal."),
        ("Check the case safety level", "Specify S1 or S3 to EN 837 for gas service and filled gauges."),
    ]),
    p("Our " + link("/how-to-select-a-pressure-gauge", "pressure gauge selection guide") + " covers range, size and connection. For more background, browse these " + ext("https://www.instrumentationblog.in/category/process-instrumentation/pressure-measurement/", "pressure measurement articles") + "."),
    h2("mistakes", "Common Mistakes to Avoid"),
    mistakes([
        ("Leaving the vent closed.", "On low ranges the trapped case pressure shifts the reading as the temperature changes."),
        ("Using glycerine on oxygen or chlorine.", "Use a dry gauge cleaned for oxygen service, or a halocarbon fill."),
        ("Topping up or changing the fill on site.", "Gauges with contacts may need an insulating oil, and a different fill changes the behaviour."),
    ]),
    h2("faq", "Frequently Asked Questions"),
    faq([
        ("Is a liquid filled pressure gauge more accurate?", "NOSHOK quotes the same ±0.5% of full scale for its dry and filled process gauges. The difference shows under vibration: in WIKA's test the filled gauge held its zero offset to 0.8% after 200 hours."),
        ("Glycerine or silicone?", "Glycerine for most plant duty. WIKA switches to silicone oil below minus 20 °C or above +60 °C."),
        ("Do I need to vent a liquid filled gauge?", "WIKA says yes for ranges of 300 psi or less, right after installation."),
    ]),
]
