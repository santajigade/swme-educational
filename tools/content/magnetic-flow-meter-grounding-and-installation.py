META = {
    "category": "flow-measurement-guides",
    "title": "Magnetic Flow Meter Grounding and Installation",
    "keyword": "magnetic flow meter grounding",
    "subtitle": "Why the liquid must sit at the meter's potential, when to use grounding rings, electrodes, lining protectors or straps, how to handle cathodic protection, and the full pipe, orientation and straight run rules that go with them",
    "meta_title": "Magnetic Flow Meter Grounding and Installation Guide",
    "meta_description": "Magnetic flow meter grounding by pipe type: rings, electrodes, straps, cathodic protection, orientation, straight runs and how to spot a bad ground.",
    "summary": "How to ground a magmeter on metal, lined and plastic pipe, what changes on cathodically protected lines, and the installation rules that keep the signal clean.",
    "card_title": "Magnetic Flow Meter Grounding",
    "author": "SWME Technical Staff",
    "published": "2026-12-06",
    "status": "published",
    "sort_order": 14,
    "thumbnail": "thumbnail.webp",
    "infographic": {
        "layout": "grid",
        "title": "Grounding a Magmeter: Four Common Cases",
        "alt": "Infographic grid of four magnetic flow meter grounding cases: conductive unlined pipe, lined or plastic pipe, low conductivity fluid and cathodically protected pipe",
        "steps": [
            ["Bare metal pipe", "The pipe already touches the liquid. Bond the meter flanges to the pipe flanges and to earth."],
            ["Lined or plastic pipe", "The pipe cannot reach the liquid. Fit grounding rings, lining protectors or a grounding electrode."],
            ["Low conductivity fluid", "Below 100 µS/cm Emerson prefers grounding rings to a grounding electrode."],
            ["Cathodic protection", "Keep the meter off earth and bond the two pipe flanges to each other around it."],
        ],
    },
}

_C = "#1971c2"
_T = "#14508a"
_G = "#2b8a3e"


def _t(x, y, s, size=13, w="700", fill=_T, anchor="middle"):
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{size}" font-weight="{w}" fill="{fill}">{s}</text>'


_diag = (
    '<defs><marker id="mga" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto">'
    '<path d="M0,0 L10,5 L0,10 z" fill="#1971c2"/></marker></defs>'
    # fluid in bore
    + '<rect x="20" y="140" width="760" height="100" fill="#e7f5ff"/>'
    # left plastic pipe
    + '<rect x="20" y="124" width="170" height="16" fill="#ced4da"/><rect x="20" y="240" width="170" height="16" fill="#ced4da"/>'
    + '<rect x="170" y="100" width="40" height="40" fill="#adb5bd"/><rect x="170" y="240" width="40" height="40" fill="#adb5bd"/>'
    # right plastic pipe
    + '<rect x="610" y="124" width="170" height="16" fill="#ced4da"/><rect x="610" y="240" width="170" height="16" fill="#ced4da"/>'
    + '<rect x="590" y="100" width="40" height="40" fill="#adb5bd"/><rect x="590" y="240" width="40" height="40" fill="#adb5bd"/>'
    # gaskets
    + ''.join(f'<rect x="{x}" y="104" width="4" height="36" fill="#343a40"/><rect x="{x}" y="240" width="4" height="36" fill="#343a40"/>' for x in (210, 222, 574, 586))
    # grounding rings (metal), tab below
    + ''.join(f'<rect x="{x}" y="96" width="8" height="44" fill="{_G}"/><rect x="{x}" y="240" width="8" height="52" fill="{_G}"/>'
              f'<circle cx="{x + 4}" cy="296" r="6" fill="#fff" stroke="{_G}" stroke-width="3"/>' for x in (214, 578))
    # meter flanges and body
    + '<rect x="226" y="100" width="20" height="40" fill="#74c0fc"/><rect x="226" y="240" width="20" height="40" fill="#74c0fc"/>'
    + '<rect x="554" y="100" width="20" height="40" fill="#74c0fc"/><rect x="554" y="240" width="20" height="40" fill="#74c0fc"/>'
    + '<rect x="246" y="108" width="308" height="32" fill="#d0ebff" stroke="#1971c2" stroke-width="2"/>'
    + '<rect x="246" y="240" width="308" height="32" fill="#d0ebff" stroke="#1971c2" stroke-width="2"/>'
    # liner
    + '<rect x="226" y="134" width="348" height="6" fill="#e8590c"/><rect x="226" y="240" width="348" height="6" fill="#e8590c"/>'
    # transmitter
    + '<rect x="380" y="74" width="40" height="34" fill="#a5d8ff" stroke="#1971c2" stroke-width="2"/>'
    + '<rect x="340" y="22" width="120" height="52" rx="8" fill="#fff" stroke="#1971c2" stroke-width="2.5"/>'
    + _t(400, 53, "Transmitter", 13)
    # electrode
    + '<circle cx="400" cy="190" r="8" fill="#f59f00" stroke="#a35400" stroke-width="2"/>'
    + _t(400, 218, "Electrode (axis horizontal)", 12, "600", "#a35400")
    + _t(470, 160, "Insulating liner", 12, "600", "#c2410c")
    # flow
    + _t(70, 195, "Process liquid", 12, "600", _T, "start")
    + '<line x1="650" y1="200" x2="750" y2="200" stroke="#1971c2" stroke-width="3" marker-end="url(#mga)"/>'
    + _t(700, 186, "Flow", 13)
    + _t(100, 274, "Plastic or lined pipe", 12, "600", "#495057")
    # ring labels
    + '<line x1="150" y1="72" x2="214" y2="98" stroke="#495057" stroke-width="1.2"/>' + _t(130, 66, "Grounding ring", 12, "700", _G)
    + '<line x1="650" y1="72" x2="586" y2="98" stroke="#495057" stroke-width="1.2"/>' + _t(670, 66, "Grounding ring", 12, "700", _G)
    # meter ground terminal and straps
    + '<circle cx="400" cy="290" r="7" fill="#fff" stroke="#343a40" stroke-width="3"/>'
    + '<line x1="400" y1="272" x2="400" y2="283" stroke="#343a40" stroke-width="3"/>'
    + f'<path d="M218,302 Q300,330 393,292" fill="none" stroke="{_G}" stroke-width="3"/>'
    + f'<path d="M582,302 Q500,330 407,292" fill="none" stroke="{_G}" stroke-width="3"/>'
    + _t(286, 342, "Grounding strap", 12, "600", _G) + _t(514, 342, "Grounding strap", 12, "600", _G)
    # earth
    + '<line x1="400" y1="297" x2="400" y2="340" stroke="#343a40" stroke-width="2.5"/>'
    + '<line x1="382" y1="340" x2="418" y2="340" stroke="#343a40" stroke-width="2.5"/>'
    + '<line x1="388" y1="347" x2="412" y2="347" stroke="#343a40" stroke-width="2.5"/>'
    + '<line x1="394" y1="354" x2="406" y2="354" stroke="#343a40" stroke-width="2.5"/>'
    + _t(400, 376, "Meter ground terminal to earth", 12, "600", "#343a40")
)

BODY = [
    takeaways([
        "A magmeter's flow signal is tiny. Emerson puts it on the order of 300 µV per m/s of velocity, so the liquid, the sensor and the transmitter reference must share one potential.",
        "Bare metal pipe usually grounds the liquid for you. Lined and plastic pipe needs grounding rings, lining protectors or a grounding electrode.",
        "On cathodically protected lines the meter is isolated from earth, with the pipe flanges bonded around it.",
        "Grounding only works with a full pipe, electrodes near horizontal and about 5 DN upstream and 2 DN downstream of the electrode axis.",
    ]),
    p("Emerson calls improper grounding and wiring the number one cause of magnetic flowmeter issues. <strong>Magnetic flow meter grounding</strong> connects the process liquid to the meter, and the meter to earth, in a way that suits the pipe material. SWME supplies electromagnetic " + link("/flowmeters", "flowmeters") + " and remote " + link("/flow-transmitters", "flow transmitters") + "."),
    toc([("why", "Why the liquid must share the meter's potential"), ("methods", "Rings, electrodes, protectors and straps"),
         ("pipe", "Magnetic flow meter grounding by pipe type"), ("cathodic", "Cathodic protection and electrolytic lines"),
         ("install", "Installation rules"), ("troubleshoot", "Troubleshooting a bad ground"), ("mistakes", "Common mistakes"), ("faq", "FAQ")]),
    h2("why", "Why the Liquid Must Share the Meter's Potential"),
    p("Our guide to the " + link("/electromagnetic-flow-meter-working-principle", "electromagnetic flow meter working principle") + " covers Faraday's law. What matters for grounding is how small the result is. Emerson's " + ext("https://s1-auth.emerson.com/documents/automation/technical-note-installation-grounding-of-magmeters-en-77556.pdf", "technical note on magmeter grounding") + " gives the pulsed DC signal as typically on the order of 100 µV per ft/s, or 300 µV per m/s."),
    p("If the liquid floats at a different voltage from the transmitter reference, the electrodes pick up the difference too. Emerson's " + ext("https://d1-live.emerson.com/documents/automation/white-paper-ground-wiring-fault-detection-field-guide-rosemount-en-89370.pdf", "ground and wiring fault field guide") + " says this hurts the signal to noise ratio and the stability of the output."),
    rows([
        ("Flow", "28.3 m³/h in a DN100 meter is about 1 m/s. The " + ext("https://zentacalculator.com/engineering/pipe-flow-velocity/", "pipe flow velocity calculator") + " gives velocity from flow rate and bore."),
        ("Flow signal", "Roughly 300 µV, using Emerson's typical figure."),
        ("Mains noise alarm", "Rosemount's Ground/Wiring Fault diagnostic alarms when 50 or 60 Hz Line Noise exceeds 5 mV."),
        ("Ratio", "5 mV is about 17 times the whole flow signal at 1 m/s. At 0.5 m/s the signal halves."),
    ], "Worked example: DN100 at 1 m/s"),
    h2("methods", "Rings, Electrodes, Protectors and Straps"),
    p("Every grounding part either puts metal in contact with the liquid or bonds that metal to the meter body and earth."),
    INFOGRAPHIC,
    rows([
        ("Grounding rings", "Metal discs between the meter and pipe flanges, gasketed each side. Emerson says they give more contact area and limit the effect of adjacent pipe conductivity, which matters for wafer meters."),
        ("Grounding electrode", "A third electrode built into the sensor. Emerson calls it easier and cheaper to install, especially in exotic materials."),
        ("Lining protectors", "Rings that also shield the liner edge from abrasive media, per ABB."),
        ("Grounding straps", "Conductors from the rings or pipe flanges to the meter ground terminal. ABB specifies copper of at least 2.5 mm², Endress+Hauser at least 6 mm²."),
    ], "The four parts"),
    svg(_diag, "Lined meter in plastic pipe: grounding rings touch the liquid at each flange, straps bond both rings to the meter ground terminal, and the terminal goes to earth", 390),
    p("Rings must resist the liquid as well as the electrodes do; Yokogawa lists stainless steel, Hastelloy, titanium, tantalum and platinum iridium. Endress+Hauser's " + ext("https://bdih-download.endress.com/file/9c7f1fd860569b3d8337183cdd54de12/EA00070DA2_1625-00.pdf", "ground disk installation instructions") + " note that its 2 mm disks add to the installed length and list bolt torques per liner."),
    h2("pipe", "Magnetic Flow Meter Grounding by Pipe Type"),
    p("The Rosemount " + ext("https://d1-live.emerson.com/documents/automation/manual-8700-sensor-en-87932.pdf", "8700 sensor manual") + " sets out magnetic flow meter grounding as a table; the last column adds other manuals."),
    table(["Pipe", "No grounding option", "Rings or protectors", "Grounding electrode", "Other manuals"], [
        ["Conductive, unlined", "Acceptable", "Not required", "Not required", "Endress+Hauser: connect the ground terminal to the pipe."],
        ["Conductive, lined", "Insufficient grounding", "Yes", "Yes", "The liner insulates the pipe wall from the liquid."],
        ["Non conductive (plastic)", "Insufficient grounding", "Yes", "Yes", "ABB: a plate at both ends if stray potential is present."],
    ]),
    p("Emerson narrows the choice further and prefers grounding rings over a grounding electrode when the liquid is below 100 µS/cm, when a wafer sensor sits in lined or plastic pipe, when coating or buildup may form on the bottom of the pipe, and on electrolytic or cathodically protected lines. Earth resistance matters too. Yokogawa's " + ext("https://web-material3.yokogawa.com/1/11172/files/IM01E22A01-01EN.pdf", "ADMAG AXG instruction manual") + " asks for 100 Ω or less (Class D), or 10 Ω or less (Class C) where lightning protection is needed, with ground wire of at least 2 mm²."),
    dyk("Endress+Hauser's minimum conductivity for Promag is 5 µS/cm, but ABB raises it to 20 µS/cm for demineralised water on its ProcessMaster wafer meter. Low conductivity liquids are exactly where Emerson prefers rings to a single grounding electrode."),
    h2("cathodic", "Cathodic Protection and Electrolytic Lines"),
    p("A cathodically protected pipeline carries a deliberate DC potential, which an earthed meter would short out. The Endress+Hauser " + ext("https://portal.endress.com/wa001/dla/5000000/0432/000/03/BA00052DEN_1415.pdf", "Promag 53 operating instructions") + " say to install the device potential free: bond only the two pipe flanges together, with no conductive connection between pipe and meter. Emerson likewise isolates all piping and instruments so that only the anode connects to earth."),
    p("ABB's " + ext("https://library.e.abb.com/public/e9722d94594140e49b902bb7c1920455/OI_FEM630_EN_A%205.2019.pdf", "ProcessMaster wafer FEM630 instructions") + " show insulated grounding plates on both sides of the sensor, insulated flange bolts, and the corrosion protection potential carried around the meter on copper of at least 4 mm². Electrolytic plants can run thousands of amps of DC, says Emerson. Ground rings shunt that current around the liquid in the meter, both rings connect to the sensor case, and a 37 Hz coil drive is recommended."),
    h2("install", "Installation Rules"),
    p("Good grounding still needs a full meter with wetted electrodes and enough straight pipe. Our guide to " + link("/straight-pipe-run-requirements-for-flow-meters", "straight pipe run requirements") + " compares them with other meter types."),
    checklist([
        ("Keep the meter full", "Rosemount prefers vertical installation with upward flow. ABB warns against the highest point of the line and free outflow."),
        ("Keep the electrodes near horizontal", "Rosemount and ABB allow the electrode plane within 45 degrees of horizontal, so bubbles along the top miss the electrodes."),
        ("Give it straight pipe", "KROHNE's " + ext("https://cdn.krohne.com/archive/TD_MID_INSTALL_e_72.pdf", "installation guide") + " asks for 5 DN upstream and 2 DN downstream, measured from the electrode axis. ABB quotes about 3 DN and 2 DN for typical installations."),
        ("Stay off the pump suction", "KROHNE and Endress+Hauser forbid it because of vacuum. Put valves downstream of the meter."),
        ("Vent long downpipes", "On a downpipe longer than 5 m, fit a vent valve or siphon downstream of the meter."),
        ("Keep magnetic fields away", "Yokogawa says to keep the meter away from motors and transformers and to space several meters at least 5D apart."),
    ]),
    h2("troubleshoot", "Troubleshooting a Bad Ground"),
    p("Rosemount's manual says improper grounding will cause erratic operation, but a partly full pipe or a short straight run can look similar, so sort the symptom first."),
    twocol([
        ("Points to grounding", "bi-lightning-charge-fill", [
            "Erratic or noisy reading that does not follow the process",
            "Line Noise above 5 mV on a Rosemount DA1 transmitter",
            "Unstable reading on electrolytic lines",
            "Reading of 0 with flow on a cathodic line (Emerson option F0100)",
        ]),
        ("Points to installation", "bi-droplet-half", [
            "Low or zero reading: pipe not full or air in the line",
            "Bend or valve closer than the straight run rule allows",
            "Liquid below the minimum conductivity, 5 µS/cm on Promag",
            "Empty pipe alarm with the meter at a high point",
        ]),
    ]),
    p("Then check that the transmitter and sensor case are earth grounded, straps reach the rings or protectors, the sensor is full, and shields are stripped back less than 25 mm with separate shielded twisted pairs for coil and signal. Our article on " + link("/blog/flow-meter-incorrect-readings-causes-fixes", "flow meter incorrect readings") + " covers causes beyond grounding. A noisy zero tempts people to raise the cutoff; the " + ext("https://zentacalculator.com/engineering/low-flow-cutoff/", "low flow cutoff calculator") + " shows how much real flow that hides. More background is in these " + ext("https://www.instrumentationblog.in/category/process-instrumentation/flow-measurement/", "flow measurement articles") + "."),
    h2("mistakes", "Common Mistakes to Avoid"),
    mistakes([
        ("Trusting a lined steel pipe to ground the liquid.", "Rosemount's table marks a lined pipe with no grounding option as insufficient grounding."),
        ("Fitting one ring on a line with stray currents.", "ABB calls for a grounding plate at both ends, and Emerson connects both rings to the sensor case."),
        ("Earthing a meter on a cathodically protected line.", "Endress+Hauser requires no conductive connection between pipe and meter; only the pipe flanges are bonded."),
        ("Replacing a meter before checking its ground wire.", "In an Emerson chlor alkali case, a new sensor and transmitter read just as badly on the old corroded ground wires."),
    ]),
    h2("faq", "Frequently Asked Questions"),
    faq([
        ("Do I need grounding rings on a bare metal pipe?", "Usually not. Rosemount lists rings and electrodes as not required on conductive unlined pipe. Bond the meter flanges to the pipe flanges and earth; ABB uses copper of at least 2.5 mm²."),
        ("Grounding electrode or grounding rings?", "An electrode is cheaper and built in. Emerson prefers rings below 100 µS/cm, for wafer meters in lined or plastic pipe, where buildup forms, and on electrolytic or cathodic lines."),
        ("How much straight pipe does a magmeter need?", "KROHNE and Rosemount give 5 diameters upstream and 2 downstream. KROHNE measures them from the electrode axis."),
    ]),
]
