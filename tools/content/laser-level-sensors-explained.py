import math as _m

META = {
    "category": "level-measurement-guides",
    "title": "Laser Level Sensors Explained",
    "keyword": "laser level sensor",
    "subtitle": "How pulsed time of flight lasers measure level, how small the beam really is at 10, 50 and 150 m, where dust, fog and clear liquids stop them, and how to mount and align one on a silo",
    "meta_title": "Laser Level Sensors Explained",
    "meta_description": "How a laser level sensor works: pulsed time of flight, beam spot size, range against surface colour, dust and fog limits, mounting, purge air and eye safety.",
    "summary": "How pulsed laser level sensors measure distance, what beam divergence means for spot size, which surfaces and atmospheres they cope with, and how to mount, purge and align one.",
    "card_title": "Laser Level Sensors",
    "author": "SWME Technical Staff",
    "published": "2026-12-13",
    "status": "published",
    "sort_order": 19,
    "thumbnail": "thumbnail.webp",
}

_C = "#0c8599"
_T = "#0a5f6d"


def _x(d):
    return 90 + d * 13


def _y(cm):
    return 320 - cm * 2.8


def _chart():
    o = []
    for cm in range(0, 101, 20):
        y = _y(cm)
        o.append(f'<line x1="90" y1="{y:.1f}" x2="740" y2="{y:.1f}" stroke="#e9ecef"/>')
        o.append(f'<text x="82" y="{y + 4:.1f}" text-anchor="end" font-size="12" fill="#495057">{cm}</text>')
    for d in range(0, 51, 10):
        x = _x(d)
        o.append(f'<text x="{x}" y="338" text-anchor="middle" font-size="12" fill="#495057">{d}</text>')
    o.append('<line x1="90" y1="320" x2="740" y2="320" stroke="#495057" stroke-width="2"/>')
    o.append('<line x1="90" y1="40" x2="90" y2="320" stroke="#495057" stroke-width="2"/>')
    o.append('<text x="415" y="358" text-anchor="middle" font-size="12" fill="#343a40">Distance from sensor, m</text>')
    o.append('<text x="24" y="180" text-anchor="middle" font-size="12" fill="#343a40" transform="rotate(-90 24 180)">Spot diameter, cm</text>')
    for deg, col in ((1.0, "#e8590c"), (0.2, _C)):
        k = 2 * _m.tan(_m.radians(deg / 2)) * 100
        o.append(f'<line x1="{_x(0)}" y1="{_y(0)}" x2="{_x(50)}" y2="{_y(50 * k):.1f}" stroke="{col}" stroke-width="3"/>')
    o.append(f'<text x="{_x(36)}" y="{_y(70):.1f}" font-size="12" font-weight="700" fill="#e8590c" text-anchor="end">Beam below 1° (BinMaster LL 100)</text>')
    o.append(f'<text x="{_x(50)}" y="{_y(4):.1f}" font-size="12" font-weight="700" fill="{_C}" text-anchor="end">Beam below 0.2° (ABB LM200)</text>')
    pts = ((1, 0.7), (10, 6.6), (50, 34))
    o.append('<polyline points="' + " ".join(f"{_x(d)},{_y(c):.1f}" for d, c in pts) + '" fill="none" stroke="#5f3dc4" stroke-width="2.5" stroke-dasharray="6 4"/>')
    for d, c in pts:
        o.append(f'<circle cx="{_x(d)}" cy="{_y(c):.1f}" r="5" fill="#fff" stroke="#5f3dc4" stroke-width="2.5"/>')
    o.append(f'<text x="{_x(50) - 8}" y="{_y(34) - 10:.1f}" font-size="12" font-weight="700" fill="#5f3dc4" text-anchor="end">ABB LLT100 published spot sizes</text>')
    return "".join(o)


BODY = [
    takeaways([
        "A laser level sensor times a light pulse to the surface and back, then subtracts that distance from the mounting height to give level.",
        "The beam is narrow: under 0.2° on the ABB LM200, so the spot is about 14 cm wide at 40 m and can be aimed past ladders, beams and the fill stream.",
        "Surface colour sets the range. The LM200 reaches 40 m on dark surfaces and 190 m on light ones; fully clear liquids are not measurable.",
        "Some models handle light to moderate dust with dust tubes and purge air. For heavy dust, steam, condensation or foam, BinMaster points users to 80 GHz radar.",
    ]),
    p("A <strong>laser level sensor</strong> measures the distance to a solid or liquid surface with a pulsed infrared beam. The narrow beam finds the surface in tall, narrow silos and in vessels full of internal structure."),
    p("It sits in our " + link("/level-transmitters", "level transmitter range") + " alongside radar and ultrasonic units, and dust, vapour and vessel shape usually decide between them."),
    h2("timing", "Pulse Timing"),
    p("ABB's " + ext("https://library.e.abb.com/public/24e3e462cf024b33bb694491cbd2bcb4/DS_LM200-EN%20Rev%20E.pdf", "LM200 laser level transmitter datasheet") + " gives the whole principle in one line: distance equals the speed of light times the time of flight, divided by two. Level is then the reference height minus that distance."),
    h3("What the electronics have to resolve"),
    p("Light covers about 300,000 km per second. A surface 20 m away returns the pulse after roughly 133 nanoseconds, and a 10 mm change in distance shifts the round trip by only about 67 picoseconds. "
      ""),
    p("The LM200 updates up to 3 times a second, and its menu offers a rolling average buffer of 1 to 25 readings."),
    h3("A level example"),
    p("Take a silo with the sensor flange 30 m above the cone outlet, set as the reference height. A measured distance of 12.4 m gives a level of 30 minus 12.4, or 17.6 m."),
    p("The " + ext("https://zentacalculator.com/engineering/vertical-tank-volume/", "vertical tank volume calculator") + " turns that level into a stored volume, and the "
      + ext("https://zentacalculator.com/engineering/4-20ma-scaling/", "4 to 20 mA scaling calculator") + " gives the loop current your control system should see at that level."),
    h2("beam", "Beam Size and Spot"),
    p("Divergence is the angle the beam spreads by. ABB gives the spot diameter as 2R × tan(Δ/2), where R is range and Δ the divergence. With the LM200's figure of under 0.2°, the spot is about 3.5 cm at 10 m and 14 cm at 40 m."),
    p("ABB's " + ext("https://www.abb.com/global/en/areas/automation/measurement-analytics/instrumentation/level/laser-level-transmitters/llt100", "LLT100 laser transmitter page") + " publishes measured spot sizes instead: 0.7 cm at 1 m, 6.6 cm at 10 m, 34 cm at 50 m and 108 cm at 150 m. "
      "BinMaster quotes under 1° for its LL 100, which works out at about 87 cm at 50 m."),
    svg(_chart(), "Spot diameter against distance. The two solid lines use ABB's formula 2R × tan(Δ/2) at the quoted divergence limits; the dashed line joins the spot sizes ABB publishes for the LLT100.", 370,
        "Line chart of laser spot diameter in centimetres against distance up to 50 metres for a 0.2 degree beam, a 1 degree beam and the published LLT100 spot sizes"),
    p("Compare that with a radar or ultrasonic cone, covered in our " + link("/radar-vs-ultrasonic-level-measurement", "radar vs ultrasonic level guide") + ". A small spot lets you aim between internal braces or down a narrow silo, but it also means the reading is one point on a solids pile, not an average of the surface."),
    h2("compare", "Laser Level Sensor Models Compared"),
    p("The figures below come from ABB's datasheets and product pages and from BinMaster's " + ext("https://www.binmaster.com/laser-details", "LL 100 laser sensor page") + ". They show how far the specifications spread between models."),
    table(["", "ABB LM200", "ABB LLT100", "BinMaster LL 100"],
          [["Range, dark or liquid surface", "0.5 to 40 m (dark)", "0.5 to 30 m (liquids)", "0.3 to 50 m"],
           ["Range, light solids", "0.5 to 190 m", "0.5 to 100 m", "0.3 to 50 m"],
           ["Accuracy", "±30 mm", "±11 mm typical", "1 inch (25 mm), one standard deviation"],
           ["Beam divergence", "Under 0.2°", "Under 0.3° to 0.35° (two figures given)", "Under 1°"],
           ["Laser class", "Class 1M measuring beam, 905 nm", "Class 1, 905 nm", "Class 1M"],
           ["Process pressure", "Atmospheric (1 bar)", "Up to 49.6 bar with pressure flange", "Not stated"],
           ["Operating temperature", "−40 to 60 °C", "−40 to 60 °C", "−20 to 50 °C"],
           ["Dust duty", "Light to moderate dust", "Dust and fog penetration", "Low dust only"]]),
    p("ABB notes that reflectivity, not vessel height, sets the maximum range. Its LM200 range chart drops from 130 m on a white target to 40 m on dark ore and rock."),
    h2("limits", "Dust, Fog and Clear Liquids"),
    h3("Dust and fog"),
    p("ABB's " + ext("https://library.e.abb.com/public/6ef04dde74ea45a9b5ecd528a5ce187c/PG_LASER_ULTRASONIC-EN.pdf", "laser and ultrasonic product guide") + " describes the LM80 and LM200 as designed for dusty and foggy environments, and the LM80 uses last pulse detection for light and moderate dust. "
      "BinMaster is blunter about its LL 100: it should not be used in dusty environments."),
    p("For heavy dust BinMaster suggests 80 GHz radar or a 3D acoustic scanner, and it prefers radar where there is steam, condensation or foam. Our " + link("/80-ghz-vs-26-ghz-radar-level-transmitters", "80 GHz vs 26 GHz radar guide") + " covers that alternative."),
    h3("Liquids"),
    p("ABB says its lasers measure liquids except completely clear ones. The LM200 manual adds that on liquids the beam must aim perpendicular to the surface, and the LLT100 page quotes a beam direction of 90° ±5° from the flange for liquid duty."),
    h3("Pressure and temperature"),
    p("The LM80 and LM200 are rated for 1 bar; for pressure vessels ABB mounts them behind a sight glass. The LLT100 offers pressure flanges up to 49.6 bar and a cooling tube that raises the maximum process temperature to 280 °C."),
    h2("mounting", "Mounting and Alignment on a Silo"),
    p("The checks below follow ABB and BinMaster's installation notes; our " + link("/level-measurement-in-silos-and-bulk-solids", "silo and bulk solids level guide") + " covers the wider choice of technology."),
    table(["Check", "What the makers say"],
          [["Beam path", "Mount the unit facing the area to be measured with nothing directly in the beam, and keep it away from the stream of material falling into the silo."],
           ["Aiming", "The LM200 has a red 635 nm Class 3R pointing laser that runs for 2 minutes at power up, so you can check the beam reaches the bottom of the vessel."],
           ["Mount", "ABB's A200 pivot bracket tilts over 180°; BinMaster's adjustable flange allows up to 10° of aiming."],
           ["Dust tube", "ABB's 257 mm stainless dust tube holds a still air space in front of the lens and can be purged."],
           ["Purge air", "For the LM200, ABB specifies oil free dry air at 0.5 to 4 L/min and no more than 5.5 bar."],
           ["Condensation", "Heated optics are optional on the LM80, LM200 and LLT100. On the LM80 the heated lens lowers the upper ambient limit to 45 °C."],
           ["Sun and lens care", "ABB warns not to point the instrument at the sun, and to clean the lens with a damp cloth only."],
           ["Settling", "ABB recommends about 15 minutes of settling after a cold start."]]),
    h2("safety", "Hazardous Areas and Eye Safety"),
    p("The LM200 measuring beam and the LL 100 are Class 1M lasers, and BinMaster warns not to view its beam directly with optical instruments. ABB describes the LLT100 measuring laser as eye safe Class 1."),
    p("For hazardous areas, the LM200 datasheet lists ATEX II 3G gas approvals and an IECEx dust approval, Ex tb IIIC T85°C Db. ABB offers the LLT100 in an explosion proof Class 1 Division 1 (Zone 1) version and an intrinsically safe version. "
      "Check the current certificate for your exact model and zone before ordering."),
    p("For other level technologies and worked formulas, the " + ext("https://www.instrumentationblog.in/category/process-instrumentation/level-measurement/", "level measurement articles") + " are a good reference, and our "
      + link("/level-switches", "level switches") + " give an independent high level trip where the laser is your only continuous measurement."),
    h2("faq", "Frequently Asked Questions"),
    faq([
        ("Can a laser level sensor measure through a sight glass?", "Yes. ABB states the LM80 and LM200 can be mounted directly to a sight glass for pressure vessel applications, since the sensors themselves are rated for 1 bar."),
        ("Does a laser need mapping of internal structures like radar does?", "ABB says no mapping or calibration is required for its lasers, because the narrow beam is aimed past obstructions with the pointer instead."),
        ("Can a laser track a moving stacker or crane?", "Yes. With a reflective target, ABB rates the LM200 for positioning up to 400 m and lists tripper cars, stackers, reclaimers and cranes as applications."),
        ("What output does a laser level sensor give?", "The units in this guide give 4 to 20 mA with NAMUR fail safe levels. The LM200 adds two relays, and the LLT100 adds HART 7."),
    ]),
]
