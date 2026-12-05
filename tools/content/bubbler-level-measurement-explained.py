META = {
    "category": "level-measurement-guides",
    "title": "Bubbler Level Measurement Explained: Dip Tubes, Purge Rates and Accuracy",
    "keyword": "bubbler level measurement",
    "subtitle": "How a purge gas dip tube turns hydrostatic head into a pressure reading, purge rates from manufacturers, a worked example, closed tanks, density measurement and the faults that upset it",
    "meta_title": "Bubbler Level Measurement Explained",
    "meta_description": "How bubbler level measurement works: dip tube back pressure, purge rates, worked example, closed tanks, two tube density, accuracy, maintenance and faults.",
    "summary": "How a bubbler uses purge gas and a dip tube to measure level in corrosive, dirty or remote tanks, with purge settings, a worked example and troubleshooting.",
    "card_title": "Bubbler Level Measurement Explained",
    "author": "SWME Technical Staff",
    "published": "2026-12-05",
    "status": "published",
    "sort_order": 14,
    "thumbnail": "thumbnail.webp",
    "infographic": {
        "layout": "steps",
        "title": "How a Bubbler Measures Level",
        "alt": "Infographic in four steps: clean air or nitrogen is supplied, a regulator and rotameter hold a small steady purge, gas bubbles out of the dip tube tip, and the back pressure read by a transmitter equals the liquid head",
        "steps": [
            ["Purge gas", "Clean, dry air or nitrogen at about 10 psi above the maximum pressure."],
            ["Steady flow", "A regulator and rotameter hold a small, constant purge."],
            ["Dip tube", "Gas bubbles slowly out of the tube tip near the tank bottom."],
            ["Back pressure", "The pressure in the tube equals the liquid head above the tip."],
        ],
    },
}

_C = "#0c8599"
_T = "#0a5f6d"


def _t(x, y, s, size=13, w="700", fill=_T, anchor="start"):
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{size}" font-weight="{w}" fill="{fill}">{s}</text>'


_LV = 150   # liquid surface y
_TIP = 360  # dip tube tip y
_G = "#495057"

_diag = (
    '<defs><marker id="bba" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto">'
    '<path d="M0,0 L10,5 L0,10 z" fill="#0c8599"/></marker></defs>'
    # tank (open top)
    + f'<path d="M420,70 L420,390 L700,390 L700,70" fill="none" stroke="{_G}" stroke-width="3"/>'
    + f'<rect x="422" y="{_LV}" width="276" height="{388 - _LV}" fill="#d3f0f4"/>'
    + _t(560, 95, "Open tank", 13, "700", _G, "middle")
    + f'<line x1="422" y1="{_LV}" x2="698" y2="{_LV}" stroke="{_C}" stroke-width="2" stroke-dasharray="7,5"/>'
    # dip tube
    + f'<polyline points="300,40 520,40 520,{_TIP}" fill="none" stroke="{_G}" stroke-width="6"/>'
    + ''.join(f'<circle cx="{520 + dx}" cy="{_TIP - dy}" r="{r}" fill="#fff" stroke="#0c8599" stroke-width="1.5"/>'
              for dx, dy, r in ((4, 10, 5), (-3, 34, 6), (5, 64, 5), (-2, 98, 7), (4, 140, 6), (-1, 180, 5)))
    + _t(540, 300, "Bubbles leave", 12, "700", _T)
    + _t(540, 316, "the tip slowly", 12, "400", _T)
    # dimension h
    + f'<line x1="640" y1="{_LV + 4}" x2="640" y2="{_TIP - 4}" stroke="{_C}" stroke-width="2" marker-end="url(#bba)"/>'
    + f'<line x1="640" y1="{_TIP - 4}" x2="640" y2="{_LV + 4}" stroke="{_C}" stroke-width="2" marker-end="url(#bba)"/>'
    + f'<line x1="525" y1="{_TIP}" x2="660" y2="{_TIP}" stroke="{_C}" stroke-width="1.2" stroke-dasharray="4,3"/>'
    + _t(652, 250, "h", 16, "700", _T)
    + _t(470, 378, "Tip clear of sludge", 11, "400", "#555", "middle")
    # supply train
    + '<rect x="20" y="20" width="90" height="44" rx="8" fill="#fff9db" stroke="#f59f00" stroke-width="2"/>'
    + _t(65, 40, "Air or N₂", 12, "700", "#7a5b00", "middle")
    + _t(65, 56, "supply", 12, "400", "#7a5b00", "middle")
    + f'<line x1="110" y1="40" x2="130" y2="40" stroke="{_G}" stroke-width="4"/>'
    + '<rect x="130" y="22" width="60" height="36" rx="6" fill="#fff" stroke="#495057" stroke-width="2"/>'
    + _t(160, 45, "PRV", 12, "700", _G, "middle")
    + _t(160, 80, "Regulator", 11, "400", "#555", "middle")
    + f'<line x1="190" y1="40" x2="215" y2="40" stroke="{_G}" stroke-width="4"/>'
    + '<path d="M215,22 L245,22 L240,58 L220,58 z" fill="#e8f7f9" stroke="#0c8599" stroke-width="2"/>'
    + '<circle cx="230" cy="44" r="5" fill="#0c8599"/>'
    + _t(230, 80, "Rotameter and", 11, "400", "#555", "middle")
    + _t(230, 94, "needle valve", 11, "400", "#555", "middle")
    + f'<line x1="245" y1="40" x2="300" y2="40" stroke="{_G}" stroke-width="4"/>'
    # tee to transmitter
    + f'<line x1="330" y1="40" x2="330" y2="170" stroke="{_G}" stroke-width="3"/>'
    + '<rect x="270" y="170" width="120" height="70" rx="10" fill="#e8f7f9" stroke="#0c8599" stroke-width="2.5"/>'
    + _t(330, 198, "Pressure", 13, "700", _T, "middle")
    + _t(330, 218, "transmitter", 13, "700", _T, "middle")
    + _t(330, 262, "Reads back pressure", 12, "700", "#343a40", "middle")
    + _t(330, 280, "P = SG × ρ water × g × h", 12, "400", "#343a40", "middle")
    + _t(330, 298, "4 to 20 mA to the DCS", 12, "400", "#343a40", "middle")
)

BODY = [
    takeaways([
        "A slow purge of air or nitrogen down a dip tube settles at a pressure equal to the liquid head above the tube tip.",
        "Only the dip tube touches the liquid, so the transmitter can sit in a clean, accessible spot away from corrosive or dirty fluids.",
        "Manufacturers quote purge rates around 1 to 2 SCFH and a supply about 10 psi above the maximum pressure.",
        "The reading depends on density, so a 5% rise in specific gravity makes the level read about 5% low.",
    ]),
    p("<strong>Bubbler level measurement</strong>, also called purge or dip tube level measurement, pushes a small flow of gas down a tube into the liquid and measures the pressure needed to keep it bubbling out. SWME supplies the " + link("/pressure-transmitters", "pressure transmitters") + " and " + link("/rotameters", "rotameters") + " that make up a bubbler, alongside dedicated " + link("/level-transmitters", "level transmitters") + "."),
    toc([("principle", "How bubbler level measurement works"), ("purge", "Purge rates and supply pressure"), ("example", "Worked example"),
         ("closed", "Closed tanks and density"), ("tube", "Dip tube details"), ("pros", "Advantages and limits"),
         ("apps", "Applications"), ("trouble", "Troubleshooting"), ("mistakes", "Common mistakes"), ("faq", "FAQ")]),
    h2("principle", "How Bubbler Level Measurement Works"),
    p("Yokogawa's " + ext("https://www.yokogawa.com/us/library/resources/application-notes/rotameters-and-bubble-tube-purge-for-level-measurement/", "application note on bubble tube purge") + " describes a slow flow of air or nitrogen down a dip tube that reaches near the bottom of the tank. The back pressure of that gas is a function of the liquid level. The control.com textbook compares it to blowing through a straw: the air pressure must just exceed the water pressure to escape from the end, so the pressure in the tube roughly equals the hydrostatic pressure at the tip."),
    p("ABB puts it as density multiplied by depth, measured from the tube end to the surface. Brooks Instrument writes it the other way round: height of liquid equals pressure at the bottom divided by density. A pressure or DP transmitter on the purge line turns that pressure into a level signal. Our guide to " + link("/how-submersible-level-transmitters-work", "submersible level transmitters") + " uses the same hydrostatic principle with the sensor in the liquid."),
    INFOGRAPHIC,
    svg(_diag, "Bubbler level measurement on an open tank: a regulator and rotameter feed a small purge into the dip tube, and the transmitter on the tee reads the back pressure set by the liquid head h above the tip", 400),
    h2("purge", "Purge Rates and Supply Pressure"),
    p("Yokogawa notes that controlling the exact flow rate is not critical. Typical settings from four sources:"),
    table(["Source", "Purge flow", "Supply pressure"], [
        ["Yokogawa", "Standard 2 SCFH air rotameter range is suitable", "About 10 psi above the maximum line pressure"],
        ["Brooks Instrument", "1.0 SCFH typical for a ¼ in dip tube", "25 psig adequate for levels up to 30 ft"],
        ["Dwyer Omega", "Typically about 500 cm³/min", "At least 10 psi above the maximum total pressure, clean and dry gas"],
        ["control.com", "No more than a few bubbles per second", "Just above the head at the tip"],
    ]),
    p("Flow is set with a needle valve and watched on a rotameter or a sight feed bubbler. A flow regulator, such as a differential pressure regulator, holds the purge constant as level and back pressure change. Yokogawa explains that keeping flow low stops pressure drop in the line and tube from adding to the reading. Our guide on " + link("/how-a-rotameter-works", "how a rotameter works") + " covers the flow indicator."),
    h2("example", "Worked Example"),
    p("Take a transmitter reading 24.5 kPa on a liquid with a specific gravity of 1.25. The level above the tip is h = 24.5 ÷ (1.25 × 9.807) = 2.00 m. The tip sits 0.10 m above the floor, so the level in the tank is 2.10 m. This example comes from a " + ext("https://www.instrumentationblog.in/bubbler-level-measurement-purge/", "step by step bubbler setup guide") + ", which also notes that a 5% rise in SG makes the reading about 5% low."),
    p("The " + ext("https://zentacalculator.com/engineering/hydrostatic-pressure/", "hydrostatic pressure calculator") + " gives the back pressure for a given level and density, which is the figure you range the transmitter to. The " + ext("https://zentacalculator.com/engineering/pressure-to-head/", "pressure to head calculator") + " goes the other way when you check a field reading, and the " + ext("https://www.instrumentationblog.in/hydrostatic-pressure-formula/", "hydrostatic pressure formula") + " explains the units."),
    h2("closed", "Closed Tanks and Density Measurement"),
    p("ABB notes that bubblers are used on vessels at atmospheric pressure. On a pressurised tank, Dwyer Omega uses two sets of dip tubes, with the two back pressures going to a DP gauge or DP transmitter. Without that, the gas space pressurises until bubbling stops, so the low side of the transmitter must connect to the vapour space. Our " + link("/dp-level-measurement-in-closed-tanks", "DP level measurement in closed tanks") + " guide covers the same correction."),
    p("Two tubes at different depths in the same liquid also measure density. A patent on bubbler density measurement states that the pressure difference between the tube ends is proportional to density or specific gravity, but warns that bubble noise can make the readings inaccurate."),
    h2("tube", "Dip Tube Details"),
    rows([
        ("Tip shape", "Small V shaped notches release smaller bubbles and reduce oscillation."),
        ("Oscillation", "control.com puts it at about ¼ in of liquid for a ¼ in tube, about 0.2% of span on a 0 to 10 ft range."),
        ("Bore", "At least 6 mm; crystallising fluids may need a wider tube, heat tracing and a notched tip."),
        ("Tip height", "As low as practical but clear of sludge on the tank floor."),
        ("Purge flow", "Too much flow adds friction in the tube and the level reads falsely high."),
        ("Lines", "Slope pneumatic lines toward the tank."),
    ], "Design points from the sources"),
    h2("pros", "Advantages and Limits"),
    twocol([
        ("Where bubblers do well", "bi-check2-circle", [
            "Only the bubble tube contacts the process fluid",
            "Corrosive liquids, slurries, sewage, sludge and wastewater",
            "Transmitter mounted where access is easy",
        ]),
        ("What to watch", "bi-exclamation-triangle", [
            "Continuous purge gas cost",
            "Accuracy of about ±1 to 2% (Dwyer Omega)",
            "Loss of supply can lose the measurement entirely",
        ]),
    ]),
    p("Yokogawa warns that if the purge stops, liquid can flow back up into the rotameter and transmitter. ABB adds that temperature shifts specific gravity and so reduces accuracy."),
    dyk("The gas in a long bubbler line has weight of its own. In a USGS stream gauging memo, an instrument 100 ft above the orifice with 30 ft of water reads 0.14 ft low on nitrogen and 0.27 ft low on carbon dioxide. Read the " + ext("https://water.usgs.gov/admin/memo/SW/sw91.09.html", "USGS bubble gage memo") + " for the full table."),
    h2("apps", "Applications"),
    p("Spartan Controls lists wastewater, wells, open or vented tanks, slurries and sewage. Other uses include acid and caustic tanks, sumps and nuclear waste tanks. USGS uses bubble gages on rivers, usually with less than about 50 ft of water over the orifice. At sea, Honeywell's CT801 bubbler gauging is used on ballast and service tanks, quoting 0.3% FS accuracy with a 4 to 10 bar air supply on more than 2,000 vessels. For other methods, see these " + ext("https://www.instrumentationblog.in/category/process-instrumentation/level-measurement/", "level measurement articles") + "."),
    h2("trouble", "Troubleshooting a Bubbler"),
    rows([
        ("Reading high and never falling", "A blocked tube; periodic high flow blowback helps clear it."),
        ("Reading drops to zero", "Purge air has been lost."),
        ("Line freezing in cold weather", "Wet air can freeze; supply clean, dry gas."),
        ("Tip fouling", "Compressor oil can coat the tip."),
        ("Solids at the tip", "A purge line on a push button or timer, or high pressure air through a bypass valve, dislodges debris."),
    ], "Symptom and likely cause"),
    p("To commission, zero the transmitter with the tank empty and check it at two known levels."),
    h2("mistakes", "Common Mistakes to Avoid"),
    mistakes([
        ("Setting the purge too high.", "Friction in the tube adds pressure and the level reads high."),
        ("Ranging for the wrong SG.", "Use the specific gravity at operating temperature."),
        ("Using a bubbler on a closed tank with one tube.", "The vapour space pressure must be subtracted."),
    ]),
    h2("faq", "Frequently Asked Questions"),
    faq([
        ("What gas is used for bubbler level measurement?", "Clean, dry air or nitrogen; nitrogen is used on fuels such as gasoline."),
        ("How many bubbles per second should I see?", "control.com advises no more than a few bubbles per second; the exact rate is not critical."),
        ("Why does my bubbler read high?", "A partly blocked tube or excessive purge flow adds pressure to the reading."),
    ]),
]
