META = {
    "category": "temperature-measurement-guides",
    "title": "Multipoint Thermocouples for Reactor Temperature Profiling",
    "keyword": "multipoint thermocouple",
    "subtitle": "Why hydroprocessing reactors are profiled, the main types of multipoint assembly, how many points a catalyst bed needs, what radial spread is acceptable and why sensors drift",
    "meta_title": "Multipoint Thermocouples for Reactor Profiling",
    "meta_description": "Multipoint thermocouple assemblies for reactor temperature profiling: types, points per catalyst bed, radial spread limits, H2S drift and specification tips.",
    "summary": "How multipoint thermocouple assemblies profile catalyst beds in hydrotreaters and hydrocrackers: assembly types, point density, radial spread limits and drift.",
    "card_title": "Multipoint Thermocouples for Reactors",
    "author": "SWME Technical Staff",
    "published": "2026-12-19",
    "status": "published",
    "sort_order": 23,
    "thumbnail": "thumbnail.webp",
}

_C = "#d9480f"
_TX = "#a33608"


def _pt(x, y):
    return f'<circle cx="{x}" cy="{y}" r="6" fill="{_C}" stroke="#fff" stroke-width="1.5"/>'


_SVG = (
    # reactor shell
    '<path d="M110,70 Q110,30 200,30 Q290,30 290,70 L290,370 Q290,400 200,400 Q110,400 110,370 Z" fill="#f8f9fa" stroke="#495057" stroke-width="3"/>'
    # top nozzle
    + '<rect x="186" y="6" width="28" height="26" fill="#dee2e6" stroke="#495057" stroke-width="2"/>'
    # beds
    + '<rect x="113" y="90" width="174" height="110" fill="#ffe3d5"/>'
    + '<rect x="113" y="250" width="174" height="110" fill="#ffe3d5"/>'
    + '<text x="200" y="150" text-anchor="middle" font-size="12" fill="#a33608">Catalyst bed 1</text>'
    + '<text x="200" y="310" text-anchor="middle" font-size="12" fill="#a33608">Catalyst bed 2</text>'
    + '<text x="200" y="230" text-anchor="middle" font-size="12" fill="#495057">Quench zone</text>'
    # flexible cables from nozzle
    + '<path d="M196,32 Q150,60 140,100" fill="none" stroke="#495057" stroke-width="1.5"/>'
    + '<path d="M200,32 L200,100" fill="none" stroke="#495057" stroke-width="1.5"/>'
    + '<path d="M204,32 Q250,60 260,100" fill="none" stroke="#495057" stroke-width="1.5"/>'
    + '<path d="M198,32 Q130,120 140,190" fill="none" stroke="#495057" stroke-width="1.5"/>'
    + '<path d="M202,32 Q270,120 260,190" fill="none" stroke="#495057" stroke-width="1.5"/>'
    + '<path d="M199,32 Q118,220 140,350" fill="none" stroke="#495057" stroke-width="1.5"/>'
    + '<path d="M201,32 Q282,220 260,350" fill="none" stroke="#495057" stroke-width="1.5"/>'
    + '<path d="M200,32 L200,350" fill="none" stroke="#495057" stroke-width="1.5" stroke-dasharray="3 3"/>'
    + _pt(140, 100) + _pt(200, 100) + _pt(260, 100)
    + _pt(140, 190) + _pt(260, 190)
    + _pt(140, 350) + _pt(200, 350) + _pt(260, 350)
    + '<text x="306" y="104" font-size="12" fill="#212529">Top of bed points</text>'
    + '<text x="306" y="194" font-size="12" fill="#212529">Bed outlet ring</text>'
    + '<text x="306" y="354" font-size="12" fill="#212529">Bed outlet ring</text>'
    + '<text x="230" y="20" font-size="12" fill="#212529">One nozzle, many sensors</text>'
    # cross section on right
    + '<text x="610" y="40" text-anchor="middle" font-size="14" font-weight="700" fill="#a33608">Bottom ring, 1.8 to 3.0 m reactor</text>'
    + '<circle cx="610" cy="210" r="140" fill="#ffe3d5" stroke="#495057" stroke-width="3"/>'
    + '<circle cx="610" cy="210" r="98" fill="none" stroke="#adb5bd" stroke-dasharray="5 4"/>'
    + '<circle cx="610" cy="210" r="45" fill="none" stroke="#adb5bd" stroke-dasharray="5 4"/>'
    + _pt(610, 112) + _pt(708, 210) + _pt(610, 308) + _pt(512, 210)
    + _pt(642, 178) + _pt(642, 242) + _pt(578, 242) + _pt(578, 178)
    + '<text x="610" y="378" text-anchor="middle" font-size="12" fill="#212529">Four outer and four inner points</text>'
)

BODY = [
    takeaways([
        "Hydroprocessing reactors are profiled to spot hot spots, poor flow distribution and early catalyst deactivation.",
        "A single nozzle can carry a flexible multipoint thermocouple assembly with sensors spread across a bed, replacing many separate thermowells.",
        "One published guideline asks for one thermocouple per 10 to 25 ft² of cross section in hydrotreaters and per 2.5 to 15 ft² in hydrocrackers.",
        "A radial spread above 20 °F (11 °C) at a bed outlet is a concern in one licensor's view; above 30 °F (17 °C) it calls it unacceptable.",
        "H2S getting into the MgO insulation is a known cause of negative drift, so the reactor can run hotter than displayed.",
    ]),
    p("A hydrotreater or hydrocracker bed can be several metres across, and the exotherm does not spread evenly. A <strong>multipoint thermocouple</strong> assembly from our " + link("/rtd-thermocouples", "RTD and thermocouple") + " range puts many measuring points into the bed through a few nozzles."),
    h2("why", "Why Do Reactors Need Temperature Profiling?"),
    p("Multipoint instruments watch heat distribution and help prevent hot spots and premature catalyst deactivation, according to a " + ext("https://www.us.endress.com/_storage/asset/9493893/storage/master/file/41613829/download/EH-O&GEngineeringWP21.pdf", "white paper on hydroprocessing profiling") + ". That applies to hydrotreating, hydrodesulfurization and hydrocracking."),
    p("A 2013 refiners' " + ext("https://afpm.org/print/pdf/node/43613", "Q&amp;A on radial temperature spread") + " adds that radial spread is the main indicator of flow distribution. Losing catalyst containment usually shows up as hot spots, temperature excursions and rising pressure drop."),
    p("One hydrofiner example runs at 300 to 400 °C and 2.5 to 6 MPa with hydrogen over the catalyst, and there are few access points into the vessel."),
    h2("types", "What Types of Multipoint Thermocouple Are There?"),
    rows([
        ("Linear thermowell", "Several thermocouples along one rigid well that bolts to the vessel through a flange. Most are 4 to 6 feet long; specialised ones exceed 100 feet with up to 40 sensors."),
        ("Flexible array", "Each sensor sits at the end of its own flexible cable. All of them enter through one nozzle and spread across a layer of the bed."),
        ("Cable probe", "Two or more independent sensors inside one metal sheath, which acts as its own thermowell. One design puts four sensors in each 9.5 mm probe."),
        ("Stab in", "A short assembly with three thermocouples at the top of a bed, often paired with a flexible multipoint at the bottom."),
    ]),
    p("The white paper compares a legacy bed layout of twelve 8 mm thermocouples, one sensor per cable and about 8 m long on average, with three 9.5 mm probes carrying four sensors each and up to 13 m long."),
    p("Pipewells are still found, but one supplier in the Q&amp;A says their use in hydroprocessing has fallen because flexible designs give quicker response and more points. Our guide to " + link("/mineral-insulated-thermocouple-cable-explained", "mineral insulated thermocouple cable") + " covers the cable these assemblies are built from."),
    h2("points", "How Many Points Does a Bed Need?"),
    svg(_SVG, "Left: a two bed reactor with a flexible multipoint thermocouple entering through one top nozzle, with points at the top of bed 1 and at the outlet rings of both beds. Right: a bottom ring layout with four outer and four inner points.", 410),
    p("Licensors differ. One adds mid bed points for the first hydrotreating bed and for cracking beds longer than 11 feet. A refiner sets points 6 inches below the top and above the bottom of each bed and at one and two thirds of its depth, with at least four readings per level."),
    p("Another licensor asks for 2 to 4 top points at 70% of the diameter, 50 mm below the inert layer, and four middle points only for beds over 5 m deep."),
    p("For the bottom ring the same licensor asks for four outer points below 1.8 m diameter, four inner and four outer from 1.8 to 3.0 m, and up to four inner and eight outer above 3 m. Another guideline keeps a clear centre of about 36 inches for access and catalyst loading."),
    h3("Worked example"),
    p("Our own arithmetic for a 3.5 m reactor: the cross section is 9.62 m², or about 103.6 ft². At one point per 10 to 25 ft² a hydrotreater needs 5 to 11 thermocouples per level; at 2.5 to 15 ft² a hydrocracker needs 7 to 42."),
    p("The licensor's bottom ring for that size gives up to 12 points, inside the hydrotreating range. Use the licensor's own figures for the final layout."),
    h2("spread", "How Much Radial Spread Is Too Much?"),
    p("Radial spread is the difference between the hottest and coldest reading at one level. The guidance below is from the Q&amp;A answers, each from a different company."),
    table(["Source in the Q&amp;A", "Guidance on radial spread"], [
        ["Licensor A", "Above 20 °F (11 °C) is high and a concern; above 30 °F (17 °C) is unacceptable"],
        ["Refiner", "Prefer below 10 °F, or at most 20% of axial rise; 30 °F is the normal maximum with quench; 50 °F or more means shutdown"],
        ["Licensor B", "At the bottom level, below 20% of axial rise is good"],
        ["Liquid phase process", "5 °F maximum, with 2 to 3 °F typical"],
    ]),
    p("To see what a few degrees means at the sensor, the " + ext("https://zentacalculator.com/engineering/4-20ma-scaling/", "4 to 20 mA scaling calculator") + " converts a temperature change into loop current for your transmitter range."),
    h2("drift", "Why Do Sensors Drift in Hydroprocessing Service?"),
    p("The white paper explains that H2S can permeate the MgO powder, often through cracks at sharp bends, forming conductive Ni3S2. The result is drift or a hot junction that moves to the wrong place."),
    p("Negative drift is the dangerous direction: the display reads lower than the bed, so the process may run hotter than intended. Expected life of wetted parts is one or two run cycles, or 36 to 48 months, against a desired five to seven years."),
    checklist([
        ("Containment", "Ask for a safety chamber behind the flange, with a pressure vent that a transmitter can watch for leaks, as a " + ext("https://www.us.endress.com/_storage/asset/7161288/storage/master/file/47932469/download/WP01101T24EN0119-Making%20Multiple%20Temperature%20Measurements.pdf", "paper on multiple temperature measurements") + " describes."),
        ("Replaceability", "Check that sensors can be swapped at the flange while the guide tube stays in the reactor."),
        ("Routing", "Avoid sharp bends, where stress creates the weak spots that let H2S in."),
        ("Transmitters", "Plan where the signals go; up to two RTDs or thermocouples can be wired to one transmitter. See " + link("/temperature-transmitter-basics", "temperature transmitter basics") + "."),
    ]),
    h2("faq", "Frequently Asked Questions"),
    faq([
        ("Which thermocouple type is used in reactor multipoints?", "The sources we used do not fix one. Our " + link("/thermocouple-types-explained", "thermocouple types guide") + " compares the ranges of each type."),
        ("Can a failed point be replaced during operation?", "Some designs let you exchange a single sensor at the flange while the guide tube stays in place. Otherwise the fix waits for a turnaround, or an unplanned shutdown in severe cases."),
        ("Do multipoints replace skin thermocouples?", "No. One refiner adds four skin thermocouples near the bed outlet on very high severity units as well as the internal points."),
        ("Where can I learn more about the sensors themselves?", "These " + ext("https://www.instrumentationblog.in/category/process-instrumentation/temperature-measurements/", "temperature measurement tutorials") + " cover thermocouple basics, and our " + link("/thermowells", "thermowell range") + " covers protection for single points."),
    ]),
]
