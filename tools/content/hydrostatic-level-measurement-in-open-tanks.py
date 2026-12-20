META = {
    "category": "level-measurement-guides",
    "title": "Hydrostatic Level Measurement in Open Tanks",
    "keyword": "hydrostatic level measurement",
    "subtitle": "How liquid head becomes a level reading, why the low side is vented, where the transmitter can sit, how to set LRV and URV, and what density changes do to the result",
    "meta_title": "Hydrostatic Level Measurement in Open Tanks",
    "meta_description": "Hydrostatic level measurement in open tanks: P = ρgh, venting, mounting below or above the tap, LRV and URV worked examples, density errors and seals.",
    "summary": "Hydrostatic level in open and vented tanks: the formula, venting, transmitter position, worked LRV and URV calculations, density errors and when to use seals.",
    "card_title": "Hydrostatic Level in Open Tanks",
    "author": "SWME Technical Staff",
    "published": "2026-12-20",
    "status": "published",
    "sort_order": 24,
    "thumbnail": "thumbnail.webp",
}

_C = "#0c8599"
_TX = "#0a5f6d"

_SVG = (
    arrow_defs(_C)
    # open tank
    + '<path d="M80,40 L80,300 L330,300 L330,40" fill="none" stroke="#495057" stroke-width="4"/>'
    + '<rect x="82" y="110" width="246" height="188" fill="#d3f0f4"/>'
    + '<line x1="82" y1="110" x2="328" y2="110" stroke="#0a5f6d" stroke-width="2"/>'
    + '<text x="205" y="64" text-anchor="middle" font-size="13" fill="#495057">Open to atmosphere</text>'
    # tap nozzle near bottom
    + '<rect x="40" y="272" width="40" height="12" fill="#adb5bd" stroke="#495057"/>'
    + '<line x1="46" y1="284" x2="46" y2="360" stroke="#495057" stroke-width="4"/>'
    # transmitter below tap
    + '<rect x="22" y="360" width="56" height="34" rx="5" fill="#e9ecef" stroke="#495057" stroke-width="2"/>'
    + '<text x="50" y="382" text-anchor="middle" font-size="12" font-weight="700" fill="#212529">PT</text>'
    + '<text x="130" y="376" font-size="12" fill="#212529">HP: liquid leg</text>'
    + '<text x="130" y="392" font-size="12" fill="#212529">LP: vented</text>'
    # dimension H
    + f'<line x1="300" y1="276" x2="300" y2="116" stroke="{_C}" stroke-width="2" marker-end="url(#ah)"/>'
    + f'<line x1="300" y1="116" x2="300" y2="276" stroke="{_C}" stroke-width="2" marker-end="url(#ah)"/>'
    + f'<text x="290" y="200" text-anchor="end" font-size="14" font-weight="700" fill="{_TX}">H, level</text>'
    + '<line x1="84" y1="278" x2="320" y2="278" stroke="#868e96" stroke-dasharray="4 3"/>'
    + '<text x="250" y="294" text-anchor="middle" font-size="11" fill="#495057">tap centreline, level zero</text>'
    # dimension d
    + f'<line x1="100" y1="282" x2="100" y2="356" stroke="#d9480f" stroke-width="2" marker-end="url(#ah)"/>'
    + '<line x1="78" y1="360" x2="110" y2="360" stroke="#d9480f" stroke-width="2"/>'
    + '<text x="108" y="326" font-size="14" font-weight="700" fill="#d9480f">d</text>'
    # right panel
    + '<rect x="400" y="40" width="380" height="350" rx="12" fill="#e8f7f9" stroke="#0c8599"/>'
    + f'<text x="590" y="70" text-anchor="middle" font-size="15" font-weight="700" fill="{_TX}">Setting the range (SG of liquid in the leg)</text>'
    + '<text x="420" y="110" font-size="14" font-weight="700" fill="#212529">Transmitter at the tap</text>'
    + '<text x="420" y="130" font-size="13" fill="#212529">4 mA = 0</text>'
    + '<text x="420" y="148" font-size="13" fill="#212529">20 mA = SG × H</text>'
    + '<text x="420" y="190" font-size="14" font-weight="700" fill="#d9480f">Below the tap (suppressed zero)</text>'
    + '<text x="420" y="210" font-size="13" fill="#212529">4 mA = SG × d</text>'
    + '<text x="420" y="228" font-size="13" fill="#212529">20 mA = SG × H + SG × d</text>'
    + '<text x="420" y="270" font-size="14" font-weight="700" fill="#212529">Above the tap, with a seal (elevated zero)</text>'
    + '<text x="420" y="290" font-size="13" fill="#212529">4 mA = minus SGf × d</text>'
    + '<text x="420" y="308" font-size="13" fill="#212529">20 mA = SG × H minus SGf × d</text>'
    + '<text x="420" y="350" font-size="12" fill="#495057">Results in inches or metres of water column;</text>'
    + '<text x="420" y="368" font-size="12" fill="#495057">SGf is the specific gravity of the seal fill.</text>'
)

BODY = [
    takeaways([
        "Hydrostatic level measurement turns liquid head into level with P = ρgh; the tank shape does not change the reading.",
        "On an open tank the low side of a DP transmitter is vented, so changes in barometric pressure cancel.",
        "Mounting the transmitter below the tap adds a fixed head that is removed with zero suppression; mounting above needs a seal.",
        "A wrong density gives a proportional error: a liquid 5% lighter than the calibration value reads about 5% low.",
    ]),
    p("On an open or vented tank, a pressure reading near the bottom tells you how full it is. <strong>Hydrostatic level measurement</strong> with one of our " + link("/level-transmitters", "level transmitters") + " needs only one tap, one transmitter and the density of the liquid."),
    h2("formula", "The Hydrostatic Level Measurement Formula"),
    p("Pressure at the tap is P = ρ × g × h: density in kg/m³, g as 9.81 m/s² and height in metres gives pascals. For water, 1 m of level is about 9.81 kPa."),
    p("The sensor only sees the liquid column directly above it, so the vessel shape does not matter. Shape only matters when you turn level into volume."),
    p("Two conversions help on site: 10 m of water is about 1 bar or 14.5 psi, and 1 psi is 27.68 inches of water. More on the formula is in this " + ext("https://www.instrumentationblog.in/hydrostatic-pressure-formula/", "hydrostatic pressure formula guide") + ". The calculator below gives the pressure for a level and density, or the level for a pressure."),
    '<div class="my-4"><iframe src="https://zentacalculator.com/embed/engineering/hydrostatic-pressure/" title="Hydrostatic Pressure &amp; Tank Level Calculator" width="100%" height="640" loading="lazy" style="border:1px solid #e2e5ee;border-radius:12px;max-width:720px;"></iframe>'
    '<p>' + ext_nf("https://zentacalculator.com/engineering/hydrostatic-pressure/", "Hydrostatic Pressure &amp; Tank Level Calculator") + ' by ' + ext_nf("https://zentacalculator.com/", "Zenta Calculator") + '</p></div>',
    h2("vent", "Venting the Reference Side"),
    p("For hydrostatic level measurement on an open tank, the high pressure side of a " + link("/differential-pressure-transmitters", "DP transmitter") + " goes to the tap and the low side is vented to atmosphere. Barometric changes then reach both sides and cancel."),
    p("A gauge pressure transmitter does the same job. On a submersible probe the reference comes through a vent tube inside the cable, covered in our guide to " + link("/how-submersible-level-transmitters-work", "submersible level transmitters") + "."),
    h2("position", "Where the Transmitter Sits"),
    svg(_SVG, "Open tank with a transmitter mounted a distance d below the level tap, and the range formulas for a transmitter at, below and above the tap.", 410),
    rows([
        ("At the tap", "The preferred position. Zero level gives zero pressure, so the range starts at 0."),
        ("Below the tap", "The liquid in the leg adds a fixed head at zero level. That offset can be removed with zero suppression."),
        ("Above the tap", "Not advisable without a seal: bubbles collect and the reading becomes unstable when the level drops below the transmitter. With a seal and capillary the offset is negative, an elevated zero."),
    ]),
    p("Above the tap there is a hard limit. Emerson states that the height times the SG of the seal fill must stay below one atmosphere, which is 33.9 ft of water. With a fill of SG 0.934 that is about 36 ft."),
    h2("range", "Setting LRV and URV: Three Worked Examples"),
    p("The first two rows come from an " + ext("https://s1-live.emerson.com/documents/automation/technical-data-sheet-level-measurement-pressure-rosemount-en-74346.pdf", "Emerson level measurement data sheet") + ": process SG 0.9, seal fill SG 0.934, level 0 to 60 inches. The third is our own metric example."),
    table(["Case", "LRV (4 mA)", "URV (20 mA)", "Span"], [
        ["Below the tap, d = 20 in", "18.7 inH2O", "72.7 inH2O", "54 inH2O"],
        ["Above the tap with seal, d = 100 in", "minus 93.4 inH2O", "minus 39.4 inH2O", "54 inH2O"],
        ["Water, 0 to 4 m, transmitter 0.5 m below the tap", "4.905 kPa", "44.145 kPa", "39.24 kPa"],
    ]),
    p("The span stays the same in every case; only the zero moves. Worked wet leg and dry leg cases are in this " + ext("https://www.instrumentationblog.in/dp-transmitter-level-measurement/", "DP transmitter level measurement tutorial") + "."),
    h3("Working backwards from the current"),
    p("A forum example takes a 0 to 200 kPa transmitter reading 13.57 mA, mounted 10 cm below the tank bottom, on a liquid of SG 1.26. The pressure is 119.6 kPa, which is 967.75 cm of that liquid, so the level is 957.75 cm. The " + ext("https://zentacalculator.com/engineering/4-20ma-scaling/", "4 to 20 mA scaling calculator") + " does the current to pressure step."),
    h2("density", "When the Density Changes"),
    p("In hydrostatic level measurement the transmitter measures pressure, not level. If you calibrated it for one density and the liquid changes, the indicated level equals true level times actual density divided by calibration density."),
    p("Our arithmetic on the forum tank: calibrated for SG 1.26, the same 957.75 cm of a liquid at SG 1.20 would show about 912 cm, roughly 4.8% low. WIKA notes that a rise in temperature lowers SG, and recommends compensating for both temperature and composition."),
    dyk("Accuracy in hydrostatic level measurement translates directly into millimetres. In WIKA's figures, 0.5% accuracy means up to 5 mm per metre of level, and 0.1% means up to 1 mm per metre."),
    h2("seals", "Seals, Wet Legs and Small Spans"),
    p("For sludges, viscous liquids or solids that could plug the impulse line, Emerson prefers " + link("/diaphragm-seals", "remote seals") + " to wet legs. Seals do not plug or freeze, and there is no leg to refill."),
    mistakes([
        ("Long capillaries:", "Capillaries expand and contract with ambient temperature and slow the response. Keep them short and choose a fill with low thermal expansion."),
        ("Small seal diaphragms:", "Small diameters are more sensitive to temperature; larger diaphragms reduce the error."),
        ("Very small spans:", "Small spans can be hard to measure once seals are added. Check the span against the seal maker's limits."),
    ]),
    p("For a closed or pressurised vessel the vapour pressure has to come off too; see " + link("/dp-level-measurement-in-closed-tanks", "DP level measurement in closed tanks") + "."),
    h2("faq", "Frequently Asked Questions"),
    faq([
        ("Does weather affect a vented transmitter?", "Barometric pressure does not, because it acts on both sides. Humidity can: moisture in the vent tube of a gauge sensor causes trouble, so protect it with a desiccant filter, especially where temperatures swing widely."),
        ("How do I turn the level into volume?", "Use the tank geometry. The " + ext("https://zentacalculator.com/engineering/vertical-tank-volume/", "vertical tank volume calculator") + " handles upright cylinders."),
        ("Is a bubbler an alternative?", "It is another way to read liquid head. Our " + link("/bubbler-level-measurement-explained", "bubbler level guide") + " covers how it works and where it fits."),
    ]),
]
