META = {
    "category": "gas-detection-guides",
    "title": "Ammonia Gas Detection in Refrigeration Plants: Alarm Levels, Sensors and Placement",
    "keyword": "ammonia gas detection",
    "subtitle": "How R717 behaves when it leaks, exposure limits, IIAR 2, EN 378 and ISO 5149 alarm levels, which sensor suits which range, where to mount detectors and how often to test them",
    "meta_title": "Ammonia Gas Detection in Refrigeration Plants",
    "meta_description": "Ammonia gas detection for refrigeration: exposure limits, IIAR 2 and EN 378 alarm levels, electrochemical vs catalytic sensors, placement and calibration.",
    "summary": "What ammonia refrigeration plants need from their gas detectors: alarm setpoints from IIAR 2 and EN 378, sensor choice, mounting height, cold room duty and test intervals.",
    "card_title": "Ammonia Gas Detection in Refrigeration",
    "author": "SWME Technical Staff",
    "published": "2026-12-03",
    "status": "published",
    "sort_order": 12,
    "thumbnail": "thumbnail.webp",
    "infographic": {
        "layout": "grid",
        "title": "IIAR 2 Machinery Room Alarm Levels",
        "alt": "Infographic grid with four cards: 25 ppm alarm, 150 ppm emergency ventilation, 40,000 ppm equipment shutdown, and alarms that latch until reset",
        "steps": [
            ["25 ppm: alarm", "Audible and visual alarms, plus a signal to a monitored location."],
            ["150 ppm: ventilation", "Emergency ventilation starts."],
            ["40,000 ppm: shutdown", "Compressors, pumps and normally closed valves are de energised."],
            ["Latch until reset", "Alarms at 150 ppm and above latch until reset inside the machinery room."],
        ],
    },
}

_C = "#2b8a3e"
_T = "#1f6a2f"

import math as _m


def _t(x, y, s, size=13, w="700", fill=_T, anchor="middle"):
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{size}" font-weight="{w}" fill="{fill}">{s}</text>'


def _x(ppm):
    return 80 + _m.log10(ppm) * 110


_AX = 190


def _up(ppm, top, l1, l2, col):
    x = round(_x(ppm))
    return (f'<line x1="{x}" y1="{_AX}" x2="{x}" y2="{top}" stroke="{col}" stroke-width="1.5"/>'
            + f'<circle cx="{x}" cy="{_AX}" r="5" fill="{col}"/>'
            + _t(x, top - 20, l1, 12, "700", col) + _t(x, top - 5, l2, 12, "600", col))


def _down(ppm, bot, l1, l2, col):
    x = round(_x(ppm))
    return (f'<line x1="{x}" y1="{_AX}" x2="{x}" y2="{bot}" stroke="{col}" stroke-width="2" stroke-dasharray="5,3"/>'
            + f'<rect x="{x - 6}" y="{_AX - 6}" width="12" height="12" fill="{col}"/>'
            + _t(x, bot + 16, l1, 12, "700", col) + _t(x, bot + 31, l2, 12, "600", col))


_diag = (
    f'<line x1="80" y1="{_AX}" x2="740" y2="{_AX}" stroke="#495057" stroke-width="2"/>'
    + "".join(f'<line x1="{round(_x(10 ** k))}" y1="{_AX - 5}" x2="{round(_x(10 ** k))}" y2="{_AX + 5}" stroke="#495057" stroke-width="1.5"/>'
              + _t(round(_x(10 ** k)), _AX + 20, f"{10 ** k:,}", 11, "600", "#868e96") for k in range(0, 7))
    + _t(410, 370, "Ammonia concentration, ppm (log scale)", 13, "700", "#495057")
    # exposure and property markers above the axis
    + _up(5, 160, "Odour threshold", "about 5 ppm", "#495057")
    + _up(25, 115, "NIOSH REL", "25 ppm", _T)
    + _up(50, 70, "OSHA PEL", "50 ppm", _T)
    + _up(300, 115, "IDLH", "300 ppm", "#c92a2a")
    + _up(150000, 115, "LEL 15%", "150,000 ppm", "#c92a2a")
    # IIAR 2 actions below
    + _down(25, 235, "Alarm", "25 ppm", "#e67700")
    + _down(150, 290, "Emergency ventilation", "150 ppm", "#e67700")
    + _down(40000, 235, "Shutdown", "40,000 ppm", "#e67700")
    # legend
    + '<circle cx="520" cy="40" r="5" fill="#1f6a2f"/>'
    + _t(532, 44, "Exposure limits and properties", 12, "700", "#343a40", "start")
    + '<rect x="514" y="58" width="12" height="12" fill="#e67700"/>'
    + _t(532, 69, "IIAR 2 machinery room actions", 12, "700", "#343a40", "start")
)

BODY = [
    takeaways([
        "Ammonia is lighter than air, but the cold fog from a liquid release can hug the ground, so detector height depends on where and how the leak happens.",
        "IIAR 2 sets machinery room actions at 25 ppm (alarm), 150 ppm (emergency ventilation) and 40,000 ppm (equipment shutdown).",
        "Electrochemical sensors cover the low ppm alarm range; catalytic bead or other high range sensors cover the shutdown level.",
        "Electrochemical ammonia cells wear out with exposure. Plan on yearly checks at least, and replace cells that have lost sensitivity.",
    ]),
    p("<strong>Ammonia gas detection</strong> in a refrigeration plant has two jobs: warn people long before the gas reaches harmful levels, and act on ventilation and equipment if a large leak develops. The setpoints come from IIAR 2 in the US and from EN 378 and ISO 5149 elsewhere. SWME supplies fixed and portable " + link("/gas-detectors", "gas detectors") + "."),
    toc([("props", "How ammonia behaves in a leak"), ("limits", "Exposure limits"), ("alarms", "Alarm levels in the standards"),
         ("sensors", "Sensor technologies"), ("place", "Where to mount detectors"), ("cold", "Cold rooms"),
         ("test", "Calibration and testing"), ("actions", "What the alarms should do"), ("mistakes", "Common mistakes"), ("faq", "FAQ")]),
    h2("props", "How Ammonia Behaves in a Leak"),
    p("The NIOSH pocket guide gives ammonia a relative gas density of 0.60, so dry ammonia gas rises. The same entry lists an LEL of 15% and a UEL of 28%, and a conversion of 1 ppm = 0.70 mg/m³. The OSHA eTool on " + ext("https://www.osha.gov/etools/ammonia-refrigeration/ammonia", "ammonia refrigeration") + " adds that ammonia reacts with humidity and may stay close to the ground, and that one cubic foot of liquid expands to 850 cubic feet of gas. NIOSH's emergency response card warns that a liquefied release can form a fog that stays low."),
    p("Odour is no substitute for detection. CHEMM puts the odour threshold at 5 ppm, and NIOSH notes that prolonged exposure causes olfactory fatigue, so people stop noticing the smell. Dräger adds that contamination with lubricating oil can lower the lower flammable limit to as little as 8%. Our guide to " + link("/lel-and-uel-explained", "LEL and UEL") + " explains how percent LEL readings work."),
    INFOGRAPHIC,
    h2("limits", "Exposure Limits"),
    table(["Limit", "Value", "Source"], [
        ["OSHA PEL, 8 h TWA", "50 ppm (35 mg/m³)", "NIOSH pocket guide"],
        ["NIOSH REL, TWA", "25 ppm (18 mg/m³)", "NIOSH pocket guide"],
        ["NIOSH REL, STEL", "35 ppm (27 mg/m³)", "NIOSH pocket guide"],
        ["ACGIH TLV", "25 ppm TWA, 35 ppm STEL", "NIOSH emergency response card"],
        ["IDLH", "300 ppm", "NIOSH pocket guide"],
        ["AEGL 3, 60 min", "1,100 ppm", "NIOSH emergency response card"],
    ]),
    p("CHEMM notes that 50 ppm already gives rapid eye, nose and throat irritation. The full entry is in the " + ext("https://www.cdc.gov/niosh/npg/npgd0028.html", "NIOSH pocket guide for ammonia") + "."),
    h2("alarms", "Ammonia Gas Detection Alarm Levels in the Standards"),
    p("IIAR 2 sets the minimum actions for machinery rooms, and ASHRAE 15, the IMC, IFC, UMC and NFPA 1 all refer to it. CTI's summary of " + ext("https://ctigas.com/wp-content/uploads/2026/07/Ammonia-Detection-Standards-and-Design-Specs_rev15.pdf", "ammonia detection standards and design specifications") + " lists them: 25 ppm notifies a monitored location and sets off audible and visual alarms, 150 ppm starts emergency ventilation, and 40,000 ppm de energises compressors, pumps and normally closed valves. Alarms at 150 ppm or above must latch until reset inside the machinery room."),
    svg(_diag, "Ammonia concentrations on a log scale: odour threshold, NIOSH and OSHA limits, IDLH and LEL above the axis, IIAR 2 machinery room actions at 25, 150 and 40,000 ppm below it", 385),
    p("In Europe and the Middle East, EN 378 and ISO 5149 are more common. Danfoss's " + ext("https://assets.danfoss.com/documents/90321/AB272556000550en-000102.pdf", "gas detection guide for refrigeration") + " gives a maximum pre alarm of 500 ppm under EN 378 and 200 ppm under ISO 5149, with a main alarm no higher than 30,000 ppm under both, and recommends 25, 150 and 30,000 ppm. Danfoss flags its own table as hard to read, so check the standard. Large charges, above 3,000 kg under EN 378 or 4,500 kg under ISO 5149, also need a central alarm station and specialist staff on site within 60 minutes."),
    rows([
        ("Refrigerated rooms", "CTI recommends an alarm at 25 ppm and closing liquid and hot gas solenoids at 35 ppm; CTI notes the 35 ppm action is an insurer requirement in some cases, not a standard."),
        ("Vent lines", "CTI alarms at 1% (10,000 ppm)."),
    ], "Extra setpoints some designers add"),
    h2("sensors", "Sensor Technologies for Ammonia"),
    p("No single sensor covers 25 ppm and 40,000 ppm well, so ammonia gas detection is split across two ranges. Danfoss compares the options:"),
    table(["Technology", "Typical use", "Life", "Calibration", "Response t90"], [
        ["Electrochemical", "Selective, ranges up to 0 to 5,000 ppm", "About 2 years, shorter with exposure", "Yearly", "Under 40 s"],
        ["Catalytic (pellistor)", "High ammonia levels near the LEL", "3 to 5 years", "Every 6 months", "Under 20 s"],
        ["Semiconductor", "Not selective; vent line duty", "Over 5 years", "Per maker", "Over 120 s"],
        ["Infrared", "Mainly used for CO₂", "Up to 15 years", "Every 5 years", "Per maker"],
    ]),
    p("CTI pairs electrochemical sensors ranged 0 to 100 or 0 to 250 ppm for the alarms with catalytic bead sensors ranged 0 to 2% for shutdown. Electrochemical cells are consumed by exposure, and Danfoss says to replace the cell when its sensitivity falls below 30%. They also see other gases: an SGX ammonia cell reads 130 ppm when exposed to 25 ppm of H₂S. Catalytic sensors are poisoned by silicones, as our guide to " + link("/catalytic-bead-sensor-poisoning", "catalytic bead sensor poisoning") + " explains. Some suppliers now offer infrared ammonia sensors sold as non depleting, such as a Sensidyne unit rated for a 10 year life. Our " + link("/types-of-gas-sensors", "types of gas sensors guide") + " compares the principles."),
    dyk("A 0 to 250 ppm transmitter puts 150 ppm at 13.6 mA on a 4 to 20 mA loop. The " + ext("https://zentacalculator.com/engineering/4-20ma-scaling/", "4 to 20 mA scaling calculator") + " gives the current for any setpoint, which helps when you set the relay thresholds in the control panel."),
    h2("place", "Where to Mount Detectors"),
    p("Guidance on height for ammonia gas detection differs between sources. CTI places machinery room sensors in the breathing zone at about 5 ft (1.5 m), with at least 2 sensors for rooms up to 4,000 ft² and one more for each additional 2,000 ft², plus a 0 to 2% sensor in the ventilation path downstream of the leak sources. Danfoss mounts sensors high on the wall or ceiling, or near the exhaust, above or on both sides of compressors, and set back from high pressure parts so a jet does not miss them. Danfoss allows one sensor for about 50 m² in an obstructed room and up to about 100 m² in an open one, and says to monitor pits and trenches. Follow the standard your plant is designed to, and our " + link("/gas-detector-placement-guide", "gas detector placement guide") + " covers the general rules."),
    h2("cold", "Ammonia Gas Detection in Cold Rooms"),
    p("In refrigerated areas CTI puts a detector within about 30 ft horizontally of the leak sources. Danfoss places cold store sensors in the return airflow and not directly in front of the coils, away from condensation and from the temperature and humidity swings at the coil. Check the rating of the detector: the Honeywell Manning EC FX NH3 runs down to minus 45 °C at 5 to 100% RH condensing, while a bare SGX electrochemical cell is rated minus 40 to +40 °C, non condensing. Where a detector sits in a classified area, our guide to " + link("/hazardous-area-zones-and-gas-detector-selection", "hazardous area zones") + " explains the selection."),
    h2("test", "Calibration and Testing"),
    p("Danfoss says EN 378 and ISO 5149 require detectors to be checked every year, and that a bump test does not replace calibration. CTI calibrates machinery room sensors every six months, using a calibration mode that locks the relays so the test does not start the ventilation or shut the plant. Our guide to " + link("/bump-test-vs-calibration-gas-detectors", "bump test vs calibration") + " covers the difference. Where IIAR 6 applies, follow whichever of IIAR 6 and the manufacturer is stricter."),
    h2("actions", "What the Alarms Should Do"),
    checklist([
        ("At the first alarm", "Horn and strobe inside the room and outside each entrance, plus a signal to a monitored location."),
        ("At the ventilation level", "Start emergency ventilation; Danfoss also stops normal ventilation that is not designed for R717."),
        ("At the shutdown level", "De energise compressors, pumps and normally closed valves; Danfoss cuts power to equipment that is not Ex approved."),
        ("After a latched alarm", "Reset only from inside the machinery room, once the cause is found."),
    ]),
    p("For more background, browse these " + ext("https://www.instrumentationblog.in/category/process-instrumentation/analytical-measurements/", "analytical measurement articles") + "."),
    h2("mistakes", "Common Mistakes to Avoid"),
    mistakes([
        ("Mounting every sensor at the ceiling because ammonia is light.", "A liquid release can form a cold fog that stays low."),
        ("Using one range for alarm and shutdown.", "A 0 to 250 ppm cell cannot see 40,000 ppm; add a high range sensor."),
        ("Leaving electrochemical cells in service too long.", "Exposure uses them up; check sensitivity and replace below the maker's limit."),
        ("Placing cold room sensors in front of the evaporator.", "Put them in the return airflow, away from condensation."),
    ]),
    h2("faq", "Frequently Asked Questions"),
    faq([
        ("What alarm levels does IIAR 2 require for ammonia gas detection?", "25 ppm for alarm, 150 ppm for emergency ventilation and 40,000 ppm to shut down compressors, pumps and valves."),
        ("Which sensor is best for ammonia?", "Electrochemical for the low ppm alarm range, with a catalytic bead or other high range sensor for the shutdown level."),
        ("How often should ammonia detectors be calibrated?", "At least yearly under EN 378 and ISO 5149, and every six months in CTI's recommendation for machinery rooms."),
    ]),
]
