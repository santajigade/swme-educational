META = {
    "category": "gas-detection-guides",
    "title": "Electrochemical Gas Sensor Working Principle",
    "keyword": "electrochemical gas sensor",
    "subtitle": "How gas reaches the electrodes, what the working, counter and reference electrodes do, how a potentiostat turns nanoamps into a reading, what real H2S sensor datasheets say, and how temperature, humidity and pressure shift the signal",
    "meta_title": "Electrochemical Gas Sensor Working Principle",
    "meta_description": "How an electrochemical gas sensor works: capillary, three electrodes, potentiostat circuit, nA/ppm output, H2S datasheet figures, cross sensitivity and drift.",
    "summary": "How an electrochemical cell turns toxic gas or oxygen into a current, how the potentiostat circuit reads it, and what H2S datasheets say about output, response time, cross sensitivity and life.",
    "card_title": "Electrochemical Gas Sensors",
    "author": "SWME Technical Staff",
    "published": "2026-12-13",
    "status": "published",
    "sort_order": 19,
    "thumbnail": "thumbnail.webp",
}

_C = "#2b8a3e"
_T = "#1f6a2f"


def _cell():
    o = [arrow_defs(_C)]
    # housing
    o.append('<rect x="60" y="60" width="300" height="270" rx="14" fill="#f8f9fa" stroke="#495057" stroke-width="2"/>')
    # capillary
    o.append('<rect x="200" y="50" width="20" height="24" fill="#fff" stroke="#495057" stroke-width="2"/>')
    o.append('<line x1="210" y1="8" x2="210" y2="46" stroke="#1971c2" stroke-width="3" marker-end="url(#ah)"/>')
    o.append('<text x="222" y="24" font-size="12" font-weight="700" fill="#1971c2">Target gas in</text>')
    o.append('<text x="232" y="66" font-size="12" fill="#343a40">Capillary</text>')
    # layers
    layers = (
        (84, 16, "#e9ecef", "Porous hydrophobic membrane"),
        (100, 14, "#ffd43b", "Working electrode (WE)"),
        (114, 60, "#d3f9d8", "Electrolyte"),
        (174, 14, "#a5d8ff", "Reference electrode (RE)"),
        (188, 60, "#d3f9d8", "Electrolyte"),
        (248, 14, "#ffc9c9", "Counter electrode (CE)"),
    )
    for y, h, col, lab in layers:
        o.append(f'<rect x="76" y="{y}" width="268" height="{h}" fill="{col}" stroke="#868e96" stroke-width="1"/>')
        o.append(f'<text x="210" y="{y + h / 2 + 4:.0f}" text-anchor="middle" font-size="12" font-weight="600" fill="#343a40">{lab}</text>')
    o.append('<text x="210" y="300" text-anchor="middle" font-size="12" fill="#495057">H+ ions move from WE to CE</text>')
    # leads
    for y, lab in ((107, "WE"), (181, "RE"), (255, "CE")):
        o.append(f'<line x1="344" y1="{y}" x2="430" y2="{y}" stroke="#343a40" stroke-width="2"/>')
        o.append(f'<text x="386" y="{y - 6}" text-anchor="middle" font-size="12" font-weight="700" fill="#343a40">{lab}</text>')
    # control amplifier box
    o.append(f'<rect x="430" y="160" width="330" height="110" rx="10" fill="#ecf8ee" stroke="{_C}" stroke-width="2"/>')
    o.append(f'<text x="595" y="186" text-anchor="middle" font-size="13" font-weight="700" fill="{_T}">Control amplifier</text>')
    o.append('<text x="595" y="208" text-anchor="middle" font-size="12" fill="#343a40">Senses RE (no current flows in it)</text>')
    o.append('<text x="595" y="228" text-anchor="middle" font-size="12" fill="#343a40">Drives CE to hold the WE to RE voltage</text>')
    o.append('<text x="595" y="252" text-anchor="middle" font-size="12" fill="#343a40">(0 V, or a set bias such as +300 mV for NO)</text>')
    # transimpedance box
    o.append(f'<rect x="430" y="40" width="330" height="96" rx="10" fill="#ecf8ee" stroke="{_C}" stroke-width="2"/>')
    o.append(f'<text x="595" y="66" text-anchor="middle" font-size="13" font-weight="700" fill="{_T}">Transimpedance amplifier</text>')
    o.append('<text x="595" y="88" text-anchor="middle" font-size="12" fill="#343a40">Takes the WE current</text>')
    o.append('<text x="595" y="110" text-anchor="middle" font-size="12" fill="#343a40">Output voltage = sensor current × R</text>')
    o.append('<text x="595" y="128" text-anchor="middle" font-size="12" fill="#343a40">TI example: 10 ppm CO, 500 nA, 5 mV</text>')
    return "".join(o)


BODY = [
    takeaways([
        "An electrochemical gas sensor is a small fuel cell: the target gas is oxidised or reduced at a working electrode, and the current that flows is proportional to its concentration.",
        "A capillary or diffusion barrier limits how much gas reaches the electrode. That is what makes the output linear and sets the measuring range.",
        "The signal is tiny. TI's example gives about 500 nA for 10 ppm CO, and H2S sensors range from 170 to 875 nA/ppm across the datasheets we read.",
        "Temperature, humidity steps, pressure steps and other gases all move the reading, which is why every datasheet carries a cross sensitivity table.",
    ]),
    p("Most fixed and portable " + link("/gas-detectors", "gas detectors") + " that read toxic gases in ppm, and many that read oxygen, use an <strong>electrochemical gas sensor</strong>. Knowing how the cell works explains its quirks: why it drifts, why a humidity change makes it spike, and why another gas can push the reading down."),
    h2("inside", "From Gas Inlet to Electrode"),
    h3("The diffusion barrier"),
    p("Gas enters through a capillary or porous barrier, then a thin membrane, before it reaches the working electrode. Wikipedia's " + ext("https://en.wikipedia.org/wiki/Electrochemical_gas_sensor", "electrochemical gas sensor article") + " explains that changing this barrier lets the maker tailor the sensor to a concentration range."),
    p("Because the barrier, not the electrode, limits the flow of gas, the output is linearly proportional to concentration. Wikipedia notes that this is why a baseline and one span point are enough for calibration."),
    h3("Three electrodes in an electrolyte"),
    p("TI's " + ext("https://ti.com/lit/pdf/snoa514", "electrochemical sensor application note") + " describes three electrodes stacked parallel and separated by thin layers of electrolyte. Wikipedia says the electrodes are usually precious metal fixed onto a porous hydrophobic membrane, and the electrolyte is most often a mineral acid."),
    p("The working electrode (WE) reacts with the gas. The counter electrode (CE) carries the balancing current, and the reference electrode (RE), placed close to the WE, holds a stable potential with no current flowing through it."),
    svg(_cell(), "A three electrode cell and the two amplifiers of a simple potentiostat, after TI application note AN 1798. Layer thicknesses are not to scale.", 340,
        "Cross section of a three electrode electrochemical gas sensor with capillary, membrane, working, reference and counter electrodes, connected to a control amplifier and a transimpedance amplifier"),
    h2("reaction", "What Happens at the Electrodes"),
    h3("Toxic gases such as CO"),
    p("In TI's carbon monoxide example, the WE oxidises CO to carbon dioxide and releases hydrogen ions and electrons. The ions migrate through the electrolyte to the CE, where oxygen is reduced, and the electrons flow round the external circuit as the signal."),
    h3("Oxygen cells"),
    p("Alphasense's " + ext("https://www.alphasense.com/faqs", "gas sensor FAQ") + " describes the galvanic oxygen cell: oxygen is reduced to hydroxyl ions at the cathode while a lead anode oxidises. It needs no bias and is read across a 10 to 100 Ω load, with 22 or 47 Ω recommended."),
    p("Because the lead is consumed, Alphasense says these cells need replacing after one, two or three years depending on the type. Its lead free oxygen sensors are quoted at 5 years or more but need continuous power. Our " + link("/oxygen-deficiency-monitoring", "oxygen deficiency monitoring guide") + " covers where they are used."),
    h3("The potentiostat"),
    p("A control amplifier holds the WE at a fixed voltage relative to the RE, and a transimpedance amplifier converts the WE current to a voltage. TI's example gives 500 nA for 10 ppm CO, which a 10 kΩ feedback resistor turns into 5 mV."),
    p("Some gases need a bias: Alphasense raises the WE 300 mV above the RE to oxidise NO. Unbiased cells are normally shorted by a FET when power is off, while biased cells must stay powered, usually from a backup battery."),
    h2("datasheet", "Reading an Electrochemical Gas Sensor Datasheet"),
    p("The figures below come from three H2S cells: Alphasense's " + ext("https://pdf.directindustry.com/pdf/alphasense/h2s-a1-hydrogen-sulfide-sensors/16860-48051.html", "H2S A1 sensor catalogue") + ", SGX's " + ext("https://www.mouser.lt/pdfDocs/DS-0642-SGX-H2S-Mini.pdf", "H2S Mini datasheet") + " and the DD Scientific GS+4H2S datasheet."),
    table(["", "Alphasense H2S A1", "SGX H2S Mini", "DD Scientific GS+4H2S"],
          [["Output", "550 to 875 nA/ppm", "170 ±55 nA/ppm", "700 ±250 nA/ppm"],
           ["Range (overload)", "100 ppm (500 ppm)", "0 to 200 ppm (500 ppm)", "0 to 100 ppm (200 ppm)"],
           ["Response T90", "Under 25 s", "Under 20 s", "Under 30 s"],
           ["Output drift", "Under 4% a year", "Under 10% a year", "Under 15% a year"],
           ["Expected life", "Over 24 months to 80% signal", "Over 24 months", "Over 48 months"],
           ["Temperature", "−30 to 50 °C", "−40 to 50 °C", "−30 to 50 °C"],
           ["Humidity, pressure", "15 to 90% RH, 80 to 120 kPa", "15 to 90% RH, 800 to 1200 mbar", "15 to 90% RH, 800 to 1200 mbar"]]),
    h3("Worked example"),
    p("At 10 ppm H2S, the A1 gives 5.5 to 8.75 µA, more than ten times TI's CO signal per ppm. A 10 kΩ feedback resistor would give 55 to 87.5 mV, so each sensor still needs its own span calibration, as our "
      + link("/bump-test-vs-calibration-gas-detectors", "bump test vs calibration guide") + " explains."),
    dyk("Alphasense makes four electrode cells. Alphasense uses the fourth, auxiliary electrode to correct for changes in zero current."),
    h2("errors", "Other Gases, Weather and Pressure"),
    h3("Cross sensitivity"),
    p("Cross sensitivity is stated as a reading for a dose of another gas. The A1 reads under 1.5% of 400 ppm CO, so under 6 ppm H2S equivalent; 10 ppm NO2 can push it down by up to 20%, or 2 ppm, which could hide a real H2S reading."),
    h3("Temperature, humidity and pressure"),
    table(["Condition", "What happens"],
          [["Cold weather", "The A1 gives 78 to 93% of its 20 °C sensitivity at −20 °C, so 10 ppm can read 7.8 to 9.3 ppm unless the detector compensates."],
           ["Humidity step", "Alphasense says humidity transients cause current spikes that decay in about 10 minutes."],
           ["Condensation", "Alphasense recommends keeping the sensor at least 5 °C above the dew point of the sample."],
           ["Pressure step or high flow", "A positive pressure step gives a rapid positive spike, and high flow rates can cause pressure errors and high readings. Very low pressure evaporates the electrolyte."],
           ["New cell", "Alphasense lists 2 hours of stabilisation for a new H2S, CO or SO2 cell, and 12 hours for NO, HCl and NH3."]]),
    p("For where the sensor fits among the alternatives, see our " + link("/types-of-gas-sensors", "types of gas sensors guide") + " and " + link("/h2s-gas-detection-basics", "H2S gas detection basics") + ". The "
      + ext("https://www.instrumentationblog.in/category/process-instrumentation/analytical-measurements/", "analytical measurement articles") + " go deeper into other analyser principles."),
    h2("faq", "Frequently Asked Questions"),
    faq([
        ("Why does my H2S detector read below zero?", "A negative cross sensitive gas such as NO2 or Cl2 reduces the signal. The SGX Mini reads −5 ppm in 20 ppm NO2."),
        ("Can an electrochemical cell detect methane?", "It is not the usual choice. Combustible gases at % LEL are normally read with catalytic or infrared sensors; electrochemical cells cover toxic gases in ppm and oxygen."),
        ("How do exposure alarms use the ppm reading?", "The detector logs the ppm signal and averages it over time. Our " + link("/twa-and-stel-exposure-limits-for-gas-detectors", "TWA and STEL guide") + " shows how it works out the 8 hour and 15 minute averages."),
    ]),
]
