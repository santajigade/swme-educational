META = {
    "category": "temperature-measurement-guides",
    "title": "Thermocouple Cold Junction Compensation Explained, with a Worked Type K Example",
    "keyword": "cold junction compensation",
    "subtitle": "Why a thermocouple only measures a temperature difference, how instruments add the reference junction back, a worked example from the NIST Type K table, the errors that creep in and how to test it",
    "meta_title": "Thermocouple Cold Junction Compensation Explained",
    "meta_description": "Cold junction compensation explained: why thermocouples need it, a worked Type K example, why you add voltages not temperatures, error sources and testing.",
    "summary": "Why every thermocouple reading depends on the temperature at the terminals, how transmitters correct for it in millivolts, and how to keep that correction accurate.",
    "card_title": "Thermocouple Cold Junction Compensation",
    "author": "SWME Technical Staff",
    "published": "2026-12-04",
    "status": "published",
    "sort_order": 13,
    "thumbnail": "thumbnail.webp",
    "infographic": {
        "layout": "levels",
        "title": "Type K emf on the NIST Table (0 °C Reference)",
        "alt": "Infographic showing Type K thermocouple emf values from the NIST table: 20.644 mV at 500 °C, 12.209 mV at 300 °C, 4.096 mV at 100 °C and 1.000 mV at 25 °C, all against a 0 °C reference",
        "top_label": "Hotter",
        "bottom_label": "0 °C",
        "levels": [
            ["500 °C: 20.644 mV", "Hot junction in the worked example below.", 0.94],
            ["300 °C: 12.209 mV", "Table value against a 0 °C reference.", 0.62],
            ["100 °C: 4.096 mV", "Table value against a 0 °C reference.", 0.32],
            ["25 °C: 1.000 mV", "A typical terminal temperature. This is the voltage the instrument adds back.", 0.06],
        ],
    },
}

_C = "#d9480f"
_T = "#a33608"


def _t(x, y, s, size=13, w="700", fill=_T, anchor="middle"):
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{size}" font-weight="{w}" fill="{fill}">{s}</text>'


_diag = (
    '<defs><marker id="cja" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto">'
    '<path d="M0,0 L10,5 L0,10 z" fill="#495057"/></marker></defs>'
    # process zone
    + '<rect x="20" y="70" width="150" height="160" rx="12" fill="#fff1ea" stroke="#d9480f" stroke-width="2" stroke-dasharray="6,4"/>'
    + _t(95, 92, "Process", 13, "700", _T)
    + '<circle cx="110" cy="150" r="8" fill="#d9480f"/>'
    + _t(95, 190, "Hot junction", 13, "700", _T)
    + _t(95, 208, "500 °C", 13, "400", _T)
    # thermocouple wires
    + '<path d="M110,150 L150,140 L420,140" fill="none" stroke="#343a40" stroke-width="3"/>'
    + '<path d="M110,150 L150,160 L420,160" fill="none" stroke="#e67700" stroke-width="3"/>'
    + _t(290, 128, "Thermocouple or extension wire", 12, "600", "#495057")
    + _t(290, 182, "Different alloys up to the terminals", 12, "400", "#495057")
    # isothermal block
    + '<rect x="420" y="100" width="120" height="100" rx="8" fill="#e9ecef" stroke="#495057" stroke-width="2.5"/>'
    + '<circle cx="440" cy="140" r="5" fill="#495057"/><circle cx="440" cy="160" r="5" fill="#495057"/>'
    + '<rect x="490" y="140" width="34" height="20" rx="3" fill="#fff" stroke="#d9480f" stroke-width="2"/>'
    + _t(507, 154, "CJC", 10, "700", _T)
    + _t(480, 92, "Isothermal terminal block", 12, "700", "#343a40")
    + _t(480, 222, "Cold junction, 25 °C", 13, "700", _T)
    + _t(480, 240, "measured by RTD, thermistor or IC", 11, "400", "#495057")
    # copper
    + '<line x1="540" y1="140" x2="620" y2="140" stroke="#b5651d" stroke-width="3"/>'
    + '<line x1="540" y1="160" x2="620" y2="160" stroke="#b5651d" stroke-width="3"/>'
    + _t(580, 128, "Copper", 11, "600", "#b5651d")
    # instrument
    + '<rect x="620" y="110" width="160" height="80" rx="10" fill="#fff" stroke="#d9480f" stroke-width="2.5"/>'
    + _t(700, 140, "Measures", 13, "700", _T)
    + _t(700, 160, "19.644 mV", 15, "700", _T)
    + _t(700, 178, "(difference only)", 11, "400", "#495057")
    # maths
    + '<line x1="700" y1="192" x2="700" y2="280" stroke="#495057" stroke-width="2" marker-end="url(#cja)"/>'
    + '<rect x="120" y="285" width="660" height="80" rx="10" fill="#fff1ea" stroke="#d9480f" stroke-width="2"/>'
    + _t(450, 315, "19.644 mV measured + 1.000 mV for 25 °C = 20.644 mV", 16, "700", _T)
    + _t(450, 343, "NIST Type K table: 20.644 mV = 500 °C. Add voltages, then convert.", 13, "400", "#343a40")
)

BODY = [
    takeaways([
        "A thermocouple measures the temperature difference between its hot junction and the point where it meets copper, the cold junction.",
        "Tables such as the NIST ITS 90 tables assume a 0 °C reference. Cold junction compensation adds back the voltage for the actual terminal temperature.",
        "Always add millivolts and then convert. Adding temperatures gives errors because the emf curve is not linear.",
        "Any error in measuring the cold junction temperature goes straight into the reading, so terminal gradients and drafts matter.",
    ]),
    p("A thermocouple only measures a temperature difference, so every transmitter, input card and meter that reads one has to apply <strong>cold junction compensation</strong> before it can show a real temperature. SWME supplies " + link("/rtd-thermocouples", "RTDs and thermocouples") + " and " + link("/temperature-transmitters", "temperature transmitters") + " with built in compensation."),
    toc([("why", "Why a thermocouple needs a reference"), ("how", "How compensation works"), ("example", "Worked Type K example"),
         ("wrong", "Why you add voltages, not temperatures"), ("sensors", "Cold junction sensors and their accuracy"),
         ("errors", "Where CJC errors come from"), ("test", "Testing and calibration"), ("mistakes", "Common mistakes"), ("faq", "FAQ")]),
    h2("why", "Why a Thermocouple Needs a Reference"),
    p("Seebeck discovered in 1821 that a circuit of two different metals produces a voltage when its junctions sit at different temperatures. Analog Devices calls thermocouples differential temperature measurement devices: the output depends on the difference between the hot junction and the cold junction, where the thermocouple wires meet copper wires or circuit board traces."),
    p("Beamex points out that connecting thermocouple wires to a meter's copper terminals creates two new thermocouples, so the meter really sees three in series. Standard tables are built on a 0 °C reference, which used to be an ice bath. Analog Devices calls ice baths inherently accurate but impractical in most applications, and Beamex says they are not very practical on a process plant floor. Our guide to " + link("/thermocouple-types-explained", "thermocouple types") + " covers the alloys themselves."),
    h2("how", "How Cold Junction Compensation Works"),
    p("Texas Instruments sets out the method in three steps in its " + ext("https://ti.com/lit/sbaa274", "thermocouple measurement application note") + ": measure the cold junction temperature and convert it to the equivalent thermocouple voltage, add that to the measured voltage, then convert the total back to temperature. The reason for working in voltage is that thermocouple voltages are not linear with temperature."),
    INFOGRAPHIC,
    svg(_diag, "Cold junction compensation: the instrument measures only the difference between the hot junction and the terminal block, then adds the voltage for the terminal temperature before converting to temperature", 380),
    h2("example", "Worked Type K Example"),
    p("The NIST " + ext("https://its90.nist.gov/downloadFiles/type_k.tab.txt", "ITS 90 Type K table") + " gives these values, all against a 0 °C reference:"),
    table(["Temperature", "Type K emf"], [
        ["0 °C", "0.000 mV"], ["20 °C", "0.798 mV"], ["25 °C", "1.000 mV"], ["30 °C", "1.203 mV"],
        ["100 °C", "4.096 mV"], ["300 °C", "12.209 mV"], ["500 °C", "20.644 mV"],
    ]),
    p("Suppose the hot junction is at 500 °C and the transmitter terminals are at 25 °C. The thermocouple only produces the difference: 20.644 minus 1.000 = 19.644 mV. The transmitter measures its terminal temperature, looks up 1.000 mV for 25 °C, adds it to get 20.644 mV, and converts that to 500 °C. If the terminals warm to 30 °C, the thermocouple produces 20.644 minus 1.203 = 19.441 mV, the transmitter adds 1.203 mV, and the answer is still 500 °C."),
    p("Without compensation the instrument would treat the terminals as 0 °C. Dwyer Omega's example is a 400 °C process with a 30 °C cold junction assumed to be 0 °C, which would underreport the process temperature by 30 °C."),
    h2("wrong", "Why You Add Voltages, Not Temperatures"),
    p("It is tempting to convert the measured voltage to temperature and then add the terminal temperature. Both TI and Beamex show why that fails:"),
    rows([
        ("TI, Type K", "24.904 mV measured plus 1.000 mV for a 25 °C cold junction is 25.904 mV, about 623.5 °C. Adding temperatures gives 625 °C, a 1.5 °C error."),
        ("Beamex", "19,880 µV plus 928 µV for a 35 °C reference is 20,808 µV, or 605 °C. Converting first gives 581.2 °C plus 35 °C = 616.2 °C, an error of +11.2 °C."),
    ], "Two published examples"),
    p("Beamex's " + ext("https://blog.beamex.com/thermocouple-cold-junction-compensation", "cold junction compensation article") + " sums it up: thermocouple calculations must always be made in voltage."),
    dyk("Sensitivity varies hugely between types. Beamex gives about 74 µV/°C for Type E and about 2 µV/°C for Type B at 200 °C, 37 times less. A 4 µV calibrator error is about 0.05 °C on Type E but about 2 °C on Type B."),
    h2("sensors", "Cold Junction Sensors and Their Accuracy"),
    p("The cold junction temperature is measured with a diode, thermistor, RTD or silicon IC. TI says RTDs potentially have the best accuracy. Analog Devices sums up the trade offs: a platinum RTD is the most accurate but costs more, a thermistor is cheap but nonlinear, and a silicon IC is linear over a narrower range. TI notes that any error in the cold junction measurement adds directly to the thermocouple measurement error."),
    table(["Device", "Published CJC figure"], [
        ["Siemens SITRANS TH300 transmitter", "Error due to internal reference junction under 0.5 °C (0.9 °F)"],
        ["ABB TTH200 transmitter", "Internal Pt1000 (IEC 60751 Class B); its error must be added to the Type K accuracy of ±0.35 °C"],
        ["Analog Devices LT1025 compensator", "0.5 °C"],
        ["Maxim MAX31855 converter", "±2 °C for Type K from minus 200 to +700 °C, with integrated CJC"],
        ["Calibrator with internal CJC (Fluke)", "Adds roughly 0.05 to 0.25 °C of uncertainty"],
    ]),
    p("Older instruments used bridge circuits that simulated a fixed 0 °C reference; Dwyer Omega calls these largely obsolete. Our " + link("/temperature-transmitter-basics", "temperature transmitter basics") + " guide shows where CJC sits inside a modern transmitter."),
    h2("errors", "Where CJC Errors Come From"),
    p("The compensation only works if the CJC sensor is at the same temperature as the terminals. Analog Devices warns that gradients exist across circuit boards wherever power is dissipated, that the cold junction and compensator must be isothermal, and that connection errors of 0.5 to 1 °C are not uncommon. The usual fixes are thermal shrouds and blocks with high thermal capacity."),
    checklist([
        ("Keep heat sources away", "WIKA and NI warn that fans and other nearby heating or cooling sources can put the terminals at a different temperature from the CJC sensor."),
        ("Shield from drafts", "TI notes that air currents affect the block and an enclosure may be necessary."),
        ("Let it settle", "NI advises waiting for gradients to settle after power up or an ambient change."),
        ("Run the right wire to the terminals", "Fluke says never use copper as extension wire. Use matching thermocouple or extension wire all the way to the CJC point."),
        ("Use remote CJC where needed", "When the terminals are far from the converter, put an RTD, thermistor or diode on the connector itself."),
    ]),
    p("Our guide to " + link("/thermocouple-extension-wire-vs-compensating-cable", "extension wire vs compensating cable") + " explains why the cable choice matters, and this " + ext("https://www.instrumentationblog.in/temperature-transmitter-wiring/", "temperature transmitter wiring guide") + " shows the terminal connections."),
    h2("test", "Testing and Calibration"),
    twocol([
        ("Internal CJC on the calibrator", "bi-thermometer-half", [
            "Simpler to set up",
            "Fluke: adds about 0.05 to 0.25 °C of uncertainty",
            "Beamex MC5P compensates over minus 10 to +50 °C",
        ]),
        ("External reference junction", "bi-snow", [
            "Highest accuracy, per Fluke",
            "Almost always used for Type R and S",
            "Needs its own reference junction for each unit under test",
        ]),
    ]),
    p("Fluke's example for a Type K transmitter ranged 0 to 150 °C is to simulate 0 and 150 °C and adjust for 4.00 and 20.00 mA. The error in percent of span is ((I minus 4) / 16 minus T / Tspan) × 100, and the " + ext("https://zentacalculator.com/engineering/calibration-error/", "calibration error calculator") + " does that arithmetic from your as found readings. Beamex warns that the MC5P's Entered reference mode is only worth using if the device under test compensates better than the calibrator's own reference junction module. To check the whole loop with heat rather than simulated millivolts, see our guide to " + link("/how-to-calibrate-a-temperature-sensor-with-a-dry-block-calibrator", "dry block calibration") + ", and SWME's " + link("/test-calibration", "test and calibration equipment") + ". More background is in these " + ext("https://www.instrumentationblog.in/category/process-instrumentation/temperature-measurements/", "temperature measurement articles") + "."),
    h2("mistakes", "Common Mistakes to Avoid"),
    mistakes([
        ("Adding temperatures instead of millivolts.", "The Beamex example shows an 11.2 °C error from doing this."),
        ("Running copper wire from the head to the panel.", "Fluke warns that errors will result; use thermocouple or extension wire of the matching type."),
        ("Mounting a CJC terminal block next to a heat source.", "The terminals and the CJC sensor end up at different temperatures."),
        ("Ignoring the CJC term in the accuracy budget.", "Siemens and ABB both say the reference junction error is added to the sensor input accuracy."),
    ]),
    h2("faq", "Frequently Asked Questions"),
    faq([
        ("What is cold junction compensation in a thermocouple?", "It measures the temperature at the terminals, converts it to the equivalent thermocouple voltage and adds it to the measured voltage, so the result matches tables built on a 0 °C reference."),
        ("Why not just add the terminal temperature to the reading?", "Thermocouple emf is not linear with temperature. Adding temperatures gave a 1.5 °C error in TI's example and 11.2 °C in Beamex's."),
        ("How accurate is cold junction compensation?", "Published figures include under 0.5 °C for the Siemens SITRANS TH300 and 0.5 °C for the LT1025. That error adds to the sensor input accuracy."),
    ]),
]
