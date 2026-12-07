META = {
    "category": "gas-detection-guides",
    "title": "Infrared Gas Detector Working Principle",
    "keyword": "infrared gas detector",
    "subtitle": "How a point NDIR detector measures hydrocarbons and carbon dioxide with active and reference wavelengths, why it beats catalytic sensors in some duties, the gases it cannot see, published specifications and maintenance",
    "meta_title": "Infrared Gas Detector Working Principle (NDIR)",
    "meta_description": "How an infrared gas detector works: absorption at 3.3 and 4.26 µm, Beer Lambert law, dual wavelength design, IR vs catalytic, hydrogen limits, specs and upkeep.",
    "summary": "The optics inside a point infrared detector, what it can and cannot detect, how it compares with catalytic sensors, and what to check during maintenance.",
    "card_title": "Infrared Gas Detectors",
    "author": "SWME Technical Staff",
    "published": "2026-12-07",
    "status": "published",
    "sort_order": 15,
    "thumbnail": "thumbnail.webp",
    "infographic": {
        "layout": "flow",
        "title": "Inside a Point Infrared Detector",
        "alt": "Infographic flow: an infrared source sends light through the gas, hydrocarbons absorb near 3.3 micrometres, active and reference detectors measure what is left, and the ratio of the two gives the gas reading",
        "steps": [
            ["IR source", "A lamp or pulsed source sends broadband infrared through the gas path."],
            ["Gas absorbs", "Hydrocarbons absorb near 3.3 µm, carbon dioxide near 4.26 µm."],
            ["Two detectors", "Active filter at the gas band, reference filter where the gas does not absorb."],
            ["Ratio", "Active ÷ reference gives the concentration and cancels dirt and lamp ageing."],
        ],
    },
}

_C = "#2b8a3e"
_T = "#1f6a2f"


def _t(x, y, s, size=13, w="600", fill="#343a40", anchor="start"):
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{size}" font-weight="{w}" fill="{fill}">{s}</text>'


def _bench():
    o = [arrow_defs(_C)]
    # source
    o.append('<circle cx="80" cy="170" r="30" fill="#fff3bf" stroke="#f08c00" stroke-width="2"/>')
    o.append('<path d="M68,170 q6,-14 12,0 q6,14 12,0" fill="none" stroke="#e8590c" stroke-width="2"/>')
    o.append(_t(80, 225, "IR source", 13, "700", "#343a40", "middle"))
    # gas cell
    o.append(f'<rect x="140" y="110" width="330" height="120" rx="8" fill="#ebfbee" stroke="{_C}" stroke-width="2"/>')
    o.append(_t(305, 100, "Gas sample path (diffusion through a weather baffle)", 12, "600", _T, "middle"))
    import random
    random.seed(4)
    for _ in range(14):
        x, y = random.randint(170, 440), random.randint(125, 215)
        o.append(f'<circle cx="{x}" cy="{y}" r="5" fill="#69db7c" stroke="{_T}" stroke-width="1"/>')
    # beams
    o.append('<line x1="112" y1="160" x2="560" y2="125" stroke="#e8590c" stroke-width="2.5" stroke-dasharray="8,5" marker-end="url(#ah)"/>')
    o.append('<line x1="112" y1="180" x2="560" y2="215" stroke="#e8590c" stroke-width="2.5" stroke-dasharray="8,5" marker-end="url(#ah)"/>')
    # filters + detectors
    for y, lab, sub in ((105, "Active filter", "about 3.3 µm"), (195, "Reference filter", "about 3.0 µm")):
        o.append(f'<rect x="565" y="{y}" width="14" height="40" fill="#748ffc"/>')
        o.append(f'<rect x="585" y="{y}" width="40" height="40" rx="4" fill="#495057"/>')
        o.append(_t(635, y + 16, lab, 12, "700", "#343a40"))
        o.append(_t(635, y + 32, sub, 12, "400", "#555"))
    o.append(_t(605, 280, "Ratio active ÷ reference gives the reading", 13, "700", _T, "middle"))
    o.append(f'<line x1="605" y1="240" x2="605" y2="262" stroke="{_C}" stroke-width="2" marker-end="url(#ah)"/>')
    o.append(_t(305, 262, "Beer Lambert: I = I0 × e^(−kCL)", 13, "700", "#343a40", "middle"))
    return "".join(o)


def _bands():
    o = []
    x0, x1, y = 80, 720, 150
    lo, hi = 2.5, 5.0
    X = lambda w: x0 + (w - lo) / (hi - lo) * (x1 - x0)
    o.append(f'<line x1="{x0}" y1="{y}" x2="{x1}" y2="{y}" stroke="#495057" stroke-width="2"/>')
    for w in (2.5, 3.0, 3.5, 4.0, 4.5, 5.0):
        o.append(f'<line x1="{X(w):.0f}" y1="{y}" x2="{X(w):.0f}" y2="{y + 8}" stroke="#495057"/>')
        o.append(_t(f"{X(w):.0f}", y + 26, f"{w}", 12, "400", "#555", "middle"))
    o.append(_t(400, y + 50, "Wavelength, µm", 13, "600", "#343a40", "middle"))
    for w, lab, sub, col, h in ((3.0, "Reference", "no absorption", "#868e96", 40),
                                (3.33, "Hydrocarbons", "3.3 to 3.4 µm", _C, 100),
                                (4.26, "Carbon dioxide", "4.26 µm", "#1971c2", 100)):
        if lab == "Reference":
            o.append(f'<rect x="{X(w) - 9:.0f}" y="{y - 100}" width="18" height="100" fill="none" stroke="{col}" stroke-width="2" stroke-dasharray="5,4"/>')
        else:
            o.append(f'<rect x="{X(w) - 9:.0f}" y="{y - h}" width="18" height="{h}" fill="{col}"/>')
    o.append(_t(f"{X(3.0) - 16:.0f}", y - 86, "Reference band", 12, "700", "#868e96", "end"))
    o.append(_t(f"{X(3.0) - 16:.0f}", y - 70, "gas does not absorb", 12, "400", "#555", "end"))
    o.append(_t(f"{X(3.33) + 16:.0f}", y - 86, "Hydrocarbons", 12, "700", _C))
    o.append(_t(f"{X(3.33) + 16:.0f}", y - 70, "3.3 to 3.4 µm", 12, "400", "#555"))
    o.append(_t(f"{X(4.26) + 16:.0f}", y - 86, "Carbon dioxide", 12, "700", "#1971c2"))
    o.append(_t(f"{X(4.26) + 16:.0f}", y - 70, "4.26 µm", 12, "400", "#555"))
    return "".join(o)


BODY = [
    takeaways([
        "Gas molecules with carbon hydrogen bonds absorb infrared light near 3.3 to 3.4 µm; carbon dioxide absorbs at 4.26 µm.",
        "A reference wavelength that the gas does not absorb cancels dirt, lamp ageing and other optical changes.",
        "Infrared sensors are not poisoned, need no oxygen and report optical faults.",
        "They cannot detect hydrogen or acetylene, and gases other than the calibration gas read high or low.",
    ]),
    p("An <strong>infrared gas detector</strong> measures how much infrared light a gas absorbs, so nothing burns and nothing on the sensor is consumed by the gas. Point detectors of this type, also called NDIR (non dispersive infrared) detectors, are a common choice for methane, propane and other hydrocarbons, and for carbon dioxide. SWME supplies " + link("/gas-detectors", "gas detectors") + " for these duties."),
    toc([("principle", "How the measurement works"), ("dual", "Active and reference wavelengths"), ("vs", "Infrared vs catalytic"),
         ("limits", "What infrared cannot see"), ("specs", "Published specifications"), ("co2", "Carbon dioxide detection"),
         ("maint", "Installation and maintenance"), ("faq", "FAQ")]),
    h2("principle", "How an Infrared Gas Detector Works"),
    p("Robert Henderson of GfG explains in an " + ext("https://www.ishn.com/articles/99428-how-infrared-sensors-measure-lel-combustible-gas", "ISHN article on infrared LEL sensors") + " that the stretch vibration of carbon hydrogen bonds absorbs infrared light, and that the bands used most for combustible gas are near 3.33 µm and 3.4 µm. Light at those wavelengths that passes through a gas cloud loses energy in proportion to how much gas is in the path."),
    p("The signal follows the Beer Lambert law, I = I0 × e^(−kCL), where I0 is the light entering the path, I the light reaching the detector, k the absorption coefficient, C the concentration and L the path length. More gas means less light at the detector. This " + ext("https://www.instrumentationblog.in/ndir-gas-analyzer-working-principle-co-co2-ch4/", "explanation of NDIR measurement for CO, CO2 and CH4") + " lists methane's main band at 3.31 µm and carbon dioxide's at 4.26 µm."),
    svg(_bench(), "Optical bench of a point infrared detector with active and reference channels", 300),
    p("Dynament's sensors use a tungsten filament source and a temperature compensated pyroelectric detector; Alphasense uses thermopile detectors. In both designs, light passes through the gas, the gas absorbs part of it, and the detector measures what is left."),
    INFOGRAPHIC,
    h2("dual", "Active and Reference Wavelengths"),
    p("Honeywell's Gas Book describes the dual wavelength principle: one filter is set at the absorption peak of the target gas and the other is not, and the detector compares the two. Crowcon's " + ext("https://www.crowcon.com/article/infrared-ir-sensors/", "guide to IR sensors") + " gives the measuring beam as about 3.3 µm and the reference beam as about 3.0 µm. MSA notes that the reference beam follows the same optical path as the active beam, so dust, condensation or a weakening lamp reduce both signals together. Teledyne's manual says the ratio of the two outputs is what computes the gas concentration."),
    svg(_bands(), "Infrared absorption bands used in point detectors, with the reference band", 220),
    h2("vs", "Infrared Gas Detector vs Catalytic Bead"),
    p("A catalytic bead burns gas on a heated element, which brings problems that infrared avoids. Our " + link("/catalytic-bead-sensor-poisoning", "catalytic bead sensor poisoning") + " guide covers those in detail."),
    table(["Point", "Infrared (NDIR)", "Catalytic bead"], [
        ["Poisoning", "Crowcon: immune to sulphur and lead poisoning. Dynament: unaffected by silicone.", "Poisoned and inhibited by these compounds"],
        ["Oxygen", "ISHN: needs no oxygen. Works in inert atmospheres (Honeywell).", "Blackline: complete combustion is no longer possible below 11% oxygen"],
        ["High concentration", "Crowcon: may saturate at very high levels", "Blackline: problems above 8% v/v methane"],
        ["Calibration", "MSA: span drift virtually eliminated, no routine calibration required. Teledyne: span semiannual to annual.", "Routine calibration"],
        ["Cost", "MSA: higher purchase price; Honeywell: may need less maintenance", "Lower purchase price"],
    ]),
    p("Honeywell also calls infrared detectors fail to safety: no internal fault can create a safety critical situation, and the Searchpoint Optima Plus drives its output to 0 mA on a fault. Our " + link("/types-of-gas-sensors", "types of gas sensors") + " guide compares infrared with electrochemical and other technologies."),
    h2("limits", "What an Infrared Gas Detector Cannot See"),
    rows([
        ("Hydrogen", "Honeywell says NDIR cannot detect diatomic molecules and is unsuitable for hydrogen. ISHN lists oxygen, nitrogen and hydrogen as gases that do not absorb infrared."),
        ("Acetylene", "ISHN says its triple bond makes it unmeasurable at 3.33 or 3.4 µm."),
        ("Other hydrocarbons", "Blackline notes most sensors are calibrated on methane; all other gases read falsely high or low. Use the maker's gas curves, as our " + link("/combustible-gas-detector-response-factors", "response factors guide") + " explains."),
        ("Condensation and dust", "Blackline warns that condensation in the chamber and obscuring dust can cause false alarms. SST Sensing says water on an optical surface absorbs or scatters infrared."),
        ("Pressure", "The Searchpoint Optima Plus datasheet gives 0.1% of reading per mbar."),
    ]),
    dyk("John Tyndall showed at the Royal Institution in 1859 that carbon dioxide and water vapour absorb heat radiation, the effect every NDIR sensor uses. The Royal Institution notes that Eunice Foote made a similar discovery in 1856."),
    h2("specs", "Published Specifications"),
    table(["Model", "Range", "Response", "Accuracy or life", "Operating temperature"], [
        ["Det Tronics PointWatch Eclipse PIRECL", "0 to 100% LFL", "T90 7.1 s methane (1.5 s fast version)", "±3% from 0 to 50% LFL, ±5% above", "−55 to +75 °C"],
        ["Honeywell Searchpoint Optima Plus", "0 to 100% LEL", "T90 under 4 s methane", "Under ±1% FSD; under ±2% FSD at 50% FSD", "−40 to +65 °C"],
        ["Dynament hydrocarbon sensor (OEM)", "Sensor element", "Under 30 s at 20 °C", "MTBF over 5 years", "−20 to +50 °C"],
        ["Alphasense IRM AT (OEM methane)", "0 to 2.5% and 0 to 100% vol", "Under 40 s at 20 °C", "Not stated", "Not stated"],
    ]),
    p("Det Tronics' " + ext("https://www.det-tronics.com/content/documents/90-1138-12.4-(PIRECL-Specifications).pdf", "PIRECL specification sheet") + " says routine calibration is not required and that all critical tests run once per second. Fixed detectors send their reading as 4 to 20 mA; the " + ext("https://zentacalculator.com/engineering/4-20ma-scaling/", "4 to 20 mA scaling calculator") + " converts a loop current to %LEL when you check the signal at the control system."),
    h2("co2", "Carbon Dioxide Detection"),
    p("Crowcon says infrared is commonly used because measuring carbon dioxide in parts per million is otherwise difficult. It lists an OSHA PEL of 5,000 ppm as a TWA, an ACGIH STEL of 30,000 ppm and an IDLH of 40,000 ppm. Carbon dioxide is denser than air and collects in low areas, so detectors go low. In breweries and wineries, yeast fermentation produces it, and Crowcon notes concentrations as low as 7% can kill in five minutes. Blackline's portable NDIR sensor covers 0 to 50,000 ppm in 50 ppm steps. Entry into vats and pits follows our " + link("/gas-detection-in-confined-spaces", "confined space gas detection") + " guide."),
    h2("maint", "Installation and Maintenance"),
    checklist([
        ("Fit the weather protection", "PIRECL ships with a tethered weather baffle. Honeywell's safety manual asks you to inspect it for damage and debris."),
        ("Keep it away from spray", "Teledyne says not to place the sensor where it can be sprayed or coated with contaminants."),
        ("Clean the optics", "Honeywell: mild detergent and a soft cloth or cotton bud."),
        ("Test with gas", "Honeywell applies test gas at 1 to 1.5 litres per minute for about 30 to 60 s, and sets a 1 year proof test interval for Searchpoint."),
        ("Calibrate on the right gas", "Teledyne factory calibrates the CXT IR for methane and recommends span gas at 50% of range. Our " + link("/bump-test-vs-calibration-gas-detectors", "bump test vs calibration") + " guide covers intervals."),
    ]),
    p("Where gas can drift across a wide area, a beam detector may suit better; see " + link("/open-path-gas-detection-explained", "open path gas detection explained") + ". For a wireless fixed option, read about the " + link("/blog/vanguard-wireless-hart-gas-detector-uae", "Vanguard WirelessHART gas detector") + "."),
    h2("faq", "Frequently Asked Questions"),
    faq([
        ("Can an infrared gas detector detect hydrogen?", "No. Hydrogen has no carbon hydrogen bond and does not absorb infrared. Choose a sensor type rated for hydrogen."),
        ("Why does an infrared detector need a reference beam?", "It cancels optical changes such as dirt, condensation or lamp ageing, because both beams share the same path."),
        ("Does an infrared detector need calibration?", "Makers such as Det Tronics say routine calibration is not required, but test with gas at the interval the maker sets, for example Honeywell's 1 year proof test."),
    ]),
]
