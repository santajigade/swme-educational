META = {
    "category": "gas-detection-guides",
    "title": "Hydrogen Gas Detection in Industrial Plants",
    "keyword": "hydrogen gas detection",
    "subtitle": "Where hydrogen leaks come from, why it behaves differently from hydrocarbon gases, which sensor technologies can see it, and how to set alarm levels, response times and detector positions",
    "meta_title": "Hydrogen Gas Detection in Industrial Plants",
    "meta_description": "Hydrogen gas detection: flammable range, sensor types (catalytic, thermal conductivity, electrochemical, MOS), alarm levels, placement and battery rooms.",
    "summary": "Hydrogen is light, invisible when burning and flammable from 4 to 75%. How to choose a sensor, set alarm levels and place detectors in a plant.",
    "card_title": "Hydrogen Gas Detection",
    "author": "SWME Technical Staff",
    "published": "2026-12-09",
    "status": "published",
    "sort_order": 16,
    "thumbnail": "thumbnail.webp",
    "infographic": {
        "layout": "levels",
        "title": "Hydrogen Risk Levels in Air (NREL)",
        "alt": "Infographic of hydrogen risk levels from NREL: trace 0.1 vol%, low 0.4 vol% or 10% of the LFL, medium 1 vol% or 25% of the LFL, elevated 4 vol% at the LFL, and high above 8 vol%",
        "top_label": "Highest risk",
        "bottom_label": "Lowest risk",
        "levels": [
            ["High", "Above 8.0 vol%, more than 200% of the LFL.", 0.95],
            ["Elevated", "4.0 vol%, the lower flammable limit itself.", 0.75],
            ["Medium", "1.0 vol%, 25% of the LFL. Also a usual alarm setting.", 0.5],
            ["Low", "0.4 vol%, 10% of the LFL. A usual alarm setting.", 0.3],
            ["Trace", "0.1 vol%, 2.5% of the LFL.", 0.1],
        ],
    },
}

_C = "#2b8a3e"
_T = "#1f6a2f"


def _t(x, y, s, size=12, w="600", fill="#343a40", anchor="middle"):
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{size}" font-weight="{w}" fill="{fill}">{s}</text>'


def _room():
    o = [arrow_defs(_C)]
    # room outline
    o.append('<rect x="40" y="40" width="470" height="290" fill="#f8f9fa" stroke="#495057" stroke-width="3"/>')
    o.append(_t(275, 350, "Battery room, side view", 12, "700", "#495057"))
    # hydrogen layer under ceiling
    o.append('<rect x="43" y="43" width="464" height="45" fill="#d8f1dd" opacity="0.9"/>')
    o.append(_t(275, 70, "Hydrogen collects under the ceiling", 12, "700", _T))
    # battery racks
    for x in (90, 230, 370):
        o.append(f'<rect x="{x}" y="230" width="90" height="100" fill="#dee2e6" stroke="#495057" stroke-width="2"/>')
        for k in range(3):
            o.append(f'<rect x="{x + 8 + k * 27}" y="214" width="20" height="16" fill="#868e96"/>')
    o.append(_t(275, 290, "Battery racks", 12, "700", "#495057"))
    # rising arrows
    for x in (135, 275, 415):
        o.append(f'<line x1="{x}" y1="205" x2="{x}" y2="100" stroke="{_C}" stroke-width="2.5" stroke-dasharray="6 5" marker-end="url(#ah)"/>')
    o.append(_t(205, 160, "H₂ rises,", 11, "600", _T))
    o.append(_t(205, 175, "14 times lighter than air", 11, "600", _T))
    # detector near ceiling
    o.append('<rect x="425" y="92" width="74" height="26" rx="5" fill="#2b8a3e"/>')
    o.append(_t(462, 110, "Detector", 11, "700", "#fff"))
    o.append('<line x1="462" y1="92" x2="462" y2="43" stroke="#495057" stroke-width="2"/>')
    # exhaust fan high
    o.append('<rect x="507" y="55" width="20" height="40" fill="#fff" stroke="#495057" stroke-width="2"/>')
    o.append(f'<line x1="512" y1="75" x2="545" y2="75" stroke="{_C}" stroke-width="2.5" marker-end="url(#ah)"/>')
    o.append(_t(543, 112, "Exhaust", 11, "600", "#495057"))
    # action ladder
    o.append('<rect x="575" y="40" width="205" height="250" rx="10" fill="#fff" stroke="#dee2e6" stroke-width="1.5"/>')
    o.append(_t(677, 64, "NREL battery room actions", 12, "700", _T))
    steps = [("10% LFL", "Start ventilation", "#2b8a3e"), ("25% LFL", "Alarm", "#e67700"), ("50% LFL", "Shut down charging", "#c92a2a")]
    for i, (lvl, act, col) in enumerate(steps):
        y = 90 + i * 64
        o.append(f'<rect x="590" y="{y}" width="175" height="50" rx="8" fill="{col}" opacity="0.12" stroke="{col}" stroke-width="1.5"/>')
        o.append(_t(677, y + 21, lvl, 13, "700", col))
        o.append(_t(677, y + 39, act, 12, "600", "#343a40"))
    o.append(_t(677, 283, "Charging stays off until inspected", 11, "500", "#495057"))
    return "".join(o)


BODY = [
    takeaways([
        "Hydrogen is flammable in air from 4 to 75% by volume, a far wider range than natural gas or propane.",
        "It is colourless and odourless, and its flame is pale blue and almost invisible.",
        "Infrared detectors cannot see hydrogen. Catalytic bead, thermal conductivity, electrochemical and metal oxide sensors can.",
        "NREL says alarms are usually set at 0.4 vol% (10% of the LFL) or 1 vol% (25% of the LFL), with detectors at high points.",
    ]),
    p("<strong>Hydrogen gas detection</strong> needs a different approach from hydrocarbon detection. The gas rises fast, spreads quickly, gives no smell or visible flame, and is invisible to the infrared sensors many plants use for methane and propane. SWME supplies fixed and portable " + link("/gas-detectors", "gas detectors") + " for hydrogen and other flammable gases."),
    toc([("where", "Where hydrogen leaks occur"), ("hazards", "Why hydrogen is different"), ("sensors", "Sensors for hydrogen gas detection"),
         ("alarms", "Alarm levels and response time"), ("placement", "Detector placement"), ("upkeep", "Calibration and standards"),
         ("mistakes", "Common mistakes"), ("faq", "FAQ")]),
    h2("where", "Where Hydrogen Leaks Occur"),
    p("Sensidyne lists refineries (hydrocracking and hydrotreating), ammonia and methanol plants, hydrogen cooled generators, battery charging, electrolysers and reformers on skids, fuel cells, fuelling stations, pulp and paper mills, metal annealing and semiconductor plants. In its " + ext("https://sensidyne.com/application/hydrogen-detection/", "guide to hydrogen detection") + ", it also names the usual leak points: valves, flanges, regulators and compressor seals."),
    p("Battery rooms need their own attention. NREL says lead acid backup batteries can generate hydrogen as a by product, and that relatively high and potentially dangerous levels occur only when the system is overcharged."),
    h2("hazards", "Why Hydrogen Is Different"),
    rows([
        ("Flammable range", "4 to 75 vol% in air (NOAA CAMEO and NREL). See " + link("/lel-and-uel-explained", "LEL and UEL explained") + " for how this compares with other gases."),
        ("Buoyancy", "TÜV NORD gives a density of 0.0899 g/l at 0 °C, around 14 times lighter than air, and says it spreads quickly in all directions."),
        ("No warning", "Colourless and odourless, so nobody smells a leak."),
        ("Invisible flame", "CAMEO says it burns with a pale blue, almost invisible flame, and quotes emergency guidance to use a thermal camera or a broom handle to find it."),
        ("Autoignition", "1,065 °F according to CAMEO, which is about 574 °C."),
    ]),
    p("The NOAA " + ext("https://cameochemicals.noaa.gov/report?key=CH8729", "CAMEO Chemicals datasheet for hydrogen") + " has the full hazard and response data."),
    h2("sensors", "Sensors for Hydrogen Gas Detection"),
    p("Infrared is ruled out: hydrogen has no carbon hydrogen bond and does not absorb infrared, as our guide to the " + link("/infrared-gas-detector-working-principle", "infrared gas detector working principle") + " explains. The usable technologies, with figures from Sensidyne, are:"),
    table(["Sensor", "Range", "Limits"], [
        ["Catalytic bead", "Up to the LEL", "Needs typically more than 10 to 12% oxygen; poisoned by silicones, sulfur compounds and leaded vapours; can burn out at very high concentration"],
        ["Thermal conductivity", "0 to 100 vol%", "Poor at low concentrations, not specific to hydrogen"],
        ["Electrochemical", "Lower ppm range", "Life commonly 1 to 3 years; cross sensitive to CO and H₂S"],
        ["Metal oxide (MOS)", "Low ppm", "Cross sensitive to other combustible or reducing gases, affected by humidity, needs warm up"],
    ]),
    p("Honeywell's thermal conductivity leak detector, for example, reads 0 to 4% on its CAN output or 0 to 10% on its analogue output, responds in under 2 seconds and is rated for more than 10 years of sensor life. For catalytic sensors, our guide to " + link("/catalytic-bead-sensor-poisoning", "catalytic bead sensor poisoning") + " covers what to keep away from them, and " + link("/types-of-gas-sensors", "types of gas sensors") + " compares the technologies in general."),
    dyk("A 2024 review in Energies lists ISO 26142 as the product standard for stationary hydrogen detection apparatus. It covers precision, response time, stability, measuring range, selectivity and poisoning."),
    h2("alarms", "Alarm Levels and Response Time"),
    INFOGRAPHIC,
    p("NREL's " + ext("https://www.nrel.gov/docs/fy12osti/55645.pdf", "report on sensors for hydrogen gas detection") + " says hydrogen safety alarms are usually set below the LFL, typically at either 0.4 vol% (10% of the LFL) or 1 vol% (25% of the LFL). Sensidyne suggests a low alarm at 10 to 20% LEL and a high alarm at 25 to 50% LEL, and says the setting should never exceed 100% LEL."),
    p("For battery rooms NREL describes three stages: ventilation starts at 10% LFL, an alarm sounds at 25% LFL, and charging shuts down at 50% LFL until the system is inspected. On response time, NREL says facility monitors in places such as warehouses and battery rooms need a moderate response of about 30 seconds, while enclosures around pressurised hydrogen need about 1 second. A 30 second response is readily achieved with current technology; 1 second remains a problem."),
    h2("placement", "Detector Placement"),
    svg(_room(), "Hydrogen rising to the ceiling of a battery room, with the detector at the high point and NREL's ventilation, alarm and shutdown levels", 365),
    p("Hydrogen rises, so for hydrogen gas detection Sensidyne says sensors should generally go at high points: ceilings, roof peaks and the tops of enclosures, as well as close to the leak points listed above. NREL notes that where a sensor sits in a ventilation duct instead of near the ceiling, the gas is diluted, so a lower alarm level may be advisable. Our " + link("/gas-detector-placement-guide", "gas detector placement guide") + " covers mounting heights for gases of all densities."),
    p("NREL says six air changes per hour typically meet occupancy needs, and reports hydrogen events where ventilation had been switched off to save cost. The " + ext("https://zentacalculator.com/engineering/air-changes-per-hour/", "air changes per hour calculator") + " checks what your fan delivers for a given room volume."),
    h2("upkeep", "Calibration and Standards"),
    p("Sensidyne gives a typical calibration interval of 3 to 6 months for fixed detectors and recommends a bump test before each day's use for portable units. Our guide to " + link("/bump-test-vs-calibration-gas-detectors", "bump test vs calibration") + " explains the difference. For hazardous area approval, Sensidyne names ATEX, IECEx, UL, CSA and FM, and refers to NFPA 2, the Hydrogen Technologies Code, for ventilation and detection. The " + ext("https://mdpi.com/1996-1073/17/16/4059", "Energies review of hydrogen leak detection regulations") + " summarises the main standards."),
    h2("mistakes", "Common Mistakes"),
    mistakes([
        ("Fitting an infrared detector for hydrogen gas detection.", "It will not respond, whatever the concentration."),
        ("Mounting the detector low.", "Hydrogen rises and gathers under the ceiling."),
        ("Catalytic sensors in low oxygen.", "They need typically more than 10 to 12% oxygen to read."),
        ("Turning off battery room ventilation.", "NREL links hydrogen events to ventilation switched off to save cost."),
    ]),
    p("For a wireless option on remote skids, see our blog on the " + link("/blog/vanguard-wireless-hart-gas-detector-uae", "Vanguard WirelessHART gas detector") + ", and for background on sensors read these " + ext("https://www.instrumentationblog.in/category/process-instrumentation/analytical-measurements/", "analytical measurement articles") + "."),
    h2("faq", "Frequently Asked Questions"),
    faq([
        ("What is the LEL of hydrogen?", "4% by volume in air. The upper limit is 75%."),
        ("Can an infrared gas detector detect hydrogen?", "No. Hydrogen does not absorb infrared light. Use catalytic bead, thermal conductivity, electrochemical or metal oxide sensors."),
        ("Where should a hydrogen detector be mounted?", "At high points such as ceilings and the tops of enclosures, and close to likely leak points like valves, flanges and seals."),
    ]),
]
