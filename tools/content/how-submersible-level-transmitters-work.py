META = {
    "category": "level-measurement-guides",
    "title": "How Submersible Level Transmitters Work: Principle, Venting and Installation",
    "keyword": "submersible level transmitter",
    "subtitle": "Hydrostatic pressure, the vent tube in the cable, density effects, typical specifications, mounting in wells and wet wells, and the faults that cause drift",
    "meta_title": "How Submersible Level Transmitters Work",
    "meta_description": "How a submersible level transmitter measures hydrostatic pressure, why the vent tube matters, density errors, specifications, installation and troubleshooting.",
    "summary": "How a hydrostatic probe hung in a tank, well or wet well turns the pressure of the liquid above it into a level signal, and how to install it so it stays accurate.",
    "card_title": "How Submersible Level Transmitters Work",
    "author": "SWME Technical Staff",
    "published": "2026-12-01",
    "status": "published",
    "sort_order": 11,
    "thumbnail": "thumbnail.webp",
    "infographic": {
        "layout": "flow",
        "title": "From Liquid Column to 4 to 20 mA",
        "alt": "Infographic showing how a submersible level transmitter works: liquid column, hydrostatic pressure on the diaphragm, vent tube reference, and the 4 to 20 mA level signal",
        "steps": [
            ["Liquid column", "Only the height of liquid above the probe counts. Tank shape does not."],
            ["Pressure", "The diaphragm sees p = ρ × g × h. 10 m of water is about 1 bar."],
            ["Vent tube", "Air pressure reaches the back of the cell through the cable, so the reading is gauge."],
            ["Signal", "The electronics send 4 to 20 mA in proportion to level."],
        ],
    },
}

_C = "#0c8599"
_T = "#0a5f6d"


def _t(x, y, s, size=13, w="700", fill=_T, anchor="start"):
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{size}" font-weight="{w}" fill="{fill}">{s}</text>'


_diag = (
    '<defs><marker id="sl" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">'
    '<path d="M0,0 L10,5 L0,10 z" fill="#495057"/></marker></defs>'
    # well / tank
    '<path d="M170,70 L170,390 L430,390 L430,70" fill="none" stroke="#495057" stroke-width="4"/>'
    + '<rect x="172" y="170" width="256" height="218" fill="#d3f0f4"/>'
    + '<line x1="172" y1="170" x2="428" y2="170" stroke="#0c8599" stroke-width="2.5"/>'
    + _t(350, 162, "Liquid surface", 12, "700", _T, "middle")
    # junction box
    + '<rect x="250" y="20" width="110" height="46" rx="6" fill="#f8f9fa" stroke="#495057" stroke-width="2.5"/>'
    + _t(305, 39, "Junction box", 12, "700", "#495057", "middle")
    + _t(305, 56, "vent filter", 11, "400", "#555", "middle")
    # cable
    + '<line x1="290" y1="66" x2="290" y2="330" stroke="#343a40" stroke-width="5"/>'
    + '<line x1="290" y1="66" x2="290" y2="330" stroke="#ffd43b" stroke-width="1.5" stroke-dasharray="6,5"/>'
    # clamp
    + '<rect x="276" y="80" width="28" height="12" fill="#868e96"/>'
    + _t(312, 91, "Strain relief clamp", 11, "400", "#555")
    # probe
    + '<rect x="276" y="330" width="28" height="48" rx="5" fill="#fff" stroke="#0c8599" stroke-width="2.5"/>'
    + '<line x1="278" y1="378" x2="302" y2="378" stroke="#0c8599" stroke-width="4"/>'
    + _t(312, 360, "Probe", 12, "700", _T)
    # height arrow
    + '<line x1="215" y1="176" x2="215" y2="372" stroke="#495057" stroke-width="1.8" marker-start="url(#sl)" marker-end="url(#sl)"/>'
    + _t(205, 278, "h", 16, "700", "#495057", "end")
    + '<line x1="200" y1="378" x2="276" y2="378" stroke="#868e96" stroke-dasharray="3,3"/>'
    # labels right
    + _t(470, 110, "Vent tube inside the cable", 13, "700", _T)
    + _t(470, 128, "carries air pressure to the back", 12, "400", "#555")
    + _t(470, 144, "of the measuring cell", 12, "400", "#555")
    + _t(470, 200, "Air pressure acts on the surface", 13, "700", _T)
    + _t(470, 218, "and on the back of the cell, so", 12, "400", "#555")
    + _t(470, 234, "it cancels out", 12, "400", "#555")
    + _t(470, 290, "Diaphragm at the bottom", 13, "700", _T)
    + _t(470, 308, "p = ρ × g × h", 13, "700", "#495057")
    + _t(470, 326, "zero is the probe position,", 12, "400", "#555")
    + _t(470, 342, "not the tank floor", 12, "400", "#555")
    + '<line x1="295" y1="110" x2="462" y2="110" stroke="#ced4da"/>'
    + '<line x1="305" y1="345" x2="462" y2="300" stroke="#ced4da"/>'
)

_embed = (
    '<div class="my-4"><iframe src="https://zentacalculator.com/embed/engineering/hydrostatic-pressure/" '
    'title="Hydrostatic Pressure &amp; Tank Level Calculator" width="100%" height="640" loading="lazy" '
    'style="border:1px solid #e2e5ee;border-radius:12px;max-width:720px;"></iframe>'
    '<p>' + ext_nf("https://zentacalculator.com/engineering/hydrostatic-pressure/", "Hydrostatic Pressure &amp; Tank Level Calculator")
    + ' by ' + ext_nf("https://zentacalculator.com/", "Zenta Calculator") + '</p></div>'
)

BODY = [
    takeaways([
        "A submersible level transmitter measures the pressure of the liquid above it, so level is h = p / (ρ × g) and tank shape does not matter.",
        "The vent tube in the cable cancels air pressure. On a sealed sensor a 1 psi barometric change reads as more than 2 ft of level.",
        "Density matters: in diesel at 845 kg/m³, a probe ranged for water reads about 15% low.",
        "Most field drift comes from moisture in the vent tube, sludge on the diaphragm or a cable left to carry the probe's weight.",
    ]),
    p("A <strong>submersible level transmitter</strong> is a pressure sensor built into a sealed probe that hangs on its cable at the bottom of a tank, well or wet well. It reads the weight of the liquid above it and sends that as a 4 to 20 mA level signal. SWME supplies hydrostatic probes alongside our other " + link("/level-transmitters", "level transmitters") + " for water, wastewater and oil and gas sites in the UAE."),
    toc([("principle", "The hydrostatic principle"), ("how", "How a submersible level transmitter works"), ("vent", "The vent tube"),
         ("density", "Density and a worked example"), ("specs", "Typical specifications"), ("install", "Installation"),
         ("trouble", "Troubleshooting drift"), ("mistakes", "Common mistakes"), ("faq", "FAQ")]),
    h2("principle", "The Hydrostatic Principle"),
    p("The pressure at any depth in a liquid depends only on the height of liquid above that point, its density and gravity: p = ρ × g × h. WIKA's " + ext("https://microsites.wika.com/ms_hl_knowledge_how_to_do_en_co.WIKA", "hydrostatic level measurement guide") + " turns this round to h = p / (ρ × g) and points out that the probe measures only the liquid column vertically above it, so a vertical, horizontal or irregular tank makes no difference. 10 m of water gives about 1,000 mbar (1 bar), or 14.5 psi."),
    p("A " + link("/dp-level-measurement-in-closed-tanks", "DP level transmitter on a closed tank") + " uses the same physics from a tapping in the wall. For more on the formula, see these " + ext("https://www.instrumentationblog.in/hydrostatic-pressure-formula/", "hydrostatic pressure formula examples") + "."),
    h2("how", "How a Submersible Level Transmitter Works"),
    p("The probe has a stainless steel or ceramic diaphragm at its lower end. Liquid pressure deflects the diaphragm and the electronics in the probe turn the deflection into a loop current."),
    INFOGRAPHIC,
    svg(_diag, "Submersible level transmitter in a well: the probe hangs on its vented cable from a strain relief clamp, and the vent tube ends in a junction box with a filter", 410),
    p("With a 0 to 10 m range on a 4 to 20 mA output, each metre is worth 1.6 mA, so 5 m of water gives 12 mA. The " + ext("https://zentacalculator.com/engineering/4-20ma-scaling/", "4 to 20 mA scaling calculator") + " converts any loop current into level for your own range."),
    h2("vent", "The Vent Tube and Why It Matters"),
    p("A thin tube runs the length of the cable and connects the back of the measuring cell to the atmosphere. Air pressure then acts on both the liquid surface and the back of the cell, so it cancels and the probe reads gauge pressure. APG explains in its note on " + ext("https://apgsensors.com/submersible-pressure-transducer-and-vent-tubes", "submersible vent tubes") + " that a sealed reference instead moves with ambient pressure as the weather and elevation change, and a 1 psi barometric change reads as more than 2 ft of level."),
    p("Small spans suffer most. A trade article on " + ext("https://www.waterworld.com/home/article/16192126/water-level-sensing-using-the-hydrostatic-method", "level sensing with the hydrostatic method") + " says an unvented sensor on a 10 ft full scale sees an error greater than 1% from a barometric change of only 0.1 inches of mercury. A second article from the same magazine notes that sealed gauge sensors are used only at about 100 psi or more."),
    p("The open end of the tube has to stay dry. APG lists " + ext("https://apgsensors.com/3-ways-to-keep-your-submersibles-vent-tube-dry", "three ways to protect the vent") + ":"),
    rows([
        ("Bellows", "Seals the tube, but may not follow true atmospheric pressure and can add error. Not suited where 0.1% accuracy or better is needed."),
        ("Desiccant cartridge", "Dries the air entering the tube. It turns from blue to pink when spent and needs replacing every few months or so, depending on climate."),
        ("Hydrophobic vent cap", "Needs no replacement, but does not remove moisture already in the tube. Mount it facing down and raised."),
    ], "Vent protection options"),
    h2("density", "Density and a Worked Example"),
    p("The level reading is only right for the density the transmitter was ranged for. The " + ext("https://control.com/textbook/continuous-level-measurement/hydrostatic-pressure/", "hydrostatic level chapter of a control textbook") + " gives the example of an oil with a specific gravity of 0.641, which produces only 64.1% of the pressure of the same height of water. WIKA adds that density falls as temperature rises and suggests compensating with a Pt100."),
    p("For example, take a diesel tank. EN 590 diesel has a density of 820 to 845 kg/m³ at 15 °C. With 4 m of diesel at 845 kg/m³ above the probe, the pressure is 845 × 9.80665 × 4 = 33,147 Pa, or about 331 mbar. A probe ranged for water would turn that into 33,147 / (1,000 × 9.80665) = 3.38 m, which is 0.62 m low. Ranging the transmitter for the actual density removes the error. In addition, WIKA suggests a second probe a known distance above the first for liquids such as brine or wastewater whose density changes."),
    p("The calculator below works out pressure, level or density from the other two, so you can range a probe for a liquid other than water."),
    _embed,
    dyk("WIKA notes that an accuracy of better than 0.5% means an error of no more than 5 mm per metre of level."),
    h2("specs", "Typical Specifications"),
        table(["Item", "WIKA LH 10", "Endress+Hauser Waterpilot FMX21", "VEGAWELL 52"], [
        ["Range", "0 to 0.1 bar up to 0 to 25 bar", "100 mbar to 20 bar (up to 200 m H2O)", "Up to 0 to 60 bar"],
        ["Accuracy", "0.25% of span or better", "0.2% (0.1% option)", "0.1%"],
        ["Output", "4 to 20 mA, two wire", "4 to 20 mA, HART option", "4 to 20 mA / HART"],
        ["Wetted materials", "316L, Hastelloy option", "316L, ceramic", "316L, Duplex, titanium, FEP, PE"],
        ["Cable", "PUR, FEP option", "PE, PUR or FEP", "Up to 1,000 m"],
        ["Ingress, surge, versions", "IP68 to 300 m water column, 1.5 J lightning option", "Separate probe versions for fresh water, wastewater and saltwater", "IP68, built in overvoltage protection"],
    ]),
    p("Sources: the " + ext("https://core.instrumart.com/assets/LH-10-datasheet.pdf", "WIKA LH 10 data sheet") + ", the " + ext("https://www.mesc.endress.com/en/field-instruments-overview/pressure/Hydrostatic-level-Waterpilot-FMX21", "Waterpilot FMX21 product page") + " and the " + ext("https://www.vega.com/products/product-catalog/level/hydrostatic/vegawell-52", "VEGAWELL 52 product page") + "."),
    h2("install", "Installation"),
    p("WIKA's note on " + ext("https://blog.wika.com/en/knowhow/fixing-submersible-pressure-sensors-with-cable-strain-relief-clamps/", "fixing probes with strain relief clamps") + " explains that sediment can clog the pressure port, so the probe should hang a set distance above the bottom, with the clamp gripping harder as the load increases. A trade article with " + ext("https://www.waterworld.com/drinking-water-treatment/infrastructure-funding/article/16191644/tips-to-enhance-reliability-of-submersible-transducers", "tips for reliable submersible transducers") + " suggests a 2 to 3 inch perforated stilling well, no cable bend tighter than a 1 inch radius, and 316 stainless steel, titanium or Hastelloy for corrosive liquids."),
    p("For sewage lift stations, an article on " + ext("https://www.pumpsandsystems.com/sewage-lift-stations-reducing-maintenance-costs-level-transmitters", "level transmitters in lift stations") + " recommends an open face ceramic element to avoid clogging, hanging the sensor a few inches off the floor with sink weights, and a Kevlar strain relief rated at a 200 lb breaking force so the probe can be pulled out when it is buried in sludge. It adds that ultrasonic and radar can cost too much for a simple lift station; our " + link("/radar-vs-ultrasonic-level-measurement", "radar vs ultrasonic guide") + " compares the two."),
    h2("trouble", "Troubleshooting Drift"),
    p("SensorsONE explains in its article on " + ext("https://www.sensorsone.com/how-to-reduce-submersible-pressure-sensor-failures-caused-by-moisture-ingress/", "moisture ingress in submersible sensors") + " that condensation forms because the cable end and the submerged probe sit at different temperatures. Water trapped in the vent tube then adds a liquid head offset, and low ranges are the most sensitive. Keep enough desiccant in the termination enclosure."),
    checklist([
        ("Slow drift over days", "Look for moisture in the vent tube. Replace the desiccant or dry the tube, and check the tube is not blocked or kinked."),
        ("Reading high and steady", "Check whether the probe is resting in sediment or the diaphragm is coated with sludge, algae or scale."),
        ("Reading wrong by a fixed ratio", "Check the density the transmitter was ranged for against the actual liquid."),
        ("Failures after storms", "Fit surge protection where the cable is exposed to lightning."),
    ]),
    p("Our article on " + link("/blog/level-transmitter-calibration-mistakes", "level transmitter calibration mistakes") + " covers ranging errors in more depth, and there are more " + ext("https://www.instrumentationblog.in/category/process-instrumentation/level-measurement/", "level measurement articles") + " for further reading."),
    h2("mistakes", "Common Mistakes to Avoid"),
    mistakes([
        ("Hanging the probe by its cable alone.", "Use a strain relief clamp so the cable and vent tube are not stretched."),
        ("Ignoring density.", "A water ranged probe reads about 15% low in diesel at 845 kg/m³."),
        ("Leaving the vent end exposed.", "Moisture in the tube causes a slow offset that looks like level change."),
        ("Measuring from the tank floor.", "Zero is the probe position, so add the probe height to get level above the floor."),
    ]),
    h2("faq", "Frequently Asked Questions"),
    faq([
        ("How often does the desiccant on a submersible level transmitter need changing?", "APG says every few months or so, depending on climate. The desiccant turns from blue to pink when it is spent."),
        ("Does tank shape affect the reading?", "No. The probe measures only the height of liquid above it. Tank shape matters only when you convert level into volume."),
        ("When is a sealed probe acceptable?", "A trade article on reliable transducers notes that sealed gauge sensors are used at about 100 psi or more, where barometric changes are small compared with the span."),
    ]),
]
