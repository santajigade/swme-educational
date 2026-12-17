META = {
    "category": "level-measurement-guides",
    "title": "Bypass Chambers for Level Transmitters and Gauges",
    "keyword": "bypass chamber",
    "subtitle": "Why level instruments are mounted in external chambers, how to size the chamber for a guided wave radar probe, vents, drains, ratings and the reasons a chamber can read differently from the vessel",
    "meta_title": "Bypass Chambers for Level Transmitters and Gauges",
    "meta_description": "Bypass chamber design for level instruments: chamber size per radar probe, length limits, blind zones, vents, drains, ratings and chamber vs vessel errors.",
    "summary": "What a bypass chamber does, how to size it for a guided wave radar probe, length limits, vents, drains, ratings, combined float and radar chambers, and why chambers can disagree with the vessel.",
    "card_title": "Bypass Chambers for Level Instruments",
    "author": "SWME Technical Staff",
    "published": "2026-12-17",
    "status": "published",
    "sort_order": 22,
    "thumbnail": "thumbnail.webp",
}

_C = "#0c8599"
_TX = "#0a5f6d"
_LIQ = "#99e9f2"


def _valve(x, y):
    # small bow tie valve symbol on a horizontal line, centred at x, y
    return (f'<path d="M{x - 10},{y - 8} L{x + 10},{y + 8} L{x + 10},{y - 8} L{x - 10},{y + 8} Z" fill="#fff" stroke="#212529" stroke-width="1.5"/>')


def _vvalve(x, y):
    # bow tie valve on a vertical line
    return (f'<path d="M{x - 8},{y - 10} L{x + 8},{y + 10} L{x - 8},{y + 10} L{x + 8},{y - 10} Z" fill="#fff" stroke="#212529" stroke-width="1.5"/>')


_SVG = (
    arrow_defs(_C)
    + f'<text x="400" y="28" text-anchor="middle" font-size="15" font-weight="700" fill="{_TX}">Side to side bypass chamber with guided wave radar</text>'
    # vessel
    + '<rect x="60" y="60" width="220" height="330" rx="30" fill="#f8f9fa" stroke="#495057" stroke-width="2"/>'
    + f'<rect x="62" y="200" width="216" height="188" rx="28" fill="{_LIQ}"/>'
    + '<text x="170" y="300" text-anchor="middle" font-size="14" font-weight="600" fill="#0a5f6d">Vessel</text>'
    # process connections
    + '<rect x="280" y="125" width="170" height="14" fill="#ced4da" stroke="#495057"/>'
    + '<rect x="280" y="335" width="170" height="14" fill="#ced4da" stroke="#495057"/>'
    + f'<rect x="280" y="337" width="170" height="10" fill="{_LIQ}"/>'
    + _valve(360, 132) + _valve(360, 342)
    + '<text x="360" y="112" text-anchor="middle" font-size="12" fill="#212529">Isolation valve</text>'
    + '<text x="360" y="372" text-anchor="middle" font-size="12" fill="#212529">Isolation valve</text>'
    # chamber
    + '<rect x="450" y="85" width="70" height="320" fill="#f8f9fa" stroke="#495057" stroke-width="2"/>'
    + f'<rect x="452" y="200" width="66" height="203" fill="{_LIQ}"/>'
    + '<rect x="440" y="72" width="90" height="13" fill="#868e96"/>'
    + '<rect x="465" y="40" width="40" height="32" rx="6" fill="#dee2e6" stroke="#495057"/>'
    + '<text x="545" y="60" font-size="12" fill="#212529">Radar transmitter on top flange</text>'
    + f'<rect x="483" y="85" width="4" height="303" fill="{_C}"/>'
    + '<text x="535" y="250" font-size="12" fill="#212529">Probe</text>'
    + '<line x1="530" y1="246" x2="490" y2="246" stroke="#495057"/>'
    # level lines
    + '<line x1="62" y1="200" x2="278" y2="200" stroke="#1098ad" stroke-width="2"/>'
    + '<line x1="452" y1="200" x2="518" y2="200" stroke="#1098ad" stroke-width="2"/>'
    + '<text x="535" y="204" font-size="12" fill="#212529">Same level as the vessel</text>'
    # vent and drain
    + '<line x1="520" y1="100" x2="580" y2="100" stroke="#495057" stroke-width="3"/>' + _valve(560, 100)
    + '<text x="590" y="104" font-size="12" fill="#212529">Vent</text>'
    + '<line x1="485" y1="405" x2="485" y2="440" stroke="#495057" stroke-width="3"/>' + _vvalve(485, 425)
    + '<text x="500" y="440" font-size="12" fill="#212529">Drain</text>'
    + '<text x="535" y="395" font-size="12" fill="#212529">Gap of 12 to 25 mm under probe end</text>'
    # measuring range dimension
    + '<line x1="690" y1="132" x2="690" y2="342" stroke="#212529" marker-end="url(#ah)"/>'
    + '<line x1="690" y1="342" x2="690" y2="132" stroke="#212529" marker-end="url(#ah)"/>'
    + '<line x1="600" y1="132" x2="700" y2="132" stroke="#adb5bd" stroke-dasharray="3 3"/>'
    + '<line x1="600" y1="342" x2="700" y2="342" stroke="#adb5bd" stroke-dasharray="3 3"/>'
    + '<text x="700" y="230" font-size="12" fill="#212529">Effective</text>'
    + '<text x="700" y="246" font-size="12" fill="#212529">range:</text>'
    + '<text x="700" y="262" font-size="12" fill="#212529">between the</text>'
    + '<text x="700" y="278" font-size="12" fill="#212529">connections</text>'
)

BODY = [
    takeaways([
        "A bypass chamber holds the level instrument outside the vessel, so it can be isolated and serviced while the process runs.",
        "For guided wave radar, 2 inches is the minimum chamber size, 3 or 4 inches is recommended, and flexible probes need 4 inches or more.",
        "The chamber only measures between its process connections, and its length must allow for the probe's upper and lower blind zones.",
        "Temperature difference, condensation and stratification can make the chamber read differently from the vessel, so insulate it.",
    ]),
    p("A <strong>bypass chamber</strong>, also called a bridle, cage or side pipe, is a vertical pipe connected to the vessel at two or more points. Our " + link("/level-transmitters", "level transmitters") + " and " + link("/level-gauges", "level gauges") + " are often supplied on one, with radar, displacer or magnetic float instruments inside."),
    dyk("An air pocket in a chamber can upset an interface reading on a submerged probe. One radar maker's figures show a 40 cm air pocket giving a 12 cm offset with an oil of dielectric constant 2, which is why the chamber top should be vented."),
    h2("why", "What the Chamber Does"),
    svg(_SVG, "Vessel with a side to side bypass chamber. Isolation valves sit on both process connections, a guided wave radar probe runs down the chamber, a vent is near the top and a drain at the bottom. The effective range lies between the connections.", 455),
    rows([
        ("Isolation", "Valves on the process connections let you isolate the instrument for verification or removal without shutting the vessel down."),
        ("A calmer surface", "Liquid enters through a port, so there is less agitation, turbulence and foam than in the vessel. In a turbulent vessel the chamber acts as a stilling well."),
        ("Room outside the vessel", "Agitators, heat exchangers and internal structures that would block an internal probe are left behind."),
        ("Shielding", "A metal chamber screens the probe from nearby metal objects and from electromagnetic interference."),
    ]),
    p("These points come from a " + ext("https://d1-auth.emerson.com/documents/automation/technical-note-guidelines-for-installing-guided-wave-radar-in-chambers-en-5560824.pdf", "technical note on radar in chambers") + ". It also says chambers suit clean fluids that are not viscous or adhesive and unlikely to leave deposits."),
    h2("sizing", "Sizing a Bypass Chamber for Guided Wave Radar"),
    table(["Probe type", "Minimum chamber", "Recommended chamber", "Maximum chamber length"],
          [["Large coaxial", "2 in (50 mm)", "3 or 4 in (80 or 100 mm)", "6 m (19 ft)"],
           ["Single rigid", "2 in (50 mm)", "3 or 4 in (80 or 100 mm)", "3 m (10 ft)"],
           ["Single flexible", "Consult the maker", "4 in (100 mm) or larger", "10 m (33 ft)"],
           ["Coaxial", "2 in (50 mm)", "3 or 4 in (80 or 100 mm)", "6 m (19 ft)"]]),
    p("The note puts the large coaxial probe first wherever the chamber allows it. A rigid single probe usually needs one centering disc at its end. Flexible probes may need several, up to five per probe, at least 1 m apart."),
    p("A " + ext("https://www.emersonautomationexperts.com/2016/measurement-instrumentation/guided-wave-radar-level-measurement-in-vessel-bypass-chambers/", "post on radar in bypass chambers") + " adds that fluids which outgas may need a larger chamber so the probe does not short to the wall. Our " + link("/guided-wave-radar-level-measurement", "guided wave radar guide") + " explains how the probe reads level."),
    h2("length", "Probe Length, Blind Zones and a Displacer Swap"),
    p("The effective range of a chamber is the span between its process connections. Size the chamber so the radar's upper and lower blind zones fall outside that span.", "For a large coaxial probe in a high dielectric liquid the note gives 0 mm at the top and 5 cm at the bottom; a single probe in a low dielectric liquid has 9 cm at the top and 12 cm at the bottom."),
    h3("Worked example"),
    p("When a torque tube displacer is replaced with radar in the same chamber, the note sets probe length for the major torque tube makers at displacer length plus 229 mm (9 in), so an 813 mm (32 in) displacer calls for a 1,042 mm probe.", "Leave 12 to 25 mm between the probe end and the chamber bottom, and add 25 mm if a flushing ring is fitted."),
    p("The " + link("/displacer-level-transmitter-working-principle", "displacer level transmitter guide") + " shows how the original instrument worked."),
    h2("details", "Vents, Drains, Ratings and Materials"),
    rows([
        ("Vent", "Vent near the top on submerged single probe installations, and wherever you will raise or drain the level to check the transmitter. A flushing ring between the radar flange and the chamber flange is one way to add it."),
        ("Drain and valves", "One chamber " + ext("https://d1-live.emerson.com/documents/automation/product-data-sheet-rosemount-9935-level-bypass-chamber-en-9899366.pdf", "product data sheet") + " offers 1/2, 3/4 and 1 inch vents and drains, and notes valves are common on drains, vents and process connections."),
        ("Ratings", "That design goes to ASME B16.5 Class 2500, with carbon steel from −29 to 427 °C and stainless from −162 to 455 °C. Class 300 carbon steel allows 51.1 bar at room temperature."),
        ("Materials", "Carbon steel uses A106 Grade B pipe with A105 flanges. Stainless uses A312 TP316/316L pipe with A182 F316/F316L flanges."),
        ("Radar seal", "A standard radar process seal is good to 150 °C and 40 bar. Hotter, colder or higher pressure duty needs a special seal."),
    ]),
    h2("errors", "When the Chamber Disagrees With the Vessel"),
    p("Temperature difference, condensing vapour and stratified liquid can leave the chamber level different from the vessel level. Insulation and lagging help, and heat tracing is used for viscous or clogging fluids."),
    h3("Interface"),
    p("The note advises against measuring level and interface in a chamber, because liquid barely moves through it. If you must, add connections to encourage flow, keep the lower dielectric liquid on top, and make sure the two dielectric constants differ by at least 6. Our " + link("/interface-level-measurement-basics", "interface level guide") + " covers other methods."),
    h3("Combined float and radar"),
    p("A dual chamber design such as the " + ext("https://new.abb.com/products/measurement-products/level/magnetic-level-gauges/mw05", "MagWave dual chamber system") + " puts the float of a " + link("/how-a-magnetic-level-gauge-works", "magnetic level gauge") + " and the radar probe in separate close coupled chambers. It is rated from −51 to 427 °C and up to 207 bar. For calibration slips that show up after commissioning, see " + link("/blog/level-transmitter-calibration-mistakes", "level transmitter calibration mistakes") + "."),
    h2("faq", "Frequently Asked Questions"),
    faq([
        ("Can a non metallic chamber be used?", "Yes. Radar works in metal, plastic and other non metallic chambers. Where there is electromagnetic interference near a non metallic chamber, the note recommends a large coaxial probe."),
        ("How long can a bypass chamber be?", "It depends on the probe: about 3 m for a single rigid probe and 10 m for a single flexible probe, per the table above. One maker's standard chamber range reaches 5.5 m."),
        ("Do steam drums need special probes?", "Yes. The radar post notes special probes are required for steam above 27.6 bar."),
        ("Why does the chamber lag the vessel after start up?", "Until natural circulation is established through the connections, the fluid in the chamber does not match the vessel. Once flow is established, the heights in the chamber match the fluids in the tank. These " + ext("https://www.instrumentationblog.in/category/process-instrumentation/level-measurement/", "level measurement tutorials") + " cover other level methods."),
    ]),
]
