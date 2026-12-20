META = {
    "category": "flow-measurement-guides",
    "title": "Mass vs Volumetric Flow Measurement",
    "keyword": "volumetric flow",
    "subtitle": "What separates mass flow from volumetric flow, which meters read each, why gas volume shifts with pressure and temperature, and how to convert one into the other with worked numbers",
    "meta_title": "Mass vs Volumetric Flow Measurement Explained",
    "meta_description": "Mass vs volumetric flow: which meters measure each, how pressure and temperature change gas volume, actual vs normal m³/h and worked correction examples.",
    "summary": "Mass flow against volumetric flow: which meters read which, why gas volume moves with pressure and temperature, normal vs actual units and two worked examples.",
    "card_title": "Mass vs Volumetric Flow",
    "author": "SWME Technical Staff",
    "published": "2026-12-20",
    "status": "published",
    "sort_order": 23,
    "thumbnail": "thumbnail.webp",
}

_C = "#1971c2"
_TX = "#14508a"


def _cube(x, y, s, d):
    return (f'<path d="M{x},{y} L{x+d},{y-d} L{x+s+d},{y-d} L{x+s},{y} Z" fill="#dbeafa" stroke="{_C}" stroke-width="2"/>'
            f'<path d="M{x+s},{y} L{x+s+d},{y-d} L{x+s+d},{y+s-d} L{x+s},{y+s} Z" fill="#b9d6f5" stroke="{_C}" stroke-width="2"/>'
            f'<rect x="{x}" y="{y}" width="{s}" height="{s}" fill="#eef5fd" stroke="{_C}" stroke-width="2"/>')


_SVG = (
    arrow_defs(_C)
    + _cube(90, 110, 160, 40)
    + _cube(520, 196, 74, 18)
    + f'<text x="170" y="196" text-anchor="middle" font-size="22" font-weight="700" fill="{_TX}">1 m³</text>'
    + f'<text x="557" y="240" text-anchor="middle" font-size="16" font-weight="700" fill="{_TX}">0.1 m³</text>'
    + '<text x="190" y="306" text-anchor="middle" font-size="14" fill="#212529">0 °C and 1.013 bar</text>'
    + '<text x="566" y="306" text-anchor="middle" font-size="14" fill="#212529">0 °C and 10.13 bar</text>'
    + f'<line x1="330" y1="190" x2="480" y2="190" stroke="{_C}" stroke-width="3" marker-end="url(#ah)"/>'
    + f'<text x="405" y="176" text-anchor="middle" font-size="14" font-weight="600" fill="{_TX}">Compress ten times</text>'
    + '<text x="405" y="214" text-anchor="middle" font-size="12" fill="#495057">temperature unchanged</text>'
    + '<rect x="160" y="330" width="480" height="40" rx="10" fill="#fff9db" stroke="#ffe066"/>'
    + '<text x="400" y="356" text-anchor="middle" font-size="15" font-weight="600" fill="#212529">Same mass of gas, one tenth of the volume</text>'
    + '<text x="400" y="40" text-anchor="middle" font-size="16" font-weight="700" fill="#212529">0.1 m³/s at 10.13 bar carries the same mass as 1 m³/s at 1.013 bar</text>'
)

BODY = [
    takeaways([
        "Mass flow counts kilograms per hour; volumetric flow counts cubic metres per hour. They are linked by density: mass flow equals density times volumetric flow.",
        "Magnetic, vortex, turbine and ultrasonic meters respond to velocity, so they give volume. Coriolis and thermal meters measure mass directly.",
        "Gas density moves with pressure, temperature and molecular weight, so a gas volume means little without the conditions it was measured at.",
        "Liquid density changes far less with pressure and temperature than gas density does.",
    ]),
    p("A flow reading in m³/h and one in kg/h can describe the same pipe and still disagree after a change in pressure. Before you pick from our " + link("/flowmeters", "flow meter range") + ", decide whether the process needs <strong>volumetric flow</strong> or mass flow, because the meter and the compensation follow from that."),
    h2("units", "Two Ways to Count What Flows"),
    p("Mass is the amount of matter, in grams, kilograms or tonnes. Volume is the space that matter takes up, in litres or cubic metres. For a fluid the two are linked by density: D = M / V."),
    p("So mass flow is density times volumetric flow, W = ρQ. In one textbook example, 1,000 ft³/min of water at 62.4 lb/ft³ is 62,400 lb per minute, or 1,040 lb/s."),
    p("ABB gives a liquid example in its " + ext("https://library.e.abb.com/public/1dd382e2dc373dbec1257dd20049f040/WP_FLOW_001-EN.pdf", "white paper on mass and volume flow") + ": 1 L/s of vegetable oil is 950 g/s, while 1 L/s of salt solution is 1.1 kg/s. The same volume carries different mass because the densities differ."),
    h2("meters", "Which Meters Read Volumetric Flow and Which Read Mass"),
    table(["Meter", "What it responds to", "Notes from the sources"], [
        ["Magnetic", "Velocity, so volume", "For conductive liquids such as water, acids and slurries"],
        ["Vortex", "Velocity, so volume", "For clean liquids, gases and steam"],
        ["Turbine and ultrasonic", "Velocity, so volume", "AGA 7 and AGA 9 add pressure and temperature data to correct gas volume"],
        ["Orifice and other DP", "Differential pressure, which depends on density and velocity", "Indirect; reads wrong if density moves away from design"],
        ["Multivariable DP", "DP plus pressure and temperature", "Works out density, then mass"],
        ["Coriolis", "Mass, directly", "Also measures density, so it can report volume as Q = W / ρ"],
        ["Thermal", "Mass, from heat carried away", "Used on gases; calibrated for one gas composition"],
    ]),
    p("A " + ext("https://control.com/textbook/continuous-fluid-flow-measurement/true-mass-flowmeters/", "textbook chapter on true mass flowmeters") + " puts it simply: velocity based meters give an output proportional to the speed of the fluid and nothing else. Our guides to " + link("/coriolis-mass-flow-meter-explained", "Coriolis meters") + " and " + link("/thermal-mass-flow-meter-working-principle", "thermal mass meters") + " cover the two direct mass types."),
    h2("gas", "Why Gas Volume Moves With Pressure and Temperature"),
    p("For an ideal gas, density is ρ = (P × MW) / (R × T). Raise the pressure or the molecular weight and density rises; raise the temperature and it falls."),
    svg(_SVG, "Compressing gas tenfold at constant temperature: 1 cubic metre at 1.013 bar becomes 0.1 cubic metre at 10.13 bar, with the same mass.", 390),
    p("ABB's example makes the point: 0.1 m³ at 0 °C and 10.13 bar is the same gas as 1 m³ at 0 °C and 1.013 bar. A meter reading 0.1 m³/s at line pressure and one reading 1 m³/s normal describe the same mass flow."),
    p("Liquids behave differently. An " + ext("https://www.isa.org/web/acom/article/the-flaws-of-flow-meters-part-2", "ISA article on flow meter errors") + " notes that liquid density does not vary significantly with pressure and temperature, while gas density does."),
    h2("normal", "Normal, Standard and Actual Volumetric Flow"),
    p("A gas volume only means something with its reference conditions. ABB uses 0 °C and 1.013 bar for normal conditions and warns that flows can only be compared at identical pressure and temperature. Always check whether a figure is normal, standard or actual."),
    p("The " + ext("https://zentacalculator.com/engineering/gas-flow-correction/", "gas flow correction calculator") + " converts actual flow to normal with QN = QA × (PA / PN) × (TN / TA), using absolute pressure and kelvin. It offers normal at 0 °C and standard at 15 °C or 20 °C, all at 1.01325 bar(a)."),
    h3("Worked example"),
    p("Our arithmetic for 500 m³/h actual at 6 barg and 40 °C: PA is 7.01325 bar(a), so the pressure ratio is 6.92. The temperature ratio is 273.15 / 313.15, or 0.872. The flow at normal conditions is about 3,019 Nm³/h."),
    p("That ignores compressibility, as the ideal gas formula does. Both figures describe the same pipe and differ sixfold, so check which one a datasheet quotes."),
    h2("dp", "What a Pressure Change Does to a DP Gas Meter"),
    p("The ISA article describes a DP meter on ethane fuel gas, set up for 4 bar and 40 °C and reading 1 t/h. The pressure then rises to 5 bar while the furnace still burns 1 t/h, and the meter reads less than 1 t/h."),
    p("Our own estimate, assuming ideal gas and the same temperature: if those are absolute pressures, density rises 25% and the reading falls to √(4 / 5), or 0.894 t/h. Treated as gauge pressures, the error is about 8.7%. The " + ext("https://zentacalculator.com/engineering/dp-flow-square-root/", "DP flow square root calculator") + " shows why the error is the square root of the density ratio."),
    p("ISA's advice is that every flow meter should be corrected for pressure, temperature and molecular weight wherever conditions move away from design. Our guide to " + link("/orifice-plate-flow-measurement-basics", "orifice plate flow measurement") + " covers the DP side."),
    h2("convert", "Converting Volumetric Flow to Mass"),
    p("Where the density is known, mass is one multiplication. The calculator below takes volumetric flow and density and gives mass flow in kg/h, t/h or lb/h."),
    '<div class="my-4"><iframe src="https://zentacalculator.com/embed/engineering/mass-flow-rate/" title="Mass Flow Rate Calculator" width="100%" height="640" loading="lazy" style="border:1px solid #e2e5ee;border-radius:12px;max-width:720px;"></iframe>'
    '<p>' + ext_nf("https://zentacalculator.com/engineering/mass-flow-rate/", "Mass Flow Rate Calculator") + ' by ' + ext_nf("https://zentacalculator.com/", "Zenta Calculator") + '</p></div>',
    p("For gas the density has to come from live pressure and temperature. A compensated system needs extra transmitters and a flow computer, and takes more calibration effort, while a Coriolis or thermal meter avoids that. Our " + link("/flow-transmitters", "flow transmitters") + " page lists the multivariable options."),
    twocol([
        ("Volumetric flow fits", "bi-droplet", [
            "Products bought and sold by volume",
            "Liquids, whose density varies little with pressure and temperature",
            "Monitoring duties and plants built around volume units",
        ]),
        ("Mass flow fits", "bi-speedometer2", [
            "Fuel and other products valued by weight",
            "Steam, where the mass is what matters",
            "Ratio control, blending, reactions and material balance",
            "Custody transfer",
        ]),
    ]),
    p("The lists draw on ABB and a " + ext("https://www.brooksinstrument.com/flow-fundamental-technologies-mass-flow-vs.-volumetric-flow", "mass flow fundamentals page") + ", which notes that volumetric measurement can be simpler for monitoring and legacy standards."),
    h2("faq", "Frequently Asked Questions"),
    faq([
        ("Can a Coriolis meter measure gas?", "Yes, but the textbook notes that Coriolis meters may have difficulty with low density fluids such as gases. Check the sizing at your lowest pressure."),
        ("Is a thermal mass meter fine on a gas mixture?", "Only if the composition stays steady. Thermal meters need the specific heat of the gas known and constant, so a calibration suits one composition of fluid."),
        ("Which reference conditions should I quote with a gas flow?", "Give both pressure and temperature with the unit. Brooks warns that even small differences in reference conditions cause noticeable variation, and the common choices are 0 °C, 15 °C or 20 °C at 1.01325 bar(a)."),
        ("How is steam flow handled?", "ABB's view is that for steam what needs to be known is the mass. Our " + link("/steam-flow-measurement-methods", "steam flow measurement guide") + " compares the meter options."),
        ("Where can I go over the basic flow formulas?", "This " + ext("https://www.instrumentationblog.in/flow-rate-formula/", "flow rate formula guide") + " covers the basic flow rate equations, and our overview of " + link("/types-of-flow-meters", "types of flow meters") + " places each meter in context."),
    ]),
]
