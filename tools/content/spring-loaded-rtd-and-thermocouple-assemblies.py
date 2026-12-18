META = {
    "category": "temperature-measurement-guides",
    "title": "Spring Loaded RTD and Thermocouple Assemblies in Thermowells",
    "keyword": "spring loaded RTD",
    "subtitle": "Why sensor tip contact with the thermowell bottom matters, what an air gap does to response time, how sheath and bore sizes match, and how to fit a spring loaded assembly",
    "meta_title": "Spring Loaded RTD and Thermocouple Assemblies",
    "meta_description": "How a spring loaded RTD or thermocouple keeps its tip on the thermowell bottom, what an air gap costs in response time, bore sizes and fitting tips.",
    "summary": "Spring loaded RTD and thermocouple assemblies keep the sensor tip pressed on the thermowell bottom. Response time figures, bore and sheath sizes, and fitting advice.",
    "card_title": "Spring Loaded RTD and Thermocouple Assemblies",
    "author": "SWME Technical Staff",
    "published": "2026-12-18",
    "status": "published",
    "sort_order": 22,
    "thumbnail": "thumbnail.webp",
}

_C = "#d9480f"
_TX = "#a33608"


def _assembly(x, gap, title, note1, note2):
    """Draw head, nipple, thermowell and sensor centred on x. gap in px between tip and well bottom."""
    out = f'<text x="{x}" y="36" text-anchor="middle" font-size="14" font-weight="700" fill="{_TX}">{title}</text>'
    # head
    out += f'<rect x="{x - 45}" y="50" width="90" height="46" rx="10" fill="#dee2e6" stroke="#495057" stroke-width="2"/>'
    out += f'<text x="{x + 52}" y="78" font-size="12" fill="#212529">Head</text>'
    # nipple
    out += f'<rect x="{x - 14}" y="96" width="28" height="44" fill="#ced4da" stroke="#495057"/>'
    # process pipe wall
    out += f'<rect x="{x - 110}" y="140" width="220" height="12" fill="#adb5bd"/>'
    # thermowell: bore walls
    out += f'<path d="M{x - 22},152 L{x - 22},330 Q{x - 22},350 {x},350 Q{x + 22},350 {x + 22},330 L{x + 22},152" fill="#e9ecef" stroke="#495057" stroke-width="2"/>'
    out += f'<rect x="{x - 9}" y="152" width="18" height="184" fill="#fff"/>'
    # sensor sheath
    bottom = 336 - gap
    out += f'<rect x="{x - 6}" y="70" width="12" height="{bottom - 70}" fill="{_C}"/>'
    out += f'<circle cx="{x}" cy="{bottom}" r="6" fill="{_C}"/>'
    return out


def _spring(x, y0, y1):
    pts = []
    n = 8
    for i in range(n + 1):
        yy = y0 + (y1 - y0) * i / n
        xx = x - 12 if i % 2 else x + 12
        pts.append(f"{xx},{yy:.0f}")
    return f'<polyline points="{" ".join(pts)}" fill="none" stroke="#2b8a3e" stroke-width="2.5"/>'


_SVG = (
    arrow_defs(_C)
    + _assembly(220, 0, "Spring loaded sensor", "", "")
    + _spring(220, 100, 136)
    + '<text x="262" y="114" font-size="12" fill="#2b8a3e">Spring in the fitting</text>'
    + '<text x="262" y="130" font-size="12" fill="#2b8a3e">pushes the sheath down</text>'
    + '<line x1="258" y1="118" x2="234" y2="118" stroke="#2b8a3e"/>'
    + '<text x="270" y="356" font-size="12" fill="#212529">Tip pressed on</text>'
    + '<text x="270" y="372" font-size="12" fill="#212529">the well bottom</text>'
    + '<line x1="268" y1="352" x2="230" y2="340" stroke="#212529"/>'
    + '<text x="120" y="250" text-anchor="end" font-size="12" fill="#212529">Thermowell</text>'
    + '<line x1="124" y1="246" x2="196" y2="246" stroke="#212529"/>'
    + _assembly(580, 26, "Fixed length sensor, too short", "", "")
    + '<text x="640" y="300" font-size="12" fill="#a35400">Air gap insulates</text>'
    + '<text x="640" y="316" font-size="12" fill="#a35400">the tip from the well</text>'
    + '<line x1="638" y1="306" x2="590" y2="322" stroke="#a35400"/>'
    + '<text x="580" y="388" text-anchor="middle" font-size="12" fill="#495057">A 1/4 inch gap can add about 30 s</text>'
    + '<text x="70" y="168" font-size="12" fill="#495057">Process</text>'
    + '<text x="430" y="168" font-size="12" fill="#495057">Process</text>'
)

BODY = [
    takeaways([
        "A spring in the fitting presses the sensor tip against the inside bottom of the thermowell, so heat reaches the element by contact rather than across air.",
        "An air gap of 1/4 inch at the tip can add about 30 seconds to an assembly's response.",
        "One plant traced readings that lagged by close to 30 minutes to sensors that were too short to touch the well bottom.",
        "Match the sheath to the bore: a 0.260 inch bore takes elements up to 0.252 inch, and a 7 mm bore suits 6 mm probes.",
    ]),
    p("Most temperature points in a plant put the sensor inside a " + link("/thermowells", "thermowell") + ", not in the process. The element only reads the process well if its tip touches metal that touches the process. A <strong>spring loaded RTD</strong> or thermocouple from our " + link("/rtd-thermocouples", "RTD and thermocouple") + " range is built to make sure it does."),
    h2("story", "A Plant That Waited Half an Hour"),
    p("A sensor maker describes a customer whose temperature readings lagged by close to 30 minutes longer than they should. The cause was almost always the same: the sensor tips were not long enough to reach the bottom of the process wells."),
    p("The fix in that " + ext("https://blog.wika.com/us/products/temperature-products/bottom-rtd-sensor-reading-delays/", "case on bottoming RTD sensors") + " was a spring loaded RTD assembly, chosen so the tip reached the inside bottom of extra deep thermowells."),
    h2("how", "How a Spring Loaded RTD Seats in the Well"),
    svg(_SVG, "Two thermowell assemblies: on the left a spring in the head fitting presses the sensor tip onto the well bottom; on the right a fixed length sensor stops short, leaving an air gap at the tip.", 400),
    rows([
        ("Spring", "Sits in the fitting between head and well, so the sheath slides down and stays under load. One maker's probe lists 5/8 inch of travel."),
        ("Contact", "Tightening the fitting compresses the spring and holds the tip on the well bottom, giving what makers call positive tip contact."),
        ("Removal", "Because the sensor is a separate insert, it can be pulled from a live well without opening the process, as an " + ext("https://library.e.abb.com/public/4130143d2896c71785257bf7000776fa/D-TS-V1018-EN_F.pdf", "assembly data sheet") + " describes."),
    ]),
    p("Some makers move the spring inside the probe. One design preloads a thin film RTD with constant force against the inner wall of its own sheath, avoiding potting compound that acts like an insulator."),
    p("Thermocouples get the same benefit, since the hot junction also sits at the tip. Our guide to " + link("/what-is-a-thermowell", "what a thermowell does") + " covers the well itself."),
    h2("gap", "What an Air Gap Does to Response"),
    table(["Case", "Figure", "Source"], [
        ["Bare 1/4 inch Pt100 probe, 63% of a 25 to 77 °C step", "7 s", "Probe data sheet"],
        ["Probe in a thermowell with tip contact", "About 10 s to 50%, 40 s to 90%", "Sensor maker"],
        ["Same assembly with a 1/4 inch tip gap", "About 30 s added, 60 s or more total", "Sensor maker"],
        ["Field case, sensors short of the well bottom", "Close to 30 minutes of extra lag", "Bottoming case"],
    ]),
    p("The contact and gap figures come from a " + ext("https://www.ifm.com/us/en/us/learn-more/temperature/thermowells/response-time", "thermowell response time page") + ". It says thermal grease greatly reduces the gap penalty, and that a gap is acceptable in a long storage tank well but not in a short well on a flowing pipe."),
    p("Flow matters as well. Faster flow and fluids with a higher heat capacity cut the time considerably, which is why the same assembly is far slower in air than in water. The " + ext("https://zentacalculator.com/engineering/sensor-response-time/", "sensor response time calculator") + " estimates the reading after a given time, and our " + link("/temperature-sensor-response-time", "response time guide") + " explains T50 and T90."),
    h2("sizes", "Matching a Spring Loaded RTD Sheath to the Bore"),
    rows([
        ("Imperial", "A 0.260 inch bore suits RTDs, #14 AWG thermocouples and other elements up to 0.252 inch outside diameter, so a 1/4 inch sheath fits."),
        ("Metric", "One supplier makes 7 mm bore wells for 6 mm probes and 11 mm bores for 10 mm probes."),
        ("Thread", "Many probes have a 1/2 inch NPT hex nipple that threads straight into the well, with a head holding the terminal block."),
    ]),
    p("The bore and probe data are from " + ext("https://cdn.automationdirect.com/static/templates/psrtdprobeslhn.pdf", "an RTD probe and thermowell catalogue") + ". A sheath that is too thin for the bore leaves a radial gap all round, which slows the reading in the same way."),
    h3("Head and terminals"),
    p("A typical cast aluminium head has a 1/2 inch NPT process opening and a 3/4 inch NPT conduit entry, rated NEMA 4X and IP66. A two terminal block serves a thermocouple and a three terminal block a 3 wire RTD."),
    h3("Length"),
    p("Order the insert to suit the well's bore depth, plus the lag and nipple length between well and head. The spring then takes up small differences."),
    p("One maker builds spring loaded inserts from 2 inch immersion length upward in half inch steps. Spring loaded designs are also recommended for vibration, as our guide to " + link("/how-an-rtd-works", "how an RTD works") + " notes."),
    h2("fit", "Fitting a Spring Loaded RTD Correctly"),
    twocol([
        ("Do", "bi-check-circle", [
            "Confirm the insert length against the well drawing before ordering",
            "Check that the spring compresses when the fitting is tightened",
            "Use thermal compound in short wells on flowing pipes",
            "Use a well for any pressure duty; one maker limits its compression fittings to 500 psi",
            "Follow the torque the well maker gives; one quotes 40 lb ft, or hand tight then 1 to 2 turns",
        ]),
        ("Avoid", "bi-x-circle", [
            "Cutting or bending a sheath to make it fit",
            "Reusing a compression fitting at a new depth; its ferrule locks once tightened",
            "Assuming a slow reading is a bad sensor before checking tip contact",
            "Leaving a thin sheath loose in an oversized bore",
        ]),
    ]),
    p("A quick check on site: compare the sensor against a reference after a known step, or test the insert in a dry block. Our " + link("/how-to-calibrate-a-temperature-sensor-with-a-dry-block-calibrator", "dry block calibration guide") + " shows how, and these " + ext("https://www.instrumentationblog.in/category/process-instrumentation/temperature-measurements/", "temperature measurement tutorials") + " cover the sensors themselves."),
    h2("faq", "Frequently Asked Questions"),
    faq([
        ("Can I fit a spring loaded insert into any thermowell?", "Only if the bore suits the sheath and the head or nipple thread matches the well. The insert length must also allow the spring to compress when the fitting is made up."),
        ("Does a spring loaded sensor make the well stronger?", "No. The well still has to be designed for pressure, flow and vibration. Our " + link("/thermowell-wake-frequency-calculation-explained", "wake frequency guide") + " covers that check."),
        ("Should I use thermal paste as well as a spring?", "Where response matters, yes. The spring holds tip contact, and the compound fills any gap left around the sheath. Some makers leave the choice to the application."),
        ("How do I know if tip contact has been lost?", "A reading that lags the process far more than its neighbours, or that responds slowly to a step change, is the usual sign. Pull the insert and check the length against the bore depth."),
    ]),
]
