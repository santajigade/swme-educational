META = {
    "category": "flow-measurement-guides",
    "title": "How Positive Displacement Flow Meters Work: Types, Slip and Installation",
    "keyword": "positive displacement flow meter",
    "subtitle": "Oval gear, nutating disc, piston, vane, screw and diaphragm meters, why viscosity helps, what slip does at low flow, K factors, custody transfer and the strainer and air eliminator every PD meter needs",
    "meta_title": "How Positive Displacement Flow Meters Work",
    "meta_description": "How a positive displacement flow meter measures volume: oval gear, piston, vane, screw and disc types, slip, viscosity, K factor, proving and installation.",
    "summary": "How positive displacement meters cut a liquid stream into fixed volumes and count them, which type suits which job, and how to install one so it stays accurate.",
    "card_title": "How Positive Displacement Flow Meters Work",
    "author": "SWME Technical Staff",
    "published": "2026-12-02",
    "status": "published",
    "sort_order": 11,
    "thumbnail": "thumbnail.webp",
    "infographic": {
        "layout": "levels",
        "title": "Accuracy Across PD Meter Types",
        "alt": "Infographic ranking positive displacement flow meter types by quoted accuracy: nutating disc water meters, diaphragm gas meters, oscillating piston meters and screw meters",
        "top_label": "Tighter",
        "bottom_label": "Wider",
        "levels": [
            ["Nutating disc", "Badger Meter quotes ±1.5% for its disc meters. AWWA water meters need ±2%.", 0.12],
            ["Diaphragm gas", "About ±1% of reading over a 200:1 range in household gas service.", 0.35],
            ["Oscillating piston", "About ±0.5% of reading on viscous liquids, up to ±2% on thin ones.", 0.6],
            ["Screw meter", "KRAL quotes ±0.1% of measured value with ±0.01% repeatability.", 0.88],
        ],
    },
}

_C = "#1971c2"
_T = "#14508a"


def _t(x, y, s, size=13, w="700", fill=_T, anchor="middle"):
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{size}" font-weight="{w}" fill="{fill}">{s}</text>'


_diag = (
    '<defs><marker id="pda" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto">'
    '<path d="M0,0 L10,5 L0,10 z" fill="#1971c2"/></marker></defs>'
    # ports
    + '<rect x="378" y="268" width="44" height="72" fill="#eef5fd" stroke="#495057" stroke-width="3"/>'
    + '<rect x="378" y="40" width="44" height="72" fill="#eef5fd" stroke="#495057" stroke-width="3"/>'
    # casing: two intersecting circles
    + '<path d="M400,107.4 A115,115 0 1,0 400,272.6 A115,115 0 1,0 400,107.4 Z" fill="#eef5fd" stroke="#495057" stroke-width="4"/>'
    + '<rect x="381" y="262" width="38" height="14" fill="#eef5fd"/>'
    + '<rect x="381" y="104" width="38" height="14" fill="#eef5fd"/>'
    # measured pocket
    + '<path d="M480,75 A115,115 0 0,1 480,305 L480,295 A55,105 0 0,0 480,85 Z" fill="#a5d8ff" stroke="#1971c2" stroke-width="1.5"/>'
    # rotors
    + '<ellipse cx="320" cy="190" rx="105" ry="55" fill="#fff" stroke="#1971c2" stroke-width="3"/>'
    + '<ellipse cx="480" cy="190" rx="55" ry="105" fill="#fff" stroke="#1971c2" stroke-width="3"/>'
    + '<circle cx="320" cy="190" r="6" fill="#495057"/><circle cx="480" cy="190" r="6" fill="#495057"/>'
    + '<rect x="356" y="182" width="16" height="16" rx="3" fill="#e03131"/>'
    # flow arrows
    + '<line x1="400" y1="336" x2="400" y2="290" stroke="#1971c2" stroke-width="3" marker-end="url(#pda)"/>'
    + '<line x1="400" y1="92" x2="400" y2="46" stroke="#1971c2" stroke-width="3" marker-end="url(#pda)"/>'
    + _t(440, 330, "Inlet", 14, "700", _T, "start")
    + _t(440, 60, "Outlet", 14, "700", _T, "start")
    # labels left
    + _t(40, 150, "Two oval rotors mesh", 13, "700", _T, "start")
    + _t(40, 168, "and turn in opposite", 12, "400", "#555", "start")
    + _t(40, 184, "directions", 12, "400", "#555", "start")
    + _t(40, 250, "Magnet in the rotor", 13, "700", "#c92a2a", "start")
    + _t(40, 268, "gives a pulse output", 12, "400", "#555", "start")
    + '<line x1="190" y1="246" x2="356" y2="196" stroke="#ced4da"/>'
    # labels right
    + _t(615, 160, "Fixed volume pocket", 13, "700", _T, "start")
    + _t(615, 178, "trapped between rotor", 12, "400", "#555", "start")
    + _t(615, 194, "and casing, then carried", 12, "400", "#555", "start")
    + _t(615, 210, "to the outlet", 12, "400", "#555", "start")
    + '<line x1="560" y1="190" x2="608" y2="175" stroke="#ced4da"/>'
)

BODY = [
    takeaways([
        "A positive displacement flow meter traps the liquid in pockets of known volume and counts them, so each turn of the rotors stands for a fixed volume.",
        "Higher viscosity reduces slip and improves accuracy, but it also raises pressure drop and lowers the maximum flow.",
        "PD meters need no straight pipe runs, but they do need clean liquid and no air: fit a strainer and, where air is possible, an air eliminator.",
        "Good meters reach ±0.1 to ±0.5% of reading, which is why they are common in fuel dispensing, truck loading and other custody transfer work.",
    ]),
    p("A <strong>positive displacement flow meter</strong> measures volume directly. It splits the flowing liquid into isolated pockets of a fixed size, passes them from inlet to outlet, and counts how many went through. SWME supplies oval gear and other " + link("/flowmeters", "flow meters") + " for fuel, oil, chemical and water service in the UAE."),
    toc([("principle", "The displacement principle"), ("how", "How a positive displacement flow meter works"), ("types", "Types of PD meter"),
         ("slip", "Slip and viscosity"), ("specs", "Typical specifications"), ("kfactor", "K factor worked example"),
         ("custody", "Custody transfer and proving"), ("install", "Installation and troubleshooting"), ("mistakes", "Common mistakes"), ("faq", "FAQ")]),
    h2("principle", "The Displacement Principle"),
    p("The control textbook chapter on " + ext("https://control.com/textbook/continuous-fluid-flow-measurement/positive-displacement-flowmeters/", "positive displacement flowmeters") + " says every cycle of the mechanism displaces a precisely defined volume, so each shaft revolution represents a set volume of fluid. PetroWiki adds that the pressure drop across the internals unbalances the rotor, which is what makes it turn."),
    p("PD meters need no long straight pipe upstream or downstream and are immune to swirl, which our " + link("/straight-pipe-run-requirements-for-flow-meters", "straight pipe run guide") + " shows is unusual among meter types. The textbook also warns that if the mechanism jams, flow stops completely."),
    h2("how", "How a Positive Displacement Flow Meter Works"),
    p("Take the oval gear meter as the example. Liquid entering the measuring chamber turns two oval gears, and each movement displaces an exact volume, as the " + ext("https://encyclopedia.che.engin.umich.edu/positive-displacement", "chemical engineering equipment encyclopedia") + " puts it. A magnet in the rotor and a pickup turn the rotation into pulses: the pulse frequency gives flow rate and the pulse total gives the batch."),
    svg(_diag, "Oval gear meter: two meshing oval rotors in a casing of two intersecting circles carry fixed pockets of liquid from the inlet to the outlet", 360),
    INFOGRAPHIC,
    p("Each figure in the graphic comes from one maker or source (DwyerOmega, Badger Meter, KRAL), so read them as examples rather than limits for the type."),
    h2("types", "Types of Positive Displacement Meter"),
    p("PetroWiki lists the six most common liquid designs as the piston, sliding vane, oval, trirotor, birotor and disc. Gas uses lobed impeller and diaphragm meters."),
    table(["Type", "How it measures", "Typical service"], [
        ["Oval gear", "Two meshing oval gears turn and carry fixed pockets", "Petroleum, chemicals, fuel management, lubricants, solvents, food"],
        ["Sliding vane", "A rotor with sliding vanes turns in a round chamber", "Petroleum and agriculture, often as batchers"],
        ["Nutating disc", "A disc on a sphere wobbles in a spherical chamber", "Household water, boiler feed, condensate return, additive dosing"],
        ["Oscillating piston", "A piston oscillates in a chamber and displaces a fixed volume; one moving part", "Low volume duty: aircraft fuel, DEF, chemicals, pharma"],
        ["Helical screw", "Two nested rotors form pockets that move along the axis", "Very viscous liquids such as molasses; low pressure drop"],
        ["Lobe and birotor", "Rotors with no metal to metal contact with the housing", "Gasoline, oils, LPG, solvents, adhesives"],
        ["Diaphragm (gas)", "Chambers fill and empty in an alternating cycle", "Residential gas"],
    ]),
    p("Uses are from the encyclopedia above, " + ext("https://www.badgermeter.com/products/meters/nutating-disc/", "Badger Meter's nutating disc range") + " and DwyerOmega. Our overview of " + link("/types-of-flow-meters", "types of flow meters") + " places PD meters against the other technologies."),
    h2("slip", "Slip and Viscosity"),
    p("Slip is liquid that leaks through the clearances without being counted, so the meter reads low. PetroWiki calls product slippage the most crucial problem for a capillary seal PD meter, and notes that it varies with flow rate, pressure drop, temperature, viscosity and clearance. At very low flow rates slip grows and the meter tends to under register."),
    p("Dwyer's article on " + ext("https://dwyer-inst.com/en/list/post/positive-displacement-flow-meters", "how positive displacement flowmeters work") + " explains that in liquid service higher viscosity reduces slippage and raises the pressure drop. DwyerOmega's " + ext("https://www.dwyeromega.com/en-gb/resources/positive-displacement-flow-meter", "PD meter technical note") + " adds that accuracy improves as viscosity rises, while both maximum and minimum flow capacity fall. Dwyer also advises that the working viscosity should be similar to the calibration fluid."),
    dyk("DwyerOmega gives an oscillating piston meter as about ±0.5% of reading on viscous liquids but up to ±2% on thin ones. The difference is slip."),
    h2("specs", "Typical Specifications"),
    table(["Item", "Oval wheel (Bopp &amp; Reuther)", "Screw (KRAL OMG)", "Oval gear (Macnaught MX)"], [
        ["Accuracy", "±0.05% to ±0.5%", "±0.1% of measured value", "±0.5% of reading"],
        ["Repeatability", "±0.02%", "±0.01%", "Not stated"],
        ["Viscosity", "0.1 to 100,000 mPa·s", "1 to 1,000,000 mm²/s", "High viscosity rotors needed at 1000 cP and above"],
        ["Approvals", "OIML and MID for custody transfer", "Not stated", "Not stated"],
    ]),
    p("Sources: " + ext("https://www.bopp-reuther.com/products/flow-and-volume-measuring-instruments/oval-wheel-meter/", "Bopp &amp; Reuther oval wheel meter") + ", " + ext("https://kral.at/en/flow-measurement/flowmeters/flowmeters-omg-series", "KRAL OMG flowmeters") + " and the Macnaught MX manual. On turndown, DwyerOmega says PD meters can reach 100:1, although 15:1 or lower is much more common, and the " + ext("https://zentacalculator.com/engineering/turndown-ratio/", "turndown ratio calculator") + " checks whether your minimum and maximum flow fit a given meter. For pressure loss it suggests keeping oval gear meters below 15 psid at maximum flow and helix meters below 30 psid."),
    h2("kfactor", "K Factor: A Worked Example"),
    p("A pulse output PD meter is set up with its K factor in pulses per litre, engraved on the body or data plate. The Macnaught manual gives the example KF 36, which means 36 pulses per litre. At 200 L/min, or 3.33 L/s, that meter sends 36 × 3.33 = 120 pulses per second (120 Hz). A batch of 7,200 pulses is 7,200 / 36 = 200 L."),
    p("The " + ext("https://zentacalculator.com/engineering/flow-meter-k-factor/", "flow meter K factor calculator") + " solves frequency, flow or K factor from the other two, and also works out a new K factor from a test volume. For more on rate and volume formulas, see these " + ext("https://www.instrumentationblog.in/category/process-instrumentation/flow-measurement/", "flow measurement articles") + "."),
    h2("custody", "Custody Transfer and Meter Proving"),
    p("PetroWiki notes that custody transfer meters are usually specified with a repeatability of at least 0.05%, and that LACT units have traditionally used PD meters. " + ext("https://www.oiml.org/en/files/pdf_r/r117-1-e19.pdf", "OIML R 117 Part 1") + " sets the maximum permissible errors: accuracy class 0.3 allows 0.2% for the meter and 0.3% for the complete system, and class 0.5, which covers fuel dispensers and road tankers for low viscosity liquids, allows 0.3% and 0.5%. It also requires a gas elimination device in the system, with some exceptions."),
    p("Meter proving is the physical test of a liquid meter in its own service. PetroWiki's page on " + ext("https://petrowiki.spe.org/Liquid_meters", "liquid meters") + " says proving connections go downstream of the meter and the meter factor is applied to the net volume, under API MPMS Chapters 4 and 5. Chapter 5 Section 2 deals specifically with displacement meters in liquid hydrocarbon service."),
    h2("install", "Installation and Troubleshooting"),
    p("DwyerOmega says particles larger than 100 microns must be filtered out. Cross Company's " + ext("https://www.crossco.com/?p=126089", "oval gear meter installation guide") + " gives strainer mesh by meter size: 200 mesh for 4 to 8 mm meters, 100 mesh for 15 to 50 mm and 40 mesh for 80 to 100 mm. Macnaught recommends a Y type or basket strainer close to the inlet; our " + link("/y-strainer-vs-basket-strainer", "Y strainer vs basket strainer guide") + " helps you choose, and SWME stocks " + link("/strainers", "strainers") + " to match."),
    p("Oval gear meters cannot tell liquid from gas, so bubbles are counted as liquid. Fit an air eliminator where air can enter. Cross Company also asks for rotor shafts in a horizontal plane, piping flushed before the meter goes in, and support for the pipe at the meter, especially at 2 inch and larger. Macnaught adds: fill slowly, keep thread tape out and fit a bypass for servicing."),
    checklist([
        ("Reduced flow", "Clean a partly blocked strainer."),
        ("No flow through the meter", "Look for foreign matter blocking the rotors."),
        ("Inaccurate reading", "Air in the liquid is the usual cause. Bleed the air and check the air eliminator."),
        ("No pulses", "Check the pickup wiring and the rotor magnets. Cross Company lists voltage spikes as a cause of Hall sensor damage."),
        ("Seized rotors or failed bearings", "Cross Company traces these to dirty liquid, air not bled at start up, or running above rated flow."),
    ]),
    p("Our article on " + link("/blog/flow-meter-incorrect-readings-causes-fixes", "flow meter incorrect readings") + " covers faults common to all meter types."),
    twocol([
        ("Where PD meters fit", "bi-check-circle", ["Viscous oils, fuels and chemicals", "Batching and custody transfer", "Short pipe runs with no straight lengths", "Swirl and disturbed flow profiles"]),
        ("Where they struggle", "bi-exclamation-triangle", ["Dirty, abrasive or slurry service", "Entrained air or gas", "Very thin liquids at low flow, where slip grows", "Lines that must keep flowing if the meter jams"]),
    ]),
    h2("mistakes", "Common Mistakes to Avoid"),
    mistakes([
        ("Leaving out the strainer.", "Grit damages the close clearances, and wear rapidly destroys accuracy."),
        ("Ignoring air.", "Every bubble is counted as liquid."),
        ("Sizing only on flow.", "In viscous service the pressure drop limits the maximum flow, so check the drop at your viscosity."),
    ]),
    h2("faq", "Frequently Asked Questions"),
    faq([
        ("Does a positive displacement flow meter need straight pipe runs?", "No. Control textbook, DwyerOmega and Bopp &amp; Reuther all state that PD meters need no inlet or outlet straight sections."),
        ("Why does my PD meter read low at low flow?", "Slip. PetroWiki notes that at very low rates slippage increases and the meter tends to under register."),
        ("Can a PD meter measure slurry?", "DwyerOmega does not recommend them for slurries or abrasive fluids, and the control textbook limits them to clean flow streams."),
    ]),
]
