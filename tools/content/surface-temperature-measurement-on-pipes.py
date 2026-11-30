META = {
    "category": "temperature-measurement-guides",
    "title": "Surface Temperature Measurement on Pipes and Vessels",
    "keyword": "surface temperature measurement",
    "subtitle": "When a clamp on sensor can replace a thermowell, the sensor types, what causes the errors, how to install and insulate it, and why infrared struggles on bare metal",
    "meta_title": "Surface Temperature Measurement on Pipes and Vessels",
    "meta_description": "Surface temperature measurement on pipes: clamp on vs thermowell, sensor types, error sources, insulation and mounting rules, and infrared on bare metal.",
    "summary": "How to measure pipe and vessel temperature from the outside with clamp on, weld pad and magnetic sensors, and how to keep the error small.",
    "card_title": "Surface Temperature Measurement on Pipes",
    "author": "SWME Technical Staff",
    "published": "2026-11-30",
    "status": "published",
    "sort_order": 10,
    "thumbnail": "thumbnail.webp",
    "infographic": {
        "layout": "steps",
        "title": "Installing a Pipe Clamp Temperature Sensor",
        "alt": "Infographic of the steps to install a pipe clamp temperature sensor: clean the pipe, mount on the upper half, ensure direct contact, insulate around the sensor",
        "steps": [
            ["Clean the pipe", "Remove debris, grease and moisture from a contact area a little larger than the sensor."],
            ["Upper half", "Mount on the upper half of the pipe; use the bottom only if the pipe runs partly full."],
            ["Direct contact", "Tip touching the metal, no air gap. Thermal compound helps where the sensor needs it."],
            ["Insulate", "For Rosemount Xwell: at least 1/2 in thick and 6 in each side of the clamp."],
        ],
    },
}

_C = "#d9480f"
_T = "#a33608"


def _t(x, y, s, size=13, w="700", fill=_T, anchor="middle"):
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{size}" font-weight="{w}" fill="{fill}">{s}</text>'


_diag = (
    # insulation ring
    '<circle cx="230" cy="200" r="150" fill="#fff4e6" stroke="#e8590c" stroke-width="2" stroke-dasharray="7,5"/>'
    # pipe wall
    + '<circle cx="230" cy="200" r="100" fill="#adb5bd" stroke="#495057" stroke-width="2"/>'
    # fluid
    + '<circle cx="230" cy="200" r="84" fill="#ffe3d5" stroke="#495057" stroke-width="1.5"/>'
    + _t(230, 196, "Process", 15, "700", _T) + _t(230, 216, "fluid", 15, "700", _T)
    # clamp band
    + '<circle cx="230" cy="200" r="104" fill="none" stroke="#343a40" stroke-width="3"/>'
    # sensor at 12 o'clock region (upper half), about 45 degrees
    + '<rect x="288" y="98" width="30" height="20" rx="4" transform="rotate(35 303 108)" fill="#d9480f" stroke="#a33608" stroke-width="2"/>'
    + '<line x1="312" y1="94" x2="352" y2="40" stroke="#343a40" stroke-width="3"/>'
    + _t(160, 72, "Insulation", 13, "700", "#e8590c")
    + _t(142, 362, "Pipe wall", 13, "700", "#495057")
    + '<line x1="160" y1="350" x2="190" y2="292" stroke="#495057" stroke-width="1.5"/>'
    # labels to right
    + _t(372, 34, "Sensor tip on the upper half,", 13, "700", _T, "start")
    + _t(372, 52, "in direct contact with the metal", 13, "400", "#333", "start")
    # heat path schematic on right
    + '<rect x="470" y="110" width="300" height="190" rx="10" fill="#f8f9fa" stroke="#ced4da"/>'
    + _t(620, 136, "Heat path to the sensor", 14, "700", _T)
    + _t(490, 166, "Fluid", 13, "700", _T, "start") + _t(760, 166, "hottest", 12, "400", "#555", "end")
    + _t(490, 194, "Pipe wall", 13, "700", "#495057", "start") + _t(760, 194, "conducts heat", 12, "400", "#555", "end")
    + _t(490, 222, "Contact surface", 13, "700", "#d9480f", "start") + _t(760, 222, "air gaps add error", 12, "400", "#555", "end")
    + _t(490, 250, "Sensor", 13, "700", "#d9480f", "start") + _t(760, 250, "reads the surface", 12, "400", "#555", "end")
    + _t(490, 278, "Ambient air", 13, "700", "#1864ab", "start") + _t(760, 278, "pulls heat away", 12, "400", "#555", "end")
    + _t(620, 335, "The larger the gap between process", 12, "400", "#555")
    + _t(620, 352, "and ambient temperature, the larger", 12, "400", "#555")
    + _t(620, 369, "the uncertainty (Emerson)", 12, "400", "#555")
)

BODY = [
    takeaways([
        "Surface temperature measurement reads the pipe from the outside, so there is no process opening, no leak path and no thermowell to design or remove for pigging.",
        "A properly installed thermowell still gives the best accuracy and usually a faster response. Surface sensors suit monitoring, retrofits and difficult media.",
        "Most of the error comes from heat lost to the surroundings and from poor contact. Clean the pipe, avoid air gaps and insulate around the sensor.",
        "Bare metal has an emissivity below 0.6, so an infrared gun reads it badly. Put tape or paint on the spot first.",
    ]),
    p("<strong>Surface temperature measurement</strong> on a pipe or vessel uses a sensor strapped, clamped, welded or held by a magnet on the outside wall, instead of a probe in a thermowell. SWME supplies " + link("/rtd-thermocouples", "RTDs and thermocouples") + " in surface and insertion styles, and the " + link("/temperature-transmitters", "temperature transmitters") + " that convert their signal."),
    toc([("when", "When to measure the surface"), ("types", "Sensor types"), ("errors", "Where the error comes from"),
         ("install", "Installing for surface temperature measurement"), ("example", "How small the error can be"),
         ("ir", "Infrared on bare metal"), ("mistakes", "Common mistakes"), ("faq", "FAQ")]),
    h2("when", "When to Measure the Surface"),
    p("Endress+Hauser lists the cases for its " + ext("https://www.endress.com/tm611", "iTHERM SurfaceLine TM611") + ": high velocities and pressures, viscous, corrosive or abrasive media, pigging, retrofits and small pipes. With no process opening there is no leak risk, and the cost of thermowells, nozzles, flanges, weld inspection and pipe extensions goes away. Emerson adds slurries and frequently cleaned lines, and notes that a thermowell must come out before pigging while a clamp on sensor can stay."),
    p("The trade is accuracy and speed. WIKA's comparison of " + ext("https://blog.wika.com/knowhow/strap-on-thermometer-or-screw-in-thermometer-temperature-measurement-of-pipelines/", "strap on and screw in thermometers for pipelines") + " still recommends screw in sensors for the process industry where accuracy and short response matter, and strap on sensors for monitoring with lower accuracy needs. Emerson does not recommend its Xwell design for fast control loops, safety loops or custody transfer."),
    table(["", "Strap on (surface)", "Screw in (thermowell)"], [
        ["Maximum temperature (WIKA)", "About 200 °C, as lead insulation melts above that", "About 400 °C"],
        ["Accuracy", "Lower", "Higher"],
        ["Pipe opened", "No", "Yes"],
        ["Effect on the medium", "None", "A stem can obstruct flow in small bores"],
    ]),
    p("Our guide on " + link("/what-is-a-thermowell", "what a thermowell is") + " covers the invasive option, and SWME also supplies " + link("/thermowells", "thermowells") + "."),
    h2("types", "Sensor Types"),
    rows([
        ("Pipe clamp or strap on", "Held by a band around the pipe. The WIKA TF44 has an aluminium sleeve and works from minus 50 to +200 °C. The Endress+Hauser TM611 covers minus 196 to 400 °C with RTD or thermocouple options."),
        ("Weld pad", "Welded to the pipe for permanent use. Tempsens skin thermocouples use mineral insulated cable with a pad welded on three sides, a heat shield and expansion loops, for 0 to 1,250 °C."),
        ("Ring or lug", "Bolted or clamped where welding is not allowed."),
        ("Magnetic", "A spring loaded tip held by a magnet, for temporary checks on steel, rated 200 °C continuous by Thermometrics."),
        ("Adhesive or tape", "Kapton or fibreglass tape holding a fine thermocouple."),
    ], "Common surface sensor styles"),
    p("Tempsens says grounded junctions respond faster than ungrounded ones, knife edge pads in about 5 to 6 s and other designs in about 10 s. For a clamp on RTD, ifm quotes ±0.25 °C over minus 25 to 160 °C, with T05 of 7.5 s and T09 of 25 s. The " + ext("https://zentacalculator.com/engineering/sensor-response-time/", "sensor response time calculator") + " converts a time constant into T63 and T90 so you can compare figures like these, and our guide to " + link("/temperature-sensor-response-time", "temperature sensor response time") + " explains what the numbers mean. Omega recommends 3 or 4 wire RTDs to avoid lead resistance error; the " + ext("https://zentacalculator.com/engineering/pt100-resistance/", "Pt100 resistance calculator") + " gives the resistance at your temperature for a quick check with a multimeter."),
    h2("errors", "Where the Error Comes From"),
    svg(_diag, "A pipe clamp sensor on the upper half of the pipe under insulation. Heat flows from the fluid through the wall and contact surface to the sensor, while the ambient air pulls heat away", 400),
    p("A surface sensor reads the wall, not the fluid. Heat flows from the fluid through the wall to the sensor and on to the air, so the reading sits between the two. WIKA says ambient temperature affects strap on sensors more than screw in sensors, that air gaps reduce heat transfer, and that thermal compound partly makes up for them."),
    p("Emerson's " + ext("https://www.Emerson.com/Rosemount-Xwell", "Rosemount Xwell technology") + " handles this by measuring the pipe surface with a clamp sensor and the ambient temperature inside the transmitter. With the pipe diameter, schedule and material, a thermal conductivity algorithm then estimates the process temperature. Emerson says the main error source is the difference between process and ambient: the larger it is, the larger the uncertainty. ABB takes a similar route with a second, ambient sensor that compensates for contact resistance and ambient effects."),
    dyk("ABB says its dual sensor clamp on design was the first non invasive temperature sensor fully assessed to IEC 61508 for SIL 2, and claims installation in typically under an hour."),
    h2("install", "Installing for Surface Temperature Measurement"),
    p("The Rosemount 0085 " + ext("https://www.emerson.com/documents/automation/quick-start-guide-rosemount-0085-pipe-clamp-sensor-assembly-en-89764.pdf", "pipe clamp sensor quick start guide") + " and ifm's installation notes give the steps below."),
    INFOGRAPHIC,
    checklist([
        ("Clean the contact area", "Clean off debris. ifm wants a clean, grease free, smooth area slightly larger than the sensor. Moisture between sensor and pipe causes errors."),
        ("Mount on the upper half", "Emerson says to mount on the upper half of the pipe, and on the bottom only when the pipe runs partially full."),
        ("Make direct contact", "The sensor tip must touch the pipe. An optional inlay helps prevent corrosion between dissimilar metals."),
        ("Insulate", "For Xwell, at least 1/2 in thick (R above 0.42 m²·K/W) and at least 6 in on each side of the clamp, with minimal air gaps. Do not insulate the transmitter head."),
        ("Keep away from heat sources", "Stay clear of dynamic heat sources such as boilers or heat tracing."),
    ]),
    p("For weld pads, Tempsens spaces the cable clamps at 500 mm at most. A practical comparison of " + ext("https://www.instrumentationblog.in/skin-temperature-measurement-thermocouple-pad-surface-sensor/", "thermocouple pads and surface sensors for skin temperature") + " gives typical results: a welded pad with a heat shield within 2 to 5 °C, and a clamp on sensor without paste within 5 to 20 °C. It also suggests allowing at least 5 minutes for a worm gear clamp to reach equilibrium. If you need to size the insulation, the " + ext("https://zentacalculator.com/engineering/pipe-heat-loss/", "pipe heat loss calculator") + " compares the heat lost from bare and insulated pipe."),
    h2("example", "How Small the Error Can Be"),
    p("A 2023 study in the " + ext("https://jsss.copernicus.org/articles/12/197/2023/", "Journal of Sensors and Sensor Systems") + ", written around VDI/VDE 3520, modelled a small stainless steel pipe: 7 mm inside and 10.2 mm outside diameter, conductivity 15 W/m·K, fluid at 50 °C and ambient at 20 °C. With water at 1 m/s and air blowing at 5 m/s, the outer surface sat 0.60 K away from the fluid. With water at 0.1 m/s in still air, the difference was 0.05 K. The study found the deviation grows with wall thickness and with lower pipe conductivity. Metal pipes kept the relative error at about 1 to 2%, plastic pipes did much worse, and thermal paste or foil clearly cut the deviation of pipe clamp probes at about 150 °C."),
    twocol([
        ("Helps the reading", "bi-thermometer-high", ["Thin, conductive metal wall", "Liquid process at high velocity", "Thermal paste or foil at the contact", "Insulation over and around the sensor"]),
        ("Hurts the reading", "bi-wind", ["Plastic or thick walled pipe", "Large gap between process and ambient", "Air gaps or moisture at the tip", "Nearby heat tracing or boilers"]),
    ]),
    p("Emerson lists the same conditions, conductive pipe, thin walls, liquid process and high velocity, as the best case for surface temperature measurement with Xwell."),
    h2("ir", "Infrared on Bare Metal"),
    p("A handheld infrared thermometer is the quickest surface check, but Fluke's note on " + ext("https://fluke.com/en-gb/learn/blog/thermal-imaging/what-you-need-to-know-about-emissivity-and-infrared-energy", "emissivity and infrared energy") + " says unpainted metals have an emissivity below 0.6, while high emissivity surfaces are above 0.9. In its demonstration, the coated side of a pan read about 480 to 500 °F while the shiny underside read about 100 °F at the same temperature. Fluke's fix is tape with the emissivity set to 0.95, which gives about ±2 °C or 2%. Our guide to " + link("/infrared-temperature-measurement-basics", "infrared temperature measurement") + " covers emissivity settings in full."),
    h2("mistakes", "Common Mistakes to Avoid"),
    mistakes([
        ("Leaving the sensor bare.", "Ambient air pulls the reading away from the process; insulate over and around it."),
        ("Mounting on the bottom of a full pipe.", "Use the upper half unless the pipe runs partly full."),
        ("Clamping over dirt or paint flakes.", "Air gaps and moisture reduce heat transfer and cause errors."),
        ("Using a surface sensor for a safety loop.", "Unless the device is assessed for it, as ABB's is, use a thermowell."),
    ]),
    h2("faq", "Frequently Asked Questions"),
    faq([
        ("Is surface temperature measurement as accurate as a thermowell?", "Usually not. Emerson says a properly installed thermowell gives the highest accuracy and usually responds faster, and that Xwell accuracy is similar to a thermowell in the majority of cases."),
        ("Do I need thermal paste?", "WIKA says thermal compound partly makes up for air gaps, although its TF44 sensor usually does not need it. The VDI/VDE study found paste or foil clearly reduced the deviation."),
        ("Where should the sensor go on a horizontal pipe?", "On the upper half, according to Emerson's 0085 guide, unless the pipe runs partly full."),
    ]),
]
