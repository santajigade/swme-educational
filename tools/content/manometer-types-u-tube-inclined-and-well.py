META = {
    "category": "pressure-measurement-guides",
    "title": "Manometer Types: U Tube, Inclined and Well Manometers",
    "keyword": "manometer types",
    "subtitle": "How U tube, inclined and well type manometers turn a liquid column into pressure, the equations behind each, worked examples in SI units, the magnification an incline gives and the reading errors that matter most",
    "meta_title": "Manometer Types: U Tube, Inclined and Well Type",
    "meta_description": "Manometer types compared: U tube, inclined and well type equations, worked examples, incline magnification, fill fluids and the reading errors to avoid.",
    "summary": "The three main manometer types, the equation each uses, worked examples with water, red oil and mercury, how much an incline magnifies a reading and the reading errors to avoid.",
    "card_title": "U Tube, Inclined and Well Manometers",
    "author": "SWME Technical Staff",
    "published": "2026-12-15",
    "status": "published",
    "sort_order": 20,
    "thumbnail": "thumbnail.webp",
}

_C = "#5f3dc4"
_TX = "#3b2a8c"
_F = "#d0bfff"
_SVG = (
    '<defs><marker id="ma" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">'
    '<path d="M0,0 L10,5 L0,10 z" fill="#495057"/></marker></defs>'
    # ---------- U tube
    f'<text x="130" y="30" text-anchor="middle" font-size="15" font-weight="700" fill="{_TX}">U tube</text>'
    '<path d="M 90 60 L 90 270 A 40 40 0 0 0 170 270 L 170 60" fill="none" stroke="#495057" stroke-width="14" stroke-linecap="butt"/>'
    '<path d="M 90 60 L 90 270 A 40 40 0 0 0 170 270 L 170 60" fill="none" stroke="#fff" stroke-width="8"/>'
    f'<path d="M 90 200 L 90 270 A 40 40 0 0 0 170 270 L 170 120" fill="none" stroke="{_F}" stroke-width="8"/>'
    '<text x="90" y="52" text-anchor="middle" font-size="13" fill="#212529">P1</text>'
    '<text x="170" y="52" text-anchor="middle" font-size="13" fill="#212529">P2</text>'
    '<line x1="60" y1="120" x2="200" y2="120" stroke="#868e96" stroke-dasharray="4 4"/>'
    '<line x1="60" y1="200" x2="200" y2="200" stroke="#868e96" stroke-dasharray="4 4"/>'
    '<line x1="215" y1="123" x2="215" y2="197" stroke="#c92a2a" stroke-width="2" marker-start="url(#ma)" marker-end="url(#ma)"/>'
    '<text x="224" y="165" font-size="15" font-weight="700" fill="#c92a2a">h</text>'
    '<text x="130" y="345" text-anchor="middle" font-size="13" fill="#495057">Read both legs</text>'
    '<text x="130" y="363" text-anchor="middle" font-size="13" fill="#495057">ΔP = (ρm − ρf) g h</text>'
    # ---------- Inclined
    f'<text x="400" y="30" text-anchor="middle" font-size="15" font-weight="700" fill="{_TX}">Inclined</text>'
    '<rect x="290" y="210" width="50" height="80" fill="#fff" stroke="#495057" stroke-width="3"/>'
    f'<rect x="293" y="262" width="44" height="25" fill="{_F}"/>'
    '<line x1="337" y1="282" x2="520" y2="162" stroke="#495057" stroke-width="10"/>'
    '<line x1="337" y1="282" x2="520" y2="162" stroke="#fff" stroke-width="5"/>'
    f'<line x1="337" y1="282" x2="452" y2="207" stroke="{_F}" stroke-width="5"/>'
    '<text x="315" y="200" text-anchor="middle" font-size="13" fill="#212529">P1</text>'
    '<text x="530" y="155" font-size="13" fill="#212529">P2</text>'
    '<line x1="293" y1="262" x2="490" y2="262" stroke="#868e96" stroke-dasharray="4 4"/>'
    '<line x1="452" y1="207" x2="490" y2="207" stroke="#868e96" stroke-dasharray="4 4"/>'
    '<path d="M 407 262 A 40 40 0 0 0 400 240" fill="none" stroke="#495057" stroke-width="1.5"/>'
    '<text x="413" y="257" font-size="14" fill="#212529">θ</text>'
    '<line x1="358" y1="249" x2="442" y2="194" stroke="#c92a2a" stroke-width="1.6" marker-start="url(#ma)" marker-end="url(#ma)"/>'
    '<text x="388" y="212" font-size="15" font-weight="700" fill="#c92a2a">L</text>'
    '<line x1="482" y1="210" x2="482" y2="259" stroke="#1971c2" stroke-width="1.6" marker-start="url(#ma)" marker-end="url(#ma)"/>'
    '<text x="490" y="240" font-size="15" font-weight="700" fill="#1971c2">h</text>'
    '<text x="400" y="345" text-anchor="middle" font-size="13" fill="#495057">Read along the tube</text>'
    '<text x="400" y="363" text-anchor="middle" font-size="13" fill="#495057">h = L × sin θ</text>'
    # ---------- Well type
    f'<text x="670" y="30" text-anchor="middle" font-size="15" font-weight="700" fill="{_TX}">Well type</text>'
    '<rect x="590" y="190" width="90" height="100" fill="#fff" stroke="#495057" stroke-width="3"/>'
    f'<rect x="593" y="212" width="84" height="75" fill="{_F}"/>'
    '<line x1="593" y1="200" x2="677" y2="200" stroke="#868e96" stroke-dasharray="4 4"/>'
    '<text x="605" y="182" font-size="13" fill="#212529">P1</text>'
    '<path d="M 677 280 L 735 280 L 735 60" fill="none" stroke="#495057" stroke-width="10"/>'
    '<path d="M 677 280 L 735 280 L 735 60" fill="none" stroke="#fff" stroke-width="5"/>'
    f'<path d="M 677 280 L 735 280 L 735 110" fill="none" stroke="{_F}" stroke-width="5"/>'
    '<text x="735" y="52" text-anchor="middle" font-size="13" fill="#212529">P2</text>'
    '<line x1="700" y1="110" x2="760" y2="110" stroke="#868e96" stroke-dasharray="4 4"/>'
    '<line x1="680" y1="212" x2="768" y2="212" stroke="#868e96" stroke-dasharray="4 4"/>'
    '<line x1="760" y1="113" x2="760" y2="209" stroke="#c92a2a" stroke-width="2" marker-start="url(#ma)" marker-end="url(#ma)"/>'
    '<text x="767" y="160" font-size="15" font-weight="700" fill="#c92a2a">h</text>'
    '<text x="640" y="310" text-anchor="middle" font-size="12" fill="#495057">Zero line</text>'
    '<text x="640" y="324" text-anchor="middle" font-size="12" fill="#495057">drops slightly</text>'
    '<text x="690" y="345" text-anchor="middle" font-size="13" fill="#495057">Read one leg only</text>'
    '<text x="690" y="363" text-anchor="middle" font-size="13" fill="#495057">Scale corrects for well drop</text>'
)

BODY = [
    takeaways([
        "All manometer types balance pressure against a liquid column: ΔP = (ρm − ρf) g h, where ρf is the fluid above the manometer liquid.",
        "Inclining the tube stretches the reading by 1/sin θ. At 10 degrees a 1 mm rise in level becomes 5.76 mm along the tube.",
        "A well type manometer is read on one leg only. With a 6 mm tube and a 60 mm well the uncorrected error is about 2%, which commercial scales build in.",
        "Read a water or oil meniscus at its bottom and a mercury meniscus at its top, at eye level. On an inclined gauge, 1 degree of tilt error at 10 degrees shifts the reading by about 10%.",
    ]),
    p("A manometer reads pressure as the height of a liquid column. The three common <strong>manometer types</strong> differ in how the column is read, not in the physics. For dial or electronic readings of the same pressures, see our " + link("/differential-pressure-gauges", "differential pressure gauges") + "."),
    h2("principle", "One Principle, Three Shapes"),
    svg(_SVG, "The three manometer types. A U tube is read on both legs, an inclined tube is read along its length and converted with sin θ, and a well type is read on its single tube.", 380),
    p("Each one compares two pressures, P1 and P2, through the height difference of a liquid. Moving down through a fluid adds ρ g h of pressure and moving up takes it away, as the " + ext("https://engineering.purdue.edu/~wassgren/teaching/ME30900/NotesAndReading/BarometryAndManometry_Reading.pdf", "Purdue notes on manometry") + " derive step by step."),
    p("The height difference does not depend on tube length or shape, provided the bore is wide enough that capillary effects are negligible. That is why a U tube is treated as a primary standard."),
    h2("utube", "The U Tube Manometer"),
    p("The U tube is filled to zero with both legs vented. Apply pressure and the liquid falls in one leg and rises in the other; the reading is the total difference between the two surfaces."),
    h3("Gas over the manometer liquid"),
    p("With air or gas above the liquid, the gas density is small enough to ignore, so ΔP = ρ g h. A 250 mm water column at 998.8 kg/m³ gives 998.8 × 9.81 × 0.25 = 2,449.6 Pa, or 24.5 mbar."),
    h3("Liquid over the manometer liquid"),
    p("When water sits on top of mercury, the water density must come off: ΔP = (ρm − ρf) g h. For 200 mm of mercury at 13,546 kg/m³ under water at 998 kg/m³, that is 24.62 kPa."),
    p("Leave out the water term and you get 26.58 kPa, about 8% high. The " + ext("https://www.instrumentationblog.in/u-tube-manometer-working-formula/", "U tube manometer formula and reading steps") + " cover the same correction."),
    h2("inclined", "The Inclined Manometer"),
    p("Tilting the measuring leg makes the liquid travel further for the same pressure. The vertical height is h = L × sin θ, where L is the distance read along the tube. Dwyer notes that inclined gauges are often called draft gauges and generally run up to 1 inch of water column for air velocity."),
    table(["Tube angle", "Magnification (1/sin θ)", "Pa per mm along tube, water at 998.2 kg/m³", "Pa per mm, red oil SG 0.826"],
          [["90° (vertical)", "1.00", "9.79", "8.10"],
           ["45°", "1.41", "6.92", "5.73"],
           ["30°", "2.00", "4.90", "4.05"],
           ["20°", "2.92", "3.35", "2.77"],
           ["10°", "5.76", "1.70", "1.41"],
           ["5°", "11.47", "0.85", "0.71"]]),
    p("Our worked example: 120 mm of red oil (827 kg/m³) along a 10° tube is a vertical height of 20.84 mm, so ΔP = 827 × 9.81 × 0.02084 = 169.1 Pa. The " + ext("https://www.dwyeromega.com/en-au/resources/measurement-of-pressure-with-the-manometer", "Dwyer guide to manometer measurement") + " explains why the tube must be straight and uniform for this to hold."),
    h2("well", "The Well Type Manometer"),
    p("One leg of the U is replaced by a large reservoir, so only one column needs reading. Dwyer says the design came about to avoid reading two places at once."),
    p("The well level still drops a little. For a tube of area a and a well of area A, the true height is h = L(sin θ + a/A), with θ = 90° on a vertical tube."),
    h3("How big the correction is"),
    p("With a 6 mm bore and a 60 mm well, a/A = (6/60)² = 0.01. At L = 150 mm on a 30° incline, h = 150 × (0.5 + 0.01) = 76.5 mm instead of 75 mm, a 2% difference."),
    p("Commercial scales are compensated for this well drop, so the figure printed is already corrected. Dwyer quotes about a 10% scale correction for its own precision bored well."),
    h2("compare", "Manometer Types Compared"),
    table(["", "U tube", "Inclined", "Well type"],
          [["What you read", "Two surfaces, add them", "Distance along the tube", "One surface"],
           ["Sensitivity", "1 mm per mm of head", "Up to 11.47 times at 5°", "Close to a U tube when vertical"],
           ["Typical duty", "Reference checks, higher pressures with mercury", "Draft and air velocity up to about 1 inch of water", "Single readings without adding two legs"],
           ["Main error source", "Reading two menisci", "Levelling and angle", "Scale must match the well and fluid"]]),
    p("Work through your own readings below: enter the liquid density, the fluid above it, the reading along the tube and the angle, and the calculator returns the differential pressure in Pa, mbar, psi or inches of water."),
    '<div class="my-4"><iframe src="https://zentacalculator.com/embed/engineering/manometer/" title="Manometer Calculator (U Tube &amp; Inclined Manometer)" width="100%" height="640" loading="lazy" style="border:1px solid #e2e5ee;border-radius:12px;max-width:720px;"></iframe>'
    '<p>' + ext_nf("https://zentacalculator.com/engineering/manometer/", "Manometer Calculator (U Tube &amp; Inclined Manometer)") + ' by ' + ext_nf("https://zentacalculator.com/", "Zenta Calculator") + '</p></div>',
    h2("errors", "Reading Errors That Matter"),
    mistakes([
        ("Wrong side of the meniscus.", "Water and oil curve down in the middle and are read at the bottom of the curve. Mercury bulges up and is read at the top."),
        ("Parallax.", "Read with your eye level with the surface. Looking from above or below can easily add a millimetre."),
        ("Case not level.", "Level the case side to side and front to back before zeroing. On a 10° incline, a 1° error changes the reading by about 10%."),
        ("Bubbles and a drifting zero.", "Clear bubbles from the column, then zero with both legs vented before applying pressure slowly."),
        ("Ignoring temperature.", "A 100 mm water column is 979.5 Pa at 4 °C, 977.7 Pa at 20 °C and 963.0 Pa at 60 °C. Oil scales are marked with the temperature they assume."),
        ("Tubes that are too thin.", "Very small bores add capillary error to the reading."),
    ]),
    p("For converting a column reading to other units, the " + ext("https://zentacalculator.com/engineering/pressure-to-head/", "pressure to head calculator") + " gives the equivalent head of any liquid. Our guide to " + link("/pressure-units-and-conversions", "pressure units and conversions") + " covers inches of water and millimetres of mercury, and " + link("/how-to-calibrate-a-pressure-gauge", "how to calibrate a pressure gauge") + " shows where a manometer fits as a reference."),
    h2("faq", "Frequently Asked Questions"),
    faq([
        ("Why are low pressures still quoted in inches of water?", "Inches of water and inches of mercury came from manometers and stayed in use for draft, filters and ductwork. One inch of water is only about 249 Pa, and Dwyer notes that 1 inch of water velocity pressure corresponds to 4,000 feet per minute."),
        ("Which fill fluid suits a very low draft reading?", "A light oil on an inclined gauge. A few tens of pascals of furnace draft is readable that way, while water and oil suit a few hundred pascals and mercury suits tens of kilopascals."),
        ("Can I measure vacuum with a manometer?", "Yes for rough vacuum, since a manometer reads any pressure difference against its reference. Deeper vacuum needs other gauges, which our " + link("/vacuum-gauge-types-explained", "vacuum gauge types guide") + " compares."),
        ("Do I need a manometer if I already have a digital gauge?", "Not for daily readings. A U tube reads true pressure whatever the tube's internal diameter, so it remains useful for checking " + link("/digital-pressure-gauges", "digital pressure gauges") + " and transmitters at low ranges, with " + link("/test-calibration", "test and calibration equipment") + " for anything higher."),
    ]),
]
