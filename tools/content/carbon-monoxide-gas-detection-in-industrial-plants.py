META = {
    "category": "gas-detection-guides",
    "title": "Carbon Monoxide Gas Detection in Industrial Plants: Limits, Sensors and Alarm Levels",
    "keyword": "carbon monoxide gas detection",
    "subtitle": "Where CO comes from on site, exposure limits from OSHA, NIOSH, ACGIH and the EU, what each concentration does to people, electrochemical sensors and hydrogen interference, alarm setpoints, placement and testing",
    "meta_title": "Carbon Monoxide Gas Detection in Industrial Plants",
    "meta_description": "Carbon monoxide gas detection for plants: exposure limits, health effects, H2 compensated sensors, typical alarm setpoints, mounting height and bump testing.",
    "summary": "What plants need to know about CO: limits from OSHA, NIOSH, ACGIH and the EU, how electrochemical sensors work, hydrogen cross sensitivity, alarm levels and placement.",
    "card_title": "Carbon Monoxide Gas Detection",
    "author": "SWME Technical Staff",
    "published": "2026-12-04",
    "status": "published",
    "sort_order": 13,
    "thumbnail": "thumbnail.webp",
    "infographic": {
        "layout": "compare",
        "title": "Hydrogen Interference on CO Sensors",
        "alt": "Infographic comparing three CO sensor types exposed to 100 ppm hydrogen: a standard CO sensor reads about 22 ppm, a CO/H2 low sensor 5% or less, and a CO/H2 null sensor 1% or less",
        "columns": [
            ["Standard CO", ["100 ppm H₂ reads as about 22 ppm CO", "Three electrodes in a common electrolyte"]],
            ["CO/H₂ low", ["Reads 5% or less of the H₂ present", "Two electrodes plus a catalyst"]],
            ["CO/H₂ null", ["Reads 1% or less of the H₂ present", "Four electrodes; subtracts the H₂ signal"]],
        ],
    },
}

_C = "#2b8a3e"
_T = "#1f6a2f"


def _t(x, y, s, size=13, w="700", fill=_T, anchor="middle"):
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{size}" font-weight="{w}" fill="{fill}">{s}</text>'


_Y0 = 320
_K = 16  # px per % COHb


def _y(v):
    return _Y0 - v * _K


_DATA = [("10", 1.6), ("20", 3.2), ("25", 3.9), ("30", 4.7), ("50", 7.6), ("100", 14.0)]


def _bars():
    out = []
    for i, (ppm, v) in enumerate(_DATA):
        x = 140 + i * 85
        out.append(f'<rect x="{x}" y="{_y(v):.0f}" width="50" height="{v * _K:.0f}" rx="4" fill="{_C}"/>')
        out.append(_t(x + 25, _y(v) - 8, f"{v}%", 13, "700", _T))
        out.append(_t(x + 25, _Y0 + 20, ppm, 13, "600", "#495057"))
    return "".join(out)


_diag = (
    # axes
    f'<line x1="100" y1="{_Y0}" x2="640" y2="{_Y0}" stroke="#495057" stroke-width="2"/>'
    + f'<line x1="100" y1="{_Y0}" x2="100" y2="{_y(16)}" stroke="#495057" stroke-width="2"/>'
    + "".join(f'<line x1="94" y1="{_y(v):.0f}" x2="100" y2="{_y(v):.0f}" stroke="#495057" stroke-width="1.5"/>'
              + _t(88, _y(v) + 4, f"{v}%", 11, "600", "#868e96", "end") for v in (0, 5, 10, 15))
    # baseline band
    + f'<rect x="101" y="{_y(2):.0f}" width="539" height="{_K:.0f}" fill="#e9ecef" opacity="0.8"/>'
    # BEI line
    + f'<line x1="101" y1="{_y(3.5):.0f}" x2="640" y2="{_y(3.5):.0f}" stroke="#e67700" stroke-width="2" stroke-dasharray="6,4"/>'
    + _bars()
    + _t(652, _y(3.5) - 4, "ACGIH BEI 3.5%", 12, "700", "#e67700", "start")
    + _t(652, _y(3.5) + 12, "at end of shift", 11, "400", "#e67700", "start")
    + _t(652, _y(1.5) + 2, "Non smoker", 11, "600", "#868e96", "start")
    + _t(652, _y(1.5) + 16, "baseline 1 to 2%", 11, "400", "#868e96", "start")
    + _t(370, _Y0 + 45, "CO in air, ppm", 13, "700", "#495057")
    + _t(30, 180, "COHb in blood", 13, "700", "#495057", "middle").replace("<text ", '<text transform="rotate(-90 30 180)" ')
    + _t(400, 36, "Equilibrium carboxyhaemoglobin for steady exposure (UKHSA)", 14, "700", _T)
)

BODY = [
    takeaways([
        "CO is colourless and odourless, with a relative gas density of 0.97, so people cannot sense it, and its density is close to that of air.",
        "Limits range from 50 ppm (OSHA PEL) down to 20 ppm over 8 hours under EU Directive 2017/164.",
        "Electrochemical sensors do most CO detection. Standard cells also respond to hydrogen, so steel mills and power plants use hydrogen compensated cells.",
        "Mount fixed detectors in the breathing zone, about 4 to 6 ft (1.2 to 1.8 m) above the floor, and bump test portables before each day's use.",
    ]),
    p("<strong>Carbon monoxide gas detection</strong> protects people in boiler houses, furnace areas, warehouses with engine driven forklifts and enclosed car parks. OSHA's fact sheet names the internal combustion engine as one of the most common workplace sources, along with forges, blast furnaces and coke ovens. SWME supplies fixed and portable " + link("/gas-detectors", "gas detectors") + " with CO sensors."),
    toc([("props", "Properties of CO"), ("limits", "Exposure limits"), ("health", "Health effects"), ("sources", "Where CO comes from"),
         ("sensors", "Sensor technologies"), ("alarms", "Alarm setpoints"), ("place", "Where to mount detectors"),
         ("test", "Bump testing and calibration"), ("standards", "Standards"), ("mistakes", "Common mistakes"), ("faq", "FAQ")]),
    h2("props", "Properties of Carbon Monoxide"),
    p("The " + ext("https://www.cdc.gov/niosh/npg/npgd0105.html", "NIOSH pocket guide entry for carbon monoxide") + " describes a colourless, odourless gas with a molecular weight of 28.0 and a relative gas density of 0.97. It is also flammable, with an LEL of 12.5% and a UEL of 74%. For converting units, 1 ppm = 1.15 mg/m³. MSA lists its density as similar to air."),
    h2("limits", "Exposure Limits"),
    table(["Limit", "Value", "Source"], [
        ["OSHA PEL, 8 h TWA", "50 ppm (55 mg/m³)", "NIOSH pocket guide"],
        ["NIOSH REL, TWA", "35 ppm (40 mg/m³)", "NIOSH pocket guide"],
        ["NIOSH ceiling", "200 ppm (229 mg/m³)", "NIOSH pocket guide"],
        ["IDLH", "1,200 ppm", "NIOSH pocket guide"],
        ["ACGIH TLV, TWA", "25 ppm (29 mg/m³)", "ATSDR"],
        ["Cal/OSHA PEL", "25 ppm TWA, 200 ppm STEL", "OSHA chemical data"],
        ["EU indicative limit", "20 ppm (23 mg/m³) 8 h, 100 ppm (117 mg/m³) 15 min", "Directive 2017/164"],
    ]),
    p("The " + ext("https://eur-lex.europa.eu/eli/dir/2017/164/oj/eng", "EU Directive 2017/164") + " had to be transposed by 21 August 2018, with a transition for underground mining and tunnelling to 21 August 2023 at the latest. HSENI notes that UK mining and tunnelling used 30 ppm and 200 ppm until that date before moving to 20 and 100 ppm. ACGIH also sets a biological exposure index of 3.5% carboxyhaemoglobin (COHb) at the end of a shift."),
    h2("health", "What Each Concentration Does"),
    p("CO harms by binding to haemoglobin and forming COHb. The UK Health Security Agency's " + ext("https://www.gov.uk/government/publications/carbon-monoxide-properties-incident-management-and-toxicology/carbon-monoxide-toxicological-overview", "toxicological overview of carbon monoxide") + " gives the COHb level the blood settles at for steady exposure, plotted below. It puts the normal baseline at 1 to 2% for non smokers and 5 to 10% for smokers, treats 30% or more as severe exposure, and notes that headache occurs in 90% of poisonings."),
    svg(_diag, "Equilibrium COHb for steady CO exposure from UKHSA: 1.6% at 10 ppm, 3.2% at 20 ppm, 3.9% at 25 ppm, 4.7% at 30 ppm, 7.6% at 50 ppm and 14.0% at 100 ppm, against the ACGIH biological exposure index of 3.5%", 380),
    table(["CO in air", "Exposure time", "Effect"], [
        ["35 ppm", "6 to 8 h", "Headache and dizziness"],
        ["200 ppm", "2 to 3 h", "Mild frontal headache, loss of judgement"],
        ["400 ppm", "1 to 2 h", "Frontal headache and nausea; life threatening after 3 h"],
        ["800 ppm", "45 min", "Dizziness, nausea, convulsions; possible death within 2 h"],
        ["1,600 ppm", "20 min", "Death in under 2 h"],
        ["6,400 ppm", "1 to 2 min", "Death in under 20 min"],
    ]),
    p("The table comes from an OSHA grant funded confined space handout. Our guide to " + link("/gas-detection-in-confined-spaces", "gas detection in confined spaces") + " covers entry monitoring."),
    dyk("UKHSA says haemoglobin binds CO about 245 times more strongly than oxygen. Breathing air, half the COHb clears in about 320 minutes; on 100% oxygen that falls to about 80 minutes."),
    h2("sources", "Where CO Comes From in a Plant"),
    p("CO comes from incomplete combustion of fuel. OSHA lists welders, forklift operators and firefighters among the workers at risk, and boiler rooms, warehouses, refineries and steel production among the higher risk settings. MSA adds generators, industrial furnaces, boilers and burners, and coal fired steel furnaces. The Honeywell Gas Book lists enclosed car parks and boiler rooms as places that need CO monitoring."),
    h2("sensors", "Sensors for Carbon Monoxide Gas Detection"),
    p("Most CO detectors use an electrochemical cell. The Honeywell Gas Book describes three electrodes in a common electrolyte, with a current proportional to the gas concentration and a typical life of 1 to 3 years. Semiconductor sensors run heated to about 200 to 250 °C and are, in Honeywell's words, not very specific and rather unreliable for industrial applications. Infrared sensors respond in typically under 10 seconds. Our " + link("/types-of-gas-sensors", "types of gas sensors") + " guide compares the principles."),
    p("Hydrogen is the problem gas. Industrial Scientific's article on " + ext("https://www.indsci.com/en/blog/carbon-monoxide-sensors-how-do-they-differ-and-why-does-cross-interference-matter", "CO sensor cross interference") + " shows a standard CO sensor reading about 22 ppm when exposed to 100 ppm of hydrogen. A CO/H₂ low sensor uses two electrodes and a catalyst to cut that to 5% or less, and a CO/H₂ null sensor uses four electrodes and subtracts the hydrogen reading to reach 1% or less. Steel mills and power plants are typical users."),
    INFOGRAPHIC,
    p("Sensor datasheets show the same effect. The SGX CO Mini reads under 30 ppm on 100 ppm of hydrogen, covers 0 to 1,000 ppm and is specified for over 24 months of life and minus 30 to +50 °C."),
    h2("alarms", "Alarm Setpoints"),
    table(["Detector", "Low alarm", "High alarm", "STEL / TWA"], [
        ["Honeywell BW Clip", "35 ppm", "200 ppm", "Not listed"],
        ["Blackline", "35 ppm", "200 ppm", "50 ppm / 35 ppm"],
        ["MSA ALTAIR 4XR", "25 ppm", "100 ppm", "100 ppm / 25 ppm"],
    ]),
    p("These are factory defaults; the BW Clip alarms, for example, adjust from 5 to 200 ppm. The 35 and 200 ppm pair matches the NIOSH REL and ceiling; the MSA pair sits closer to the ACGIH TLV. When you set relay thresholds on a fixed transmitter, the " + ext("https://zentacalculator.com/engineering/4-20ma-scaling/", "4 to 20 mA scaling calculator") + " converts each setpoint into the loop current for your range."),
    h2("place", "Where to Mount Detectors"),
    p("MSA's " + ext("https://assetlibrary.msasafety.com/m/4cbda5a054f5599a/original/07-2046-MC-Guide-to-Sensor-Selection-and-Placement-pdf.pdf", "guide to sensor selection and placement") + " puts CO sensors at or near breathing level, usually 4 to 6 ft from the floor, and away from entrances and fresh air vents. Our " + link("/gas-detector-placement-guide", "gas detector placement guide") + " covers the general rules for other gases."),
    twocol([
        ("Fixed detectors", "bi-building", [
            "Boiler rooms and enclosed car parks",
            "Car parks: about 50 ft coverage radius per sensor, 4 to 6 ft high (Kele)",
            "California Title 24: at least 1 CO sensor per 5,000 sq ft and 2 per zone",
            "UAE: covered car parks, per Crowcon's Mall of the Emirates release",
        ]),
        ("Personal monitors", "bi-person-badge", [
            "OSHA advises personal CO monitors with audible alarms",
            "Welders, forklift operators and firefighters",
            "Bump test before each day's use",
            "See " + link("/portable-vs-fixed-gas-detectors", "portable vs fixed gas detectors"),
        ]),
    ]),
    p("Kele notes that the International Mechanical Code from 2021 requires both CO and NO₂ detection in parking garages, with UL 2075 listed detectors. Crowcon's release says CO detectors are mandatory in all covered car parks in the UAE and that Mall of the Emirates installed 660 of them. Where you need to size ventilation for such a space, the " + ext("https://zentacalculator.com/engineering/air-changes-per-hour/", "air changes per hour calculator") + " works out the rate from room volume and airflow."),
    h2("test", "Bump Testing and Calibration"),
    checklist([
        ("Before each day's use", "Bump test or calibration check portables, as ISEA recommends in OSHA's bulletin."),
        ("Monthly", "Industrial Scientific recommends monthly calibration."),
        ("After an incident", "Recalibrate after a drop, water exposure, a failed bump test or an over range exposure."),
        ("Electrochemical cell life", "Plan for replacement within the 1 to 3 year typical life."),
    ]),
    p("Our guide to " + link("/bump-test-vs-calibration-gas-detectors", "bump test vs calibration") + " explains the difference, and these " + ext("https://www.instrumentationblog.in/category/process-instrumentation/analytical-measurements/", "analytical measurement articles") + " cover gas analysis more widely."),
    h2("standards", "Standards"),
    rows([
        ("EN 45544", "Part 1 (2015) covers personal, portable, transportable and fixed apparatus for toxic gases in workplace atmospheres. Domestic devices are excluded."),
        ("UL 2075", "Fixed, portable and transportable toxic and combustible gas detectors."),
        ("UL 2034", "Residential CO alarms, not industrial detectors."),
    ]),
    h2("mistakes", "Common Mistakes to Avoid"),
    mistakes([
        ("Using a standard CO cell where hydrogen is present.", "100 ppm of H₂ can read as about 22 ppm of CO. Specify an H₂ compensated sensor."),
        ("Mounting CO sensors at ceiling height.", "CO is close to air in density; MSA puts it in the breathing zone."),
        ("Placing detectors next to doors or fresh air vents.", "MSA says to avoid entrances and fresh air vents."),
        ("Relying on a semiconductor sensor for safety.", "Honeywell calls them not very specific and rather unreliable for industrial use."),
    ]),
    h2("faq", "Frequently Asked Questions"),
    faq([
        ("At what height should a CO detector be mounted?", "In the breathing zone, about 4 to 6 ft (1.2 to 1.8 m) from the floor, according to MSA."),
        ("What alarm levels are used for carbon monoxide gas detection?", "Common factory defaults are 35 ppm and 200 ppm, matching the NIOSH REL and ceiling. Some detectors use 25 and 100 ppm."),
        ("Does hydrogen affect CO detectors?", "Yes. Standard electrochemical CO cells respond to hydrogen. A CO/H₂ low or null sensor cuts this interference to 5% or 1% or less."),
    ]),
]
