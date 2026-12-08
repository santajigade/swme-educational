META = {
    "category": "flow-measurement-guides",
    "title": "Venturi Tube vs Orifice Plate",
    "keyword": "venturi tube",
    "subtitle": "How the two most common differential pressure primary elements compare on discharge coefficient, permanent pressure loss, accuracy, straight pipe needs, dirty fluids and cost, with a worked pressure loss example",
    "meta_title": "Venturi Tube vs Orifice Plate: Which Flow Element?",
    "meta_description": "Venturi tube vs orifice plate: discharge coefficient, permanent pressure loss, accuracy, straight run, ISO 5167 limits, dirty fluids and cost compared.",
    "summary": "Same equation, very different pressure loss: how a venturi tube and an orifice plate compare on accuracy, installation, dirty fluids and cost.",
    "card_title": "Venturi vs Orifice Plate",
    "author": "SWME Technical Staff",
    "published": "2026-12-08",
    "status": "published",
    "sort_order": 15,
    "thumbnail": "thumbnail.webp",
    "infographic": {
        "layout": "compare",
        "title": "Venturi Tube vs Orifice Plate",
        "alt": "Infographic comparing a venturi tube and an orifice plate on discharge coefficient, permanent pressure loss, upstream straight pipe and relative cost",
        "columns": [
            ["Venturi tube", [
                "Discharge coefficient about 0.975 to 0.995",
                "Permanent loss 5 to 12% of the differential (ABB)",
                "5 to 20 diameters of straight pipe upstream",
                "Medium cost, longer than a plate",
            ]],
            ["Orifice plate", [
                "Discharge coefficient about 0.6",
                "Permanent loss 40 to 95% of the differential (ABB)",
                "10 to 30 diameters of straight pipe upstream",
                "Low cost, easy to change the bore",
            ]],
        ],
    },
}

_C = "#1971c2"
_T = "#14508a"


def _t(x, y, s, size=13, w="600", fill="#343a40", anchor="start"):
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{size}" font-weight="{w}" fill="{fill}">{s}</text>'


def _profiles():
    o = []
    wall = 'fill="none" stroke="#495057" stroke-width="3"'
    # orifice sketch
    o.append(_t(20, 75, "Orifice", 13, "700", "#c92a2a"))
    o.append(_t(20, 91, "plate", 13, "700", "#c92a2a"))
    o.append(f'<line x1="100" y1="45" x2="760" y2="45" stroke="#495057" stroke-width="3"/>')
    o.append(f'<line x1="100" y1="105" x2="760" y2="105" stroke="#495057" stroke-width="3"/>')
    o.append('<rect x="326" y="45" width="6" height="18" fill="#212529"/>')
    o.append('<rect x="326" y="87" width="6" height="18" fill="#212529"/>')
    # venturi sketch
    o.append(_t(20, 175, "Venturi", 13, "700", _C))
    o.append(_t(20, 191, "tube", 13, "700", _C))
    o.append(f'<polyline points="100,145 250,145 320,165 380,165 560,145 760,145" {wall}/>')
    o.append(f'<polyline points="100,205 250,205 320,185 380,185 560,205 760,205" {wall}/>')
    o.append(_t(285, 135, "Convergent", 11, "400", "#555", "middle"))
    o.append(_t(350, 225, "Throat", 11, "400", "#555", "middle"))
    o.append(_t(470, 135, "Divergent, recovers pressure", 11, "400", "#555", "middle"))
    # chart
    o.append('<line x1="100" y1="245" x2="100" y2="400" stroke="#868e96" stroke-width="1.5"/>')
    o.append('<line x1="100" y1="400" x2="760" y2="400" stroke="#868e96" stroke-width="1.5"/>')
    o.append(_t(20, 300, "Pressure", 12, "600", "#555"))
    o.append(_t(430, 418, "Position along the pipe", 12, "600", "#555", "middle"))
    for x in (100, 250, 320, 380, 560):
        o.append(f'<line x1="{x}" y1="250" x2="{x}" y2="400" stroke="#e9ecef" stroke-width="1"/>')
    o.append('<polyline points="100,265 300,265 330,300 360,385 420,372 560,350 760,350" fill="none" stroke="#c92a2a" stroke-width="3"/>')
    o.append('<polyline points="100,265 250,265 320,385 380,385 560,276 760,276" fill="none" stroke="#1971c2" stroke-width="3" stroke-dasharray="9 5"/>')
    o.append(_t(575, 298, "Venturi: 5 to 12% of the", 12, "700", _C))
    o.append(_t(575, 314, "differential is lost", 12, "400", _C))
    o.append(_t(575, 372, "Orifice, area ratio 0.5:", 12, "700", "#c92a2a"))
    o.append(_t(575, 388, "70 to 75% is lost", 12, "400", "#c92a2a"))
    o.append(_t(108, 258, "Inlet pressure", 11, "400", "#555"))
    o.append(_t(395, 395, "Lowest pressure", 11, "400", "#555"))
    return "".join(o)


BODY = [
    takeaways([
        "A venturi tube and an orifice plate use the same flow equation. The difference is how much of the differential pressure each one gives back.",
        "ABB puts the permanent loss of a classical venturi tube at 5 to 12% of the differential, against 40 to 95% for an orifice plate.",
        "An orifice plate is cheap, compact and easy to change. A venturi tube costs more but needs less straight pipe and copes better with some dirty fluids.",
        "Uncalibrated venturi tubes are covered by ISO 5167 Part 4 only in pipes from 50 to 1,200 mm and above a Reynolds number of 2 × 10⁵.",
    ]),
    p("Both devices narrow the flow, raise its velocity and read the pressure drop that results. Where they differ is in what happens after the restriction. A <strong>venturi tube</strong> slows the flow down again through a gentle cone and recovers most of the pressure. A thin orifice plate lets the jet break up in turbulence, so most of the differential is lost for good. SWME supplies " + link("/orifice-plates", "orifice plates") + " and other " + link("/flowmeters", "flow meters") + " for differential pressure metering."),
    toc([("equation", "One equation for both"), ("loss", "Venturi tube vs orifice plate pressure loss"), ("accuracy", "Accuracy and calibration"),
         ("install", "Straight pipe and installation"), ("dirty", "Dirty fluids and wear"), ("compare", "Side by side"),
         ("choose", "How to choose"), ("faq", "FAQ")]),
    h2("equation", "One Equation for Both"),
    p("Engineering ToolBox gives the volume flow through either device as q = cd (π/4) D₂² √(2 (p₁ minus p₂) / ρ (1 minus β⁴)), where D₂ is the bore or throat diameter and β is the ratio of that diameter to the pipe diameter. Only the discharge coefficient cd changes between the two:"),
    rows([
        ("Orifice plate", "Engineering ToolBox takes cd = 0.60 as standard. ABB quotes 0.6 to 0.65 for an orifice plate."),
        ("Venturi tube", "Engineering ToolBox takes cd = 0.975 as standard, varying at low Reynolds numbers. ABB gives 0.995 as an example, and the US Bureau of Reclamation says 0.9 to about unity in turbulent flow."),
        ("Square root law", "Flow varies with the square root of the differential, so a tenfold increase in flow needs a hundredfold increase in differential pressure."),
    ]),
    p("The square root law limits turndown for both devices. Engineering ToolBox gives a rangeability of about 4 to 1 for each, and the Bureau of Reclamation gives about 3 to 1 for a single orifice bore. The " + ext("https://zentacalculator.com/engineering/dp-flow-square-root/", "square root flow calculator") + " shows how quickly the differential falls at low flow, and the " + ext("https://www.instrumentationblog.in/flow-rate-formula/", "flow rate formula") + " page walks through the units."),
    INFOGRAPHIC,
    h2("loss", "Venturi Tube vs Orifice Plate Pressure Loss"),
    svg(_profiles(), "Pressure along the pipe through an orifice plate and a venturi tube producing the same differential: the venturi recovers most of it", 430),
    p("ABB's data sheet for its differential pressure primary elements gives the figures most engineers quote. An orifice plate loses typically 40 to 95% of the differential it generates, depending on the diameter ratio. A classical venturi tube loses 5 to 12% of the differential head, depending on the beta ratio. Engineering ToolBox narrows the orifice case: at an area ratio of 0.5 the head loss is about 70 to 75% of the differential."),
    p("For a line sized for 100 mbar of differential at full flow, the published percentages work out as follows:"),
    table(["Element", "Permanent loss (source)", "Lost at 100 mbar differential"], [
        ["Orifice plate, area ratio 0.5", "70 to 75% (Engineering ToolBox)", "70 to 75 mbar"],
        ["Orifice plate, full range", "40 to 95% (ABB)", "40 to 95 mbar"],
        ["Classical venturi tube", "5 to 12% (ABB)", "5 to 12 mbar"],
    ]),
    p("Every millibar lost has to come from the pump or compressor for as long as the line runs. The Bureau of Reclamation describes the venturi as one of the most accurate meters that can be used in a water supply system, causing very little head loss. ABB makes standard venturi tubes from 25 to 1,200 mm."),
    h2("accuracy", "Accuracy and Calibration"),
    p("Accuracy depends more on installation than on the element type. ABB lists a concentric square edge orifice at a typical ±0.5%, a venturi tube at ±0.5% when calibrated at the design flow and typically ±1.5% uncalibrated. Engineering ToolBox gives rougher field figures: 2 to 4% of full scale for an orifice and 1% of full range for a venturi."),
    p("The " + ext("https://www.usbr.gov/tsc/techreferences/mands/wmm/chap14_03.html", "Bureau of Reclamation chapter on pressure conduit measurement") + " shows how much installation matters. It says orifices can reach accuracy within 1%, but under typical irrigation conditions field accuracy is more like 3 to 5%, and poor installation can cause as much as a 20% error. For the orifice side in more depth, see our " + link("/orifice-plate-flow-measurement-basics", "orifice plate flow measurement basics") + "."),
    p("Venturi tubes are standardised in " + ext("https://www.iso.org/standard/79181.html", "ISO 5167 Part 4") + ", which sets their geometry and installation. It says uncalibrated venturi tubes are not covered in pipes smaller than 50 mm or larger than 1,200 mm, or where the pipe Reynolds number is below 2 × 10⁵. Outside those limits, calibrate. The " + ext("https://zentacalculator.com/engineering/reynolds-number/", "Reynolds number calculator") + " checks where your line sits."),
    h2("install", "Straight Pipe and Installation"),
    p("An orifice plate needs a developed velocity profile. Engineering ToolBox gives 10 to 30 diameters of straight pipe upstream for an orifice and 5 to 20 for a venturi. The Bureau of Reclamation table for orifices shows how fittings change the figure:"),
    table(["Upstream fitting (orifice)", "Straight pipe, beta 0.2 to 0.75"], [
        ["Single 90° bend", "6 to 18 diameters"],
        ["Two 90° bends in one plane", "7 to 21 diameters"],
        ["Two or more bends in different planes", "17 to 35 diameters"],
        ["Gate valve", "6 to 15 diameters"],
        ["Globe valve", "9 to 18 diameters"],
        ["Downstream of the taps", "4 to 8 diameters"],
    ]),
    p("Our guide to " + link("/straight-pipe-run-requirements-for-flow-meters", "straight pipe run requirements") + " covers flow conditioners and other meter types. Engineering ToolBox describes the venturi geometry as a converging cone of 15 to 20° and a diverging cone of 5 to 7°. That shallow outlet cone is what recovers the pressure, and it is also why a venturi is much longer than a plate fitted between two flanges."),
    dyk("A flow nozzle sits between the two. ABB says a nozzle can measure about 55% more flow than an orifice plate with a similar beta ratio and design differential, and it does not rely on a sharp edge that can wear."),
    h2("dirty", "Dirty Fluids and Wear"),
    p("An orifice plate depends on a sharp, clean upstream edge. The Bureau of Reclamation says the edge must be free of visible dents, burrs and rounding, and that the plate should be thinner than 0.05 times the pipe diameter. ABB warns that a concentric plate is unsuitable for dirty liquids and gases, because solids build up in front of it and accuracy falls; eccentric and segmental plates let solids pass. In its " + ext("https://library.e.abb.com/public/e8765ea5080f1862c1257b0900587c7f/SS_DP_2.pdf", "primary element data sheet") + " ABB also lists venturi tubes for clean liquids and gases."),
    p("The Bureau of Reclamation reports venturis used on sewage and flows carrying other material, sometimes with clean water backflushing or a small purge flow to keep the taps clear. Engineering ToolBox lists both elements for some slurry services. For abrasive or very dirty duty, check the specific design with the manufacturer."),
    h2("compare", "Side by Side"),
    table(["Factor", "Venturi tube", "Orifice plate"], [
        ["Discharge coefficient", "About 0.975 to 0.995", "About 0.6"],
        ["Permanent pressure loss", "5 to 12% of differential", "40 to 95% of differential"],
        ["Upstream straight pipe", "5 to 20 diameters", "10 to 30 diameters"],
        ["Relative cost (Engineering ToolBox)", "Medium", "Low"],
        ["Changing the range", "Fixed throat", "Swap the plate for a new bore"],
        ["Standard", "ISO 5167 Part 4", "ISO 5167 Part 2"],
    ]),
    h2("choose", "How to Choose"),
    checklist([
        ("Price the pressure loss", "On large, continuously running lines the energy saved by a venturi tube can outweigh its higher price."),
        ("Check the straight pipe you have", "A venturi tolerates shorter runs. Where space is short for an orifice, consider a flow conditioner."),
        ("Look at the fluid", "Use an eccentric or segmental plate, or a venturi with purge, where solids are present."),
        ("Think about future changes", "An orifice bore can be changed if the flow range moves. A venturi throat cannot."),
        ("Size both options", "The " + ext("https://zentacalculator.com/engineering/venturi-flow/", "venturi flow calculator") + " and the " + ext("https://zentacalculator.com/engineering/orifice-flow/", "orifice flow calculator") + " give the flow for a given differential, so you can compare them for the same line."),
        ("Pick the transmitter", "Either element needs a " + link("/differential-pressure-transmitters", "differential pressure transmitter") + " ranged to the design differential."),
    ]),
    p("For more on differential pressure meters and other principles, browse these " + ext("https://www.instrumentationblog.in/category/process-instrumentation/flow-measurement/", "flow measurement articles") + "."),
    h2("faq", "Frequently Asked Questions"),
    faq([
        ("Which is more accurate, a venturi tube or an orifice plate?", "ABB lists a square edge orifice at a typical ±0.5% and a calibrated venturi at ±0.5%, with an uncalibrated venturi typically ±1.5%. In practice installation and straight pipe matter more than the element."),
        ("Why does a venturi tube lose less pressure?", "Its shallow divergent cone slows the flow gradually and recovers most of the pressure. An orifice plate wastes most of it in turbulence downstream."),
        ("Can I use an orifice plate on dirty fluids?", "ABB says a concentric plate is unsuitable because solids build up in front of it. Eccentric and segmental plates are made to let solids pass."),
    ]),
]
