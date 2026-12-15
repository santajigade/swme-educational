META = {
    "category": "temperature-measurement-guides",
    "title": "Fiber Optic Temperature Sensors Explained",
    "keyword": "fiber optic temperature sensors",
    "subtitle": "How fluorescence, GaAs, fiber Bragg grating and distributed Raman or Brillouin systems read temperature with light, what four commercial probes specify, where they are used and how to install them",
    "meta_title": "Fiber Optic Temperature Sensors: Types and Uses",
    "meta_description": "Fiber optic temperature sensors explained: fluorescence, GaAs, FBG and distributed sensing, datasheet ranges and accuracy, transformer and MRI uses, limits.",
    "summary": "The four main fiber optic temperature sensing principles, their ranges, what real probe datasheets specify, why they are used in transformers, MRI and microwave systems, and their limitations.",
    "card_title": "Fiber Optic Temperature Sensors",
    "author": "SWME Technical Staff",
    "published": "2026-12-15",
    "status": "published",
    "sort_order": 20,
    "thumbnail": "thumbnail.webp",
}

_C = "#d9480f"
_TX = "#a33608"
_BG = "#fff1ea"
_SVG = (
    '<defs><marker id="fa" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto">'
    f'<path d="M0,0 L10,5 L0,10 z" fill="{_C}"/></marker>'
    '<marker id="fb" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto">'
    '<path d="M0,0 L10,5 L0,10 z" fill="#1971c2"/></marker></defs>'
    # ----- row 1: point sensor
    f'<text x="20" y="30" font-size="15" font-weight="700" fill="{_TX}">Point sensor (fluorescence or GaAs)</text>'
    f'<rect x="20" y="50" width="170" height="90" rx="10" fill="{_BG}" stroke="{_C}" stroke-width="2"/>'
    f'<text x="105" y="85" text-anchor="middle" font-size="14" font-weight="600" fill="{_TX}">Signal conditioner</text>'
    '<text x="105" y="105" text-anchor="middle" font-size="12" fill="#495057">Light source and</text>'
    '<text x="105" y="121" text-anchor="middle" font-size="12" fill="#495057">detector</text>'
    '<line x1="190" y1="95" x2="610" y2="95" stroke="#868e96" stroke-width="5"/>'
    f'<line x1="230" y1="80" x2="420" y2="80" stroke="{_C}" stroke-width="2" marker-end="url(#fa)"/>'
    '<text x="325" y="70" text-anchor="middle" font-size="12" fill="#495057">Light pulse or broadband light out</text>'
    '<line x1="420" y1="112" x2="230" y2="112" stroke="#1971c2" stroke-width="2" marker-end="url(#fb)"/>'
    '<text x="325" y="132" text-anchor="middle" font-size="12" fill="#495057">Decay time or spectrum back</text>'
    '<text x="520" y="126" text-anchor="middle" font-size="12" fill="#495057">Glass fiber, no metal</text>'
    f'<rect x="610" y="80" width="34" height="30" rx="4" fill="{_C}"/>'
    '<line x1="644" y1="95" x2="680" y2="95" stroke="#495057" stroke-width="1.2"/>'
    '<text x="686" y="80" font-size="12" fill="#212529">Tip: phosphor</text>'
    '<text x="686" y="96" font-size="12" fill="#212529">or GaAs crystal</text>'
    '<text x="686" y="112" font-size="12" fill="#212529">(one reading)</text>'
    # ----- row 2: distributed
    f'<text x="20" y="200" font-size="15" font-weight="700" fill="{_TX}">Distributed sensing (Raman or Brillouin)</text>'
    f'<rect x="20" y="220" width="170" height="90" rx="10" fill="{_BG}" stroke="{_C}" stroke-width="2"/>'
    f'<text x="105" y="255" text-anchor="middle" font-size="14" font-weight="600" fill="{_TX}">DTS interrogator</text>'
    '<text x="105" y="275" text-anchor="middle" font-size="12" fill="#495057">Laser pulse, timed</text>'
    '<text x="105" y="291" text-anchor="middle" font-size="12" fill="#495057">backscatter</text>'
    '<line x1="190" y1="265" x2="780" y2="265" stroke="#868e96" stroke-width="5"/>'
    + "".join(f'<circle cx="{x}" cy="265" r="5" fill="#1971c2"/>' for x in range(240, 781, 60))
    + '<text x="480" y="245" text-anchor="middle" font-size="12" fill="#495057">The whole fiber is the sensor: a reading at every metre</text>'
    '<text x="480" y="295" text-anchor="middle" font-size="12" fill="#495057">Location from the time the scattered light takes to return</text>'
    '<text x="480" y="335" text-anchor="middle" font-size="12" fill="#495057">Raman: 30 to 50 km.   Brillouin: over 100 km, but also sensitive to strain</text>'
)

BODY = [
    takeaways([
        "Fiber optic temperature sensors carry no electrical signal to the measuring point, so they work inside high voltage windings, MRI scanners and microwave fields.",
        "Point probes use a fluorescent tip or a GaAs crystal. Commercial datasheets give ranges such as minus 80 to 250 °C with ±1 °C system accuracy.",
        "Fiber Bragg gratings shift about 11.2 pm per °C at 1550 nm, and one interrogator can read up to 16 channels of 20 gratings each.",
        "Raman and Brillouin systems turn the whole fiber into a sensor over tens of kilometres, trading spatial resolution for range and speed.",
    ]),
    p("Most plant temperature points use an RTD or thermocouple, and our " + link("/rtd-thermocouples", "RTD and thermocouple range") + " covers those. <strong>Fiber optic temperature sensors</strong> are for the places where a metal sensor and copper wires either fail or disturb the process."),
    h2("principles", "Four Ways Light Measures Temperature"),
    svg(_SVG, "Point probes read one spot at the fiber tip. Distributed systems send a laser pulse down the fiber and work out temperature and position from the light scattered back along its length.", 350),
    h3("Fluorescence decay"),
    p("A short light pulse excites a rare earth phosphor at the tip. Once the pulse stops, the glow fades, and the decay time depends on temperature. Tempsens describes measuring this decay time with microsecond precision and converting it through calibration curves for the material."),
    h3("GaAs band edge"),
    p("A gallium arsenide crystal on the tip is transparent above about 850 nm. Its absorption edge moves about 0.4 nm per kelvin, so a small spectrometer that finds the edge in the returned light can work out the temperature, as the " + ext("https://en.wikipedia.org/wiki/Fiber_optical_thermometer", "fiber optical thermometer article") + " explains."),
    h3("Fiber Bragg grating"),
    p("A grating written into the fiber reflects one wavelength. That wavelength shifts by λB × (α + ξ) × ΔT, with α about 0.55 ppm/°C and ξ about 6.7 ppm/°C for silica."),
    p("At 1550 nm that is about 11.2 pm per °C, so a 50 °C rise moves the reflection by 0.562 nm. Each grating has its own base wavelength, which lets many share one fiber."),
    h3("Raman and Brillouin scattering"),
    p("Raman systems compare the anti Stokes and Stokes backscatter intensities. Brillouin systems read a frequency shift that depends on both temperature and strain, so strain has to be isolated or compensated."),
    h2("ranges", "Fiber Optic Temperature Sensors by Principle"),
    p("The figures below come from the " + ext("https://www.instrumentationblog.in/fiber-optic-temperature-sensors/", "guide to fiber optic temperature sensor types") + ", which also covers the maths in more depth."),
    table(["Principle", "Measures", "Temperature range", "Reach"],
          [["Fluorescence", "One point at the tip", "Minus 40 to 300 °C", "Probe length"],
           ["Fiber Bragg grating", "Many points along one fiber", "Minus 20 to 300 °C standard; 700 °C or even 900 °C with regenerated gratings or metal coated fiber", "1 to 16 channels, up to 20 gratings each"],
           ["Raman DTS", "Continuous profile", "Minus 40 to 300 °C", "Up to 30 to 50 km"],
           ["Brillouin", "Continuous profile, plus strain", "Minus 40 to 300 °C; 800 °C in research systems", "Over 100 km"]]),
    p("A distributed system takes a few seconds to a few minutes per measurement cycle, with temperature resolution down to a fraction of a degree."),
    h2("datasheets", "What Four Probe Datasheets Specify"),
    p("These are the published figures for four commercial point probes, each aimed at a different application."),
    table(["Probe", "Principle", "Range", "Accuracy and speed", "Length"],
          [[ext("https://www.qualitrolcorp.com/wp-content/uploads/2020/04/AP-M09-12L-06E-1903-T2S-Standard_and_Disk.pdf", "Qualitrol T2 winding probe"), "GaAs", "Minus 80 to 250 °C", "±1 °C system, 250 ms response", "1 to 15 m, up to 500 m on request"],
           [ext("https://polytec.com/fileadmin/website/optical-systems/faseroptische-messtechnik/pdf/temperatursensor-otg-p.pdf", "Opsens OTG P"), "GaAs", "Minus 40 to 250 °C", "See datasheet", "1.5 m standard"],
           [ext("https://tempsens.com/ct/temperature-sensing-solutions/special-thermal-solutions/fibre-optic-sensor/fluorescence-based-fiber-optic-temperature-sensors/", "Tempsens FluoroSenz"), "Fluorescence", "Minus 40 to 260 °C", "±1 °C, 0.1 °C resolution, 1 s per channel, up to 16 channels", "1 to 25 m"],
           [ext("https://www.mks.com/mam/celum/celum_assets/mks/resources/FiberOpticProbe-DMK-0063A-1-DS.pdf", "MKS process probe"), "Not stated", "Minus 40 to 150 °C; minus 100 to 450 °C custom", "±0.5 °C", "2 m pigtail"]]),
    p("The transformer probe tip is only 300 µm across, on a 200 µm polyimide coated fiber. Its materials are rated by ASTM D149 at more than 22,000 V/mm for the polyimide tube and more than 15,000 V/mm for the coated fiber, with partial discharge below 5 pC."),
    h2("uses", "Where They Are Used"),
    rows([
        ("Power transformers and reactors", "Probes sit in winding spacers of oil filled and dry type units, including UHV and HVDC windings, to read the hot spot directly."),
        ("MRI and medical", "Probes monitor patients and materials inside the scanner."),
        ("Microwave and RF heating", "Microwave chemistry and RF soil remediation use non metallic probes; Opsens offers a ceramic tube for microwave fields."),
        ("Semiconductor plasma processes", "MKS sells its probe for repeatable plasma process temperature."),
        ("Long assets", "Distributed systems watch pipelines, tunnels for fire and structures over kilometres."),
    ]),
    dyk("A GaAs probe is not perfectly blind to magnetism. In very strong fields it shows a small offset roughly proportional to the square of the field strength, depending on crystal orientation, geometry and impurities."),
    h2("install", "Installing and Looking After Them"),
    p("Fiber damage or sharp bends degrade the signal. The MKS probe specifies a 25 mm minimum pigtail bend radius, and the transformer probe ships with a dust cap over its ST connector."),
    p("Point probe makers say their probes need no recalibration, while distributed systems need calibration and loss correction along the fiber. The interrogator also costs more up front than a thermocouple system."),
    p("Response time still matters as it does for any sensor. The " + ext("https://zentacalculator.com/engineering/sensor-response-time/", "sensor response time calculator") + " shows how far a reading lags a step change, and our guide to " + link("/temperature-sensor-response-time", "temperature sensor response time") + " explains the time constant."),
    h2("faq", "Frequently Asked Questions"),
    faq([
        ("Can the electronics stay outside a hazardous area?", "Yes. The probe is completely non conductive, and the fiber optical thermometer article notes fibers up to 2.5 miles (about 4 km) long, so the analyser can sit outside the hazardous area."),
        ("How do fiber optic sensors compare with infrared thermometers?", "An infrared thermometer reads a surface it can see, while a fiber probe touches the point it measures, even inside a winding. Our " + link("/infrared-temperature-measurement-basics", "infrared temperature measurement guide") + " covers the non contact option."),
        ("Can one fiber replace many thermocouples?", "With FBGs or a distributed system, yes. One FBG channel can carry up to 20 gratings, and a DTS gives a reading at every metre, which is why they suit long pipelines and tunnels. See the " + ext("https://www.instrumentationblog.in/types-of-temperature-sensors/", "types of temperature sensors") + " for where each fits, and our " + link("/how-an-rtd-works", "RTD guide") + " for the conventional option."),
    ]),
]
