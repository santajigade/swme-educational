META = {
    "category": "gas-detection-guides",
    "title": "Combustible Gas Detector Response Factors and Cross Calibration",
    "keyword": "response factors",
    "subtitle": "Why a %LEL detector reads each gas differently, how to apply a correction factor from the maker's table, a worked propane example, cross calibration with propane or pentane, and why infrared sensors need their own curves",
    "meta_title": "Gas Detector Response Factors and Cross Calibration",
    "meta_description": "LEL detector response factors explained: why gases read differently, a RAE correction factor table, worked propane example, pentane cross calibration and IR.",
    "summary": "How to turn a methane scale %LEL reading into the gas you actually have, which calibration gas to choose, and where correction factors stop being reliable.",
    "card_title": "Gas Detector Response Factors",
    "author": "SWME Technical Staff",
    "published": "2026-12-06",
    "status": "published",
    "sort_order": 14,
    "thumbnail": "thumbnail.webp",
    "infographic": {
        "layout": "steps",
        "title": "Using a %LEL Correction Factor",
        "alt": "Infographic in four steps: name the target gas, find its factor in the table for that exact sensor, multiply the reading by the factor, then calibrate on the target gas or set alarms on the corrected scale",
        "steps": [
            ["Name the gas", "List the flammable gases that can actually reach the detector."],
            ["Find its factor", "Use the table for that exact sensor and calibration gas. RAE gives 1.4 for propane on methane."],
            ["Multiply", "20 %LEL on the methane scale × 1.4 = 28 %LEL propane."],
            ["Calibrate or set alarms", "Calibrate on the target gas where you can, or enter the factor and set alarms on the corrected scale."],
        ],
    },
}

_C = "#2b8a3e"
_T = "#1f6a2f"


def _t(x, y, s, size=13, w="700", fill=_T, anchor="start"):
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{size}" font-weight="{w}" fill="{fill}">{s}</text>'


# Honeywell Analytics application note on equivalent gas mixtures: relative response, methane = 100
_RR = [("Ammonia", 140), ("Hydrogen", 120), ("Methane", 100), ("Propane", 65), ("Butane", 60),
       ("Gasoline", 60), ("Pentane", 55), ("Hexane", 50), ("Octane", 40), ("Toluene", 40)]
_X0, _K, _Y0, _BH, _GAP = 170, 3.6, 60, 22, 8


def _bars():
    out = []
    for v in (0, 50, 100, 150):
        x = _X0 + v * _K
        out.append(f'<line x1="{x:.0f}" y1="{_Y0 - 8}" x2="{x:.0f}" y2="{_Y0 + 10 * (_BH + _GAP)}" stroke="#dee2e6" stroke-width="1"/>')
        out.append(_t(f"{x:.0f}", _Y0 + 10 * (_BH + _GAP) + 18, str(v), 12, "400", "#555", "middle"))
    for i, (g, v) in enumerate(_RR):
        y = _Y0 + i * (_BH + _GAP)
        col = "#495057" if g == "Methane" else (_C if v < 100 else "#74b816")
        out.append(_t(_X0 - 10, y + 16, g, 13, "600", "#343a40", "end"))
        out.append(f'<rect x="{_X0}" y="{y}" width="{v * _K:.0f}" height="{_BH}" rx="3" fill="{col}"/>')
        out.append(_t(f"{_X0 + v * _K + 8:.0f}", y + 16, str(v), 13, "700", _T))
    xm = _X0 + 100 * _K
    out.append(f'<line x1="{xm:.0f}" y1="{_Y0 - 14}" x2="{xm:.0f}" y2="{_Y0 + 10 * (_BH + _GAP)}" stroke="#c92a2a" stroke-width="2" stroke-dasharray="6,4"/>')
    out.append(_t(f"{xm:.0f}", _Y0 - 20, "Methane = 100", 12, "700", "#c92a2a", "middle"))
    out.append(_t(_X0 + 75 * _K, _Y0 + 10 * (_BH + _GAP) + 40, "Response to equal %LEL, methane = 100", 13, "600", "#343a40", "middle"))
    return "".join(out)


BODY = [
    takeaways([
        "A %LEL detector reads true only for its calibration gas. Other gases read high or low.",
        "Response factors convert the reading: true %LEL = reading × factor, for one sensor model and one calibration gas.",
        "Industrial Scientific treats its factors as estimates, plus or minus 25% for new sensors.",
        "Infrared sensors have nonlinear, gas specific curves and cannot see hydrogen.",
    ]),
    p("A %LEL detector calibrated on methane does not read 20 %LEL when it sees 20 %LEL of propane, hexane or toluene. Each gas gives a different signal, and <strong>response factors</strong> (also called correction or correlation factors) tell you how big the difference is. SWME supplies " + link("/gas-detectors", "gas detectors") + "."),
    toc([("why", "Why each gas reads differently"), ("factors", "How response factors work"), ("table", "A published correction factor table"),
         ("cross", "Cross calibration with propane or pentane"), ("ir", "Infrared sensors are different"), ("unknown", "When the gas is unknown"),
         ("mistakes", "Common mistakes"), ("faq", "FAQ")]),
    h2("why", "Why Each Gas Reads Differently"),
    p("A catalytic bead sensor burns gas on a heated bead and measures the heat. Honeywell's technical note TN 205 explains that the output is directly proportional to the rate at which combustible gas molecules diffuse to the bead. Heavier hydrocarbons diffuse more slowly, so the reading may be lower than the actual concentration. RAE Systems says this makes the sensor much more sensitive to hydrogen and methane than to heavy molecules such as kerosene."),
    p("Honeywell's application note on " + ext("https://www.honeywellanalytics.com/~/media/honeywell-analytics/products/multipro/documents/english/equivalent-gas-mixtures.pdf?la=en", "equivalent calibration gas mixtures") + " puts numbers on it. With methane set to 100, propane gives 65, pentane 55 and toluene 40, a spread of roughly three times between the hardest and easiest gases. The %LEL scale itself is covered in our guide to " + link("/lel-and-uel-explained", "LEL and UEL") + "."),
    svg(_bars(), "Catalytic sensor response to equal %LEL of each gas, methane = 100 (Honeywell Analytics data)", 420),
    h2("factors", "How Response Factors Work"),
    p("RAE Systems by Honeywell describes three ways to use a factor in its " + ext("https://www.instrumart.com/assets/Correction-Factors-for-LEL-Sensors.pdf", "technical note TN 156 on LEL correction factors") + ":"),
    rows([
        ("Manual", "Calibrate on methane, then multiply the reading by the factor."),
        ("Stored factor", "Calibrate on methane and select the factor in the instrument, which then reads the target gas directly."),
        ("Corrected span", "Apply methane span gas but enter its %LEL multiplied by the factor as the span value."),
    ]),
    p("Honeywell TN 205 notes that the higher the factor, the lower the sensitivity. Response factors above 1 mean the detector reads low."),
    INFOGRAPHIC,
    h3("Worked example"),
    p("A RAE detector calibrated on methane shows 20 %LEL near a propane leak. TN 156 gives propane a factor of 1.4, so the true value is 20 × 1.4 = 28 %LEL propane. With a propane LEL of 2.1% by volume, that is 0.28 × 2.1 = about 0.59% propane in air. For hexane (factor 2.1) the same 20 %LEL display would mean 42 %LEL."),
    svg_chain(["Calibrated|on methane", "Display|20 %LEL", "× factor 1.4|(RAE, propane)", "True value|28 %LEL propane"],
              "Applying a correction factor to a methane scale reading",
              ["Span gas", "Methane scale", "Sensor's own table", "0.59% by volume"]),
    p("On a fixed detector sending 0 to 100 %LEL as 4 to 20 mA, the " + ext("https://zentacalculator.com/engineering/4-20ma-scaling/", "4 to 20 mA scaling calculator") + " turns the loop current into the methane scale reading before you apply the factor."),
    h2("table", "A Published Correction Factor Table"),
    p("The values below come from RAE TN 156, for its catalytic LEL sensor calibrated on methane. RAE says a pentane scale factor is the methane factor divided by 2.1, which gives the last column. The factors apply to new sensors and named ToxiRAE Pro and MultiRAE firmware versions."),
    table(["Gas", "LEL (% vol)", "Factor, methane calibration", "Factor, pentane calibration"], [
        ["Methane", "5", "1.0", "0.48"], ["Hydrogen", "4", "1.0", "0.48"], ["Ethane", "3", "1.4", "0.67"],
        ["Propane", "2.1", "1.4", "0.67"], ["n Butane", "1.9", "1.9", "0.90"], ["n Pentane", "1.5", "2.1", "1.00"],
        ["n Hexane", "1.1", "2.1", "1.00"], ["n Heptane", "1.1", "2.5", "1.19"], ["n Octane", "1", "2.7", "1.29"],
        ["Toluene", "1.1", "2.4", "1.14"], ["Methanol", "6", "1.6", "0.76"], ["Ethanol", "3.3", "1.8", "0.86"],
        ["Acetone", "2.5", "1.9", "0.90"], ["Gasoline", "1.3", "2.6", "1.24"],
    ]),
    h3("Why you cannot borrow another maker's factors"),
    p("Response factors belong to one sensor design, so the same gas gets different numbers from different makers:"),
    rows([
        ("Propane on methane", "RAE 1.4, BW GasAlert MicroClip XL (Honeywell TN 205) 1.7, Industrial Scientific 1.62."),
        ("Hydrogen on methane", "RAE 1.0, BW 0.8, Industrial Scientific 0.94."),
        ("Accuracy", "Industrial Scientific's " + ext("https://indsci.com/training/general-gas-education/lel-correlation-factors", "LEL correlation factor chart") + " calls its values estimates only, plus or minus 25% for new sensors."),
    ]),
    p("Ageing adds error. RAE warns that methane response may fall faster than heavier hydrocarbon response, so an old methane calibrated sensor can overestimate other gases. Silicone poisoning also hits methane first, as our guide to " + link("/catalytic-bead-sensor-poisoning", "catalytic bead sensor poisoning") + " explains."),
    dyk("RAE and Honeywell both say not to rely on catalytic %LEL readings below 10% oxygen by volume, whatever factor you apply."),
    h2("cross", "Cross Calibration with Propane or Pentane"),
    p("Cross calibration means spanning on a surrogate gas so the detector reads another. The surrogate decides which gases read high or low. An " + ext("https://ishn.com/articles/82549-calibrating-combustible-gas-sensors", "ISHN article on calibrating combustible gas sensors") + " says methane calibration makes many gases read dangerously low, pentane makes many read excessively high, and propane puts most close to actual."),
    p("Honeywell sells methane blends that mimic these scales: 1.62% methane by volume (32 %LEL) gives the same response as 50 %LEL propane, and 1.25% methane matches 50 %LEL pentane."),
    twocol([
        ("Propane or pentane calibration", "bi-arrow-up-circle", [
            "RAE: avoids factor changes as the sensor ages",
            "Industrial Scientific: pentane is more conservative for many gases",
            "RAE: use only where methane is known to be absent",
        ]),
        ("Methane calibration", "bi-bullseye", [
            "Industrial Scientific: suits landfill, biogas, wastewater and gas utilities",
            "Heavier hydrocarbons read low",
        ]),
    ]),
    p("Industrial Scientific's " + ext("https://www.indsci.com/en/blog/your-lel-sensor-is-only-as-accurate-as-the-calibration-gas-behind-it", "note on choosing LEL calibration gas") + " gives a propane example: 10 %LEL on a methane calibration is about 16.2 %LEL propane, and a pentane calibrated monitor reads about 8 %LEL. Our " + link("/bump-test-vs-calibration-gas-detectors", "bump test vs calibration guide") + " covers span intervals, these " + ext("https://www.instrumentationblog.in/category/process-instrumentation/calibration/", "instrument calibration articles") + " cover the general procedure, and SWME's " + link("/test-calibration", "test and calibration equipment") + " covers regulators and gas."),
    h2("ir", "Infrared Sensors Are Different"),
    p("Honeywell TN 205 says NDIR sensors are factory calibrated linear to methane, but respond nonlinearly to other hydrocarbons, which usually read higher (ethylene is an exception). That makes correction factors hard to determine. NDIR cannot detect hydrogen or acetylene, but needs no oxygen."),
    p("Makers use stored curves instead. MSA's " + ext("https://docs.msasafety.com/x5000/en-us/ULTIMA%20X5000%20Gas%20monitor/Appendix__Calibration_Gu.htm", "calibration guide for the ULTIMA X5000 XIR PLUS") + " sets pentane as curve 5, calibrated with 0.6% propane and a span value of 33 %LEL (North American LEL), and notes the sensor is performance approved only for methane and propane. SST Sensing gives propane based factors for Dynament NDIR sensors (pentane 0.89, hexane 0.80) and says methane needs its own configuration. For a fixed example, see the " + link("/blog/vanguard-wireless-hart-gas-detector-uae", "Vanguard WirelessHART gas detector") + "; our " + link("/types-of-gas-sensors", "types of gas sensors") + " guide compares technologies."),
    h2("unknown", "When the Gas Is Unknown or Mixed"),
    p("ISHN notes that gases reading below the calibration standard are the more dangerous error, and Industrial Scientific says factors are harder to rely on in mixtures. To keep response factors working on the safe side:"),
    checklist([
        ("Calibrate on the target gas when it is known", "Honeywell and RAE both give this as the most accurate option."),
        ("Otherwise, choose a scale that reads high, not low", "Pick the calibration gas or factor under which the gases present read above their true %LEL, since ISHN calls low readings the more dangerous error."),
        ("Keep alarms low", "Honeywell says a 10 %LEL alarm keeps relative response errors small."),
        ("Match the factor to the sensor", "Use the table for that model and calibration gas."),
        ("Check oxygen and hydrogen", "Catalytic readings fail below 10% oxygen; IR cannot see hydrogen."),
    ]),
    h2("mistakes", "Common Mistakes to Avoid"),
    mistakes([
        ("Using another maker's factor.", "Propane ranges from 1.4 to 1.7 across RAE, Industrial Scientific and BW tables."),
        ("Applying catalytic factors to an IR detector.", "Use the maker's IR gas table."),
        ("Calibrating on pentane where methane can appear.", "RAE recommends propane or pentane calibration only where methane is known to be absent, because methane response can fall faster as the sensor ages."),
        ("Treating a corrected reading as exact.", "Industrial Scientific quotes plus or minus 25% for new sensors."),
    ]),
    h2("faq", "Frequently Asked Questions"),
    faq([
        ("What are response factors on a %LEL detector?", "Multipliers that convert a reading on the calibration gas scale into %LEL of the gas present, for example 1.4 for propane on a RAE methane calibration."),
        ("Is it better to calibrate on methane or pentane?", "Use the target gas if known. Pentane is more conservative for many hydrocarbons, but RAE advises it only where methane is known to be absent."),
        ("Can an infrared detector use the same factors?", "No. IR response is nonlinear and gas specific. Use the maker's gas curves."),
    ]),
]
