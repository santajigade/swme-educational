META = {
    "category": "flow-measurement-guides",
    "title": "Clamp On Ultrasonic Flow Meter Basics",
    "keyword": "clamp on ultrasonic flow meter",
    "subtitle": "How transit time and Doppler meters measure flow through the pipe wall, V, W and Z mounting, the pipe data they need, installation rules and how to fix a weak signal",
    "meta_title": "Clamp On Ultrasonic Flow Meter Basics",
    "meta_description": "Clamp on ultrasonic flow meter basics: transit time vs Doppler, V, W and Z mounting, straight runs, pipe data, accuracy and signal troubleshooting.",
    "summary": "How clamp on ultrasonic flow meters measure through the pipe wall, how to mount them and what limits their accuracy.",
    "card_title": "Clamp On Ultrasonic Flow Meter Basics",
    "author": "SWME Technical Staff",
    "published": "2026-11-30",
    "status": "published",
    "sort_order": 10,
    "thumbnail": "thumbnail.webp",
    "infographic": {
        "layout": "compare",
        "title": "Transit Time vs Doppler",
        "alt": "Infographic comparing transit time and Doppler clamp on ultrasonic flow meters on how they measure, the liquids they suit and typical accuracy",
        "columns": [
            ["Transit time", ["Times pulses sent with and against the flow", "Suits clean liquids such as water and oil", "Typically about 1 to 2% of reading", "Too much gas or solids weakens the signal"]],
            ["Doppler", ["Measures the frequency shift from particles or bubbles", "Needs at least 100 ppm of particles of 100 micron or larger", "About 1% when properly calibrated", "Generally will not work on drinking water"]],
        ],
    },
}

_C = "#1971c2"
_T = "#14508a"


def _t(x, y, s, size=13, w="700", fill=_T, anchor="middle"):
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{size}" font-weight="{w}" fill="{fill}">{s}</text>'


def _pipe(x0, x1, top, bot):
    return (f'<rect x="{x0}" y="{top}" width="{x1 - x0}" height="{bot - top}" fill="#eef5fd" stroke="none"/>'
            f'<line x1="{x0}" y1="{top}" x2="{x1}" y2="{top}" stroke="#495057" stroke-width="6"/>'
            f'<line x1="{x0}" y1="{bot}" x2="{x1}" y2="{bot}" stroke="#495057" stroke-width="6"/>')


def _sensor(x, y, up=True):
    h = -22 if up else 22
    yy = y + h if up else y
    return f'<rect x="{x - 22}" y="{min(y, y + h)}" width="44" height="22" rx="4" fill="#1971c2"/>'


_diag = (
    '<defs><marker id="fa" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto">'
    '<path d="M0,0 L10,5 L0,10 z" fill="#2b8a3e"/></marker></defs>'
    # V method (left)
    + _t(200, 30, "V method: both sensors on one side", 14)
    + _pipe(40, 360, 80, 200)
    + _sensor(130, 77) + _sensor(270, 77)
    + '<polyline points="130,80 200,197 270,80" fill="none" stroke="#c92a2a" stroke-width="2.5" stroke-dasharray="6,4"/>'
    + _t(130, 50, "A", 13, "700", "#1971c2") + _t(270, 50, "B", 13, "700", "#1971c2")
    + _t(200, 232, "Sound crosses the pipe twice", 12, "400", "#555")
    + _t(200, 250, "Panametrics: try this first from 25 to 500 mm", 12, "400", "#555")
    # Z method (right)
    + _t(600, 30, "Z method: sensors on opposite sides", 14)
    + _pipe(440, 760, 80, 200)
    + _sensor(530, 77) + _sensor(670, 203, up=False)
    + '<line x1="530" y1="80" x2="670" y2="200" stroke="#c92a2a" stroke-width="2.5" stroke-dasharray="6,4"/>'
    + _t(530, 50, "A", 13, "700", "#1971c2") + _t(670, 248, "B", 13, "700", "#1971c2")
    + _t(600, 270, "One crossing, strongest signal,", 12, "400", "#555")
    + _t(600, 288, "used above about 500 mm", 12, "400", "#555")
    # flow arrows
    + '<line x1="60" y1="140" x2="110" y2="140" stroke="#2b8a3e" stroke-width="3" marker-end="url(#fa)"/>'
    + '<line x1="460" y1="140" x2="510" y2="140" stroke="#2b8a3e" stroke-width="3" marker-end="url(#fa)"/>'
    + _t(85, 160, "Flow", 12, "700", "#2b8a3e") + _t(485, 160, "Flow", 12, "700", "#2b8a3e")
    # timing note
    + '<rect x="120" y="310" width="560" height="72" rx="10" fill="#f8f9fa" stroke="#ced4da"/>'
    + _t(400, 336, "A to B (with the flow) arrives sooner than B to A (against the flow)", 13, "700", _T)
    + _t(400, 360, "The time difference is proportional to the average flow velocity", 13, "400", "#333")
)

BODY = [
    takeaways([
        "A clamp on ultrasonic flow meter straps to the outside of a full pipe, so it needs no cutting, no shutdown and causes no pressure loss.",
        "Transit time meters suit clean liquids and are typically good to about 1 to 2% of reading. Doppler meters need particles or bubbles.",
        "Accuracy depends on correct pipe data: outside diameter, wall thickness, material and any liner. A 1% error in diameter gives about 2% error in flow.",
        "Allow about 10D upstream and 5D downstream, and mount on the side of a horizontal pipe, never on the top or bottom.",
    ]),
    p("A <strong>clamp on ultrasonic flow meter</strong> measures liquid flow by sending ultrasound through the pipe wall from sensors fixed to the outside. Nothing touches the liquid, so the meter can go on a running line. SWME supplies " + link("/flowmeters", "flowmeters") + " and " + link("/flow-transmitters", "flow transmitters") + " for water, utilities and process plants, and our article on the " + link("/blog/xft-clamp-on-ultrasonic-flow-meter-uae", "XFT clamp on ultrasonic flow meter") + " covers one specific model."),
    toc([("principle", "How a clamp on ultrasonic flow meter works"), ("doppler", "Doppler meters"), ("mounting", "V, W and Z mounting"),
         ("install", "Installation"), ("example", "Worked example"), ("pros", "Strengths and limits"),
         ("trouble", "Troubleshooting"), ("mistakes", "Common mistakes"), ("faq", "FAQ")]),
    h2("principle", "How a Clamp On Ultrasonic Flow Meter Works"),
    p("Emerson's page on " + ext("https://emerson.com/en-us/automation/measurement-instrumentation/flow-measurement/about-non-intrusive-ultrasonic-flow-meters", "non intrusive ultrasonic flow meters") + " describes the transit time method. Two sensors take turns sending pulses with and against the flow. The pulse travelling downstream arrives sooner, and the difference in transit time is proportional to the average flow velocity. The transmitter then works out volume flow from the pipe cross section, which Endress+Hauser writes as Q = v x A. The sign of the time difference shows the flow direction, so the meter reads both ways."),
    p("Endress+Hauser's " + ext("https://www.dk.endress.com/da/support-overview/learning-center/flow-measuring-principle-ultrasonic-methods", "explanation of ultrasonic measuring principles") + " adds that measuring in both directions cancels the effect of temperature on the speed of sound, and that no particles or bubbles are needed. Gas or solids weaken the signal, and measurement becomes a problem when their content is high. Fibrous solids are especially difficult."),
    svg(_diag, "V and Z mounting for a transit time clamp on ultrasonic flow meter. The pulse sent with the flow arrives first, and the time difference gives the velocity", 400),
    p("Published accuracy varies by maker and by how well the meter is set up:"),
    table(["Source", "Accuracy", "Repeatability"], [
        ["Emerson (Flexim)", "Typically 1% of measured value", "0.15%"],
        ["Baker Hughes (Panametrics)", "±1 to 2% of reading for fixed clamp on; general practice ±0.5 to ±2.0%", "About 0.2 to 0.3%"],
        ["Endress+Hauser", "±2% of reading typical", "±0.3%"],
        ["Siemens FST020", "±1.0% of flow above 0.3 m/s", "±0.25%"],
    ]),
    p("Siemens gives a velocity range up to ±12 m/s depending on pipe size, and pipe sizes from 10 mm to 10 m. Flexim lists inside diameters from 6 to 6,500 mm for liquids, with a turndown over 1:1000. The " + ext("https://zentacalculator.com/engineering/turndown-ratio/", "turndown ratio calculator") + " shows the flow range a given turndown covers on your line."),
    h2("doppler", "Doppler Meters"),
    p("A Doppler meter measures the frequency shift of a signal reflected from particles or bubbles, and that shift is proportional to the flow. Omega's notes on " + ext("https://www.dwyeromega.com/en-au/resources/ultrasonic-flow-meters", "ultrasonic flow meter types") + " say it needs at least 100 ppm of suspended particles or bubbles of 100 micron or larger, and that it will generally not work on distilled or drinking water. It measures the velocity of the particles, not of the liquid itself. Accuracy is about ±1% when properly calibrated but only within ±20% on lined pipes, and in most cases a clamp on Doppler meter will not work at all on a lined pipe."),
    INFOGRAPHIC,
    h2("mounting", "V, W and Z Mounting"),
    p("Omega's transducer installation guide describes three paths for the sound. The V method crosses the pipe twice and balances travel time against signal strength. The W method crosses four times, which gives the best time resolution but the weakest signal, so it suits low flows in smaller pipes. The Z method puts the sensors on opposite sides for a single crossing and the strongest signal, for large pipes or poorly transmitting materials. Baker Hughes' " + ext("https://dam.bakerhughes.com/m/48785e11c03eeb09/original/Ultrasonic-Flow-Transducers-for-Liquids-Installation-Guide.pdf", "transducer installation guide for liquids") + " says to always try the double traverse first from 25 mm to 500 mm, and that single traverse is typically used above 500 mm."),
    h2("install", "Installation"),
    checklist([
        ("Enter the pipe data", "Krohne lists outside diameter, wall thickness, pipe material, and liner material and thickness. Use a thickness gauge or pipe tables."),
        ("Find a straight run", "Siemens asks for 10D upstream and 5D downstream, more after double elbows out of plane or a partly open valve. Endress+Hauser says clamp on systems can need 15 x DN or more."),
        ("Pick the position", "On horizontal pipe, never on the top or bottom: gas collects at the top and sediment at the bottom. Siemens says at least 20° off vertical."),
        ("Make sure the pipe is full", "Siemens requires a completely full pipe at the sensors. Avoid vertical downward flow and the pump suction side, and put control valves downstream."),
        ("Prepare the surface", "Wire brush, sand or grind off corrosion while keeping the pipe curvature. Sound paint can stay; plastic pipe needs only soap and water."),
        ("Apply couplant", "Omega uses a bead of silicone grease about 12 mm wide, and a high temperature paste above 55 °C. Siemens recommends permanent couplant for long term installations."),
    ]),
    p("Our guide on " + link("/straight-pipe-run-requirements-for-flow-meters", "straight pipe run requirements") + " compares the upstream and downstream lengths for each meter type. Omega adds that if 10D and 5D are not available, two thirds of the straight run should go upstream and one third downstream, at reduced accuracy. Cement or mortar linings should be saturated for at least 2 weeks to release trapped air."),
    h2("example", "Worked Example"),
    p("A clamp on ultrasonic flow meter on a pipe with an inside diameter of 200 mm reads 1.5 m/s. The area is A = π x 0.200² ÷ 4 = 0.031416 m², so Q = 1.5 x 0.031416 = 0.047124 m³/s, or 169.6 m³/h. At Siemens' ±1.0% of flow, that is ±1.7 m³/h. Now suppose the inside diameter was entered as 198 mm, 1% too small. The area becomes 0.030791 m² and the meter shows 166.3 m³/h, about 2% low, because area goes with the square of diameter. The " + ext("https://zentacalculator.com/engineering/pipe-flow-velocity/", "pipe flow velocity calculator") + " converts between velocity and flow for any pipe size, and the " + ext("https://zentacalculator.com/engineering/reynolds-number/", "Reynolds number calculator") + " checks whether the flow sits in the transition region from 1,000 to 5,000 that Siemens says to avoid for best accuracy."),
    dyk("A stronger signal is not always better. Omega says a signal strength from 5 to 98 is acceptable on its meters, and above 98 the amplifiers saturate and the readings turn erratic. Emerson also notes that Flexim's flow disturbance correction allows straight runs as short as 2D."),
    h2("pros", "Strengths and Limits"),
    twocol([
        ("Strengths", "bi-check-circle", ["Installs without process interruption or pressure loss (Emerson)", "No wetted parts, wear or leaks", "No pipe cutting or welding; can be fitted in less than an hour (Baker Hughes)", "Bidirectional, and one meter can serve many pipe sizes"]),
        ("Limits", "bi-exclamation-triangle", ["Not recommended for custody transfer or maximum accuracy (Emerson)", "Pipe must be full", "Liners, buildup and wall condition weaken the signal", "Temperature swings or vibration can disturb coupling (Omega)"]),
    ]),
    p("Our guide to " + link("/types-of-flow-meters", "types of flow meters") + " shows where clamp on ultrasonic meters fit against magnetic, Coriolis and vortex meters, and more " + ext("https://www.instrumentationblog.in/category/process-instrumentation/flow-measurement/", "flow measurement articles") + " cover the other principles."),
    h2("trouble", "Troubleshooting"),
    p("A Katronic " + ext("https://www.heatingandprocess.com/?p=14143", "article on clamp on meter troubleshooting") + " says the meter stops measuring when the signal falls below minus 10 dB, the noise rises above 10 dB, or the signal to noise ratio drops below 6 dB."),
    rows([
        ("Low signal", "Check that the pipe is fully flooded, the sensor orientation and spacing, the wiring, and the solids or gas content. Reduce the number of passes, down to one."),
        ("Noise with no flow", "Look for loose wire strands and earth the cable screens."),
        ("Readings drift over months", "Check the couplant coverage; Katronic suggests a yearly check in harsh conditions."),
        ("Readings off after fitting", "Omega says to verify the transducer spacing against the value the meter calculates."),
    ], "Symptoms and checks"),
    p("Our article on " + link("/blog/flow-meter-incorrect-readings-causes-fixes", "flow meter incorrect readings") + " lists more causes that apply to every meter type."),
    h2("mistakes", "Common Mistakes to Avoid"),
    mistakes([
        ("Guessing the wall thickness.", "Measure it or take it from pipe tables; the meter calculates the inside diameter from it."),
        ("Mounting on top of the pipe.", "Gas collects there and blocks the signal."),
        ("Using Doppler on clean water.", "It needs at least 100 ppm of particles or bubbles of 100 micron or larger."),
        ("Ignoring the liner.", "Enter its material and thickness; a Doppler clamp on meter in most cases will not work on a lined pipe."),
    ]),
    h2("faq", "Frequently Asked Questions"),
    faq([
        ("How accurate is a clamp on ultrasonic flow meter?", "Makers quote about 1 to 2% of reading for transit time meters, for example ±1.0% of flow above 0.3 m/s for the Siemens FST020."),
        ("Does it work on plastic pipe?", "Yes. Omega says plastic pipe needs only soap and water before mounting. Enter the pipe material correctly, because the meter uses it with the other pipe data."),
        ("Can it measure a partly full pipe?", "No. Flexim says measurement on partially filled pipes is not possible, and Siemens requires a full pipe at the sensors."),
    ]),
]
