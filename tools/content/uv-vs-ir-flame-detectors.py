META = {
    "category": "gas-detection-guides",
    "title": "UV vs IR Flame Detectors",
    "keyword": "flame detector",
    "subtitle": "What UV, IR, UV/IR and multispectrum IR detectors see, what fools or blinds each one, real detection ranges by fuel and how to pick one for the hazard",
    "meta_title": "UV vs IR Flame Detectors: How to Choose",
    "meta_description": "UV vs IR flame detectors compared: spectral bands, false alarm sources, blinding by smoke and oil film, range by fuel, and where UV/IR or multispectrum IR fits.",
    "summary": "UV, IR, UV/IR and multispectrum IR flame detectors compared: spectral bands, false alarms, blinding, range by fuel and selection by hazard.",
    "card_title": "UV vs IR Flame Detectors",
    "author": "SWME Technical Staff",
    "published": "2026-12-26",
    "status": "published",
    "sort_order": 25,
    "thumbnail": "thumbnail.webp",
}

_C = "#2b8a3e"
_TX = "#1f6a2f"


def _x(um):
    import math
    return 60 + 340 * (math.log10(um) + 1)


def _band(a, b, y, label, anchor="start", fill="#b2f2bb"):
    x1, x2 = _x(a), _x(b)
    w = max(x2 - x1, 6)
    if anchor == "start":
        tx, ta = x1 + w + 8, "start"
    else:
        tx, ta = x1 - 8, "end"
    return (f'<rect x="{x1:.0f}" y="{y}" width="{w:.0f}" height="22" rx="4" fill="{fill}" stroke="{_C}" stroke-width="1.5"/>'
            f'<text x="{tx:.0f}" y="{y + 16}" text-anchor="{ta}" font-size="13" fill="#212529">{label}</text>')


_TICKS = [(0.1, "0.1"), (0.2, "0.2"), (0.5, "0.5"), (1, "1"), (2, "2"), (5, "5"), (10, "10")]

_SVG = (
    f'<text x="400" y="28" text-anchor="middle" font-size="16" font-weight="700" fill="{_TX}">Where each sensor looks (wavelength, log scale)</text>'
    + _band(0.185, 0.26, 50, "UV 185 to 260 nm", fill="#d0bfff")
    + _band(0.4, 0.7, 88, "Visible 400 to 700 nm", fill="#ffec99")
    + _band(0.7, 1.1, 126, "Near IR 0.7 to 1.1 µm", fill="#ffc9c9")
    + _band(1.1, 3.5, 164, "Wide band IR 1.1 to 3.5 µm", fill="#ffd8a8")
    + _band(4.4, 4.6, 202, "Single band IR 4.4 to 4.6 µm", anchor="end", fill="#b2f2bb")
    + '<line x1="60" y1="250" x2="740" y2="250" stroke="#495057" stroke-width="2"/>'
    + "".join(f'<line x1="{_x(v):.0f}" y1="250" x2="{_x(v):.0f}" y2="258" stroke="#495057" stroke-width="2"/>'
              f'<text x="{_x(v):.0f}" y="274" text-anchor="middle" font-size="12" fill="#495057">{t}</text>' for v, t in _TICKS)
    + '<text x="400" y="294" text-anchor="middle" font-size="12" fill="#495057">Wavelength in micrometres (µm)</text>'
)

BODY = [
    takeaways([
        "A UV flame detector reacts fast but is triggered by arc welding, radiography and lightning, and loses range behind oil film, dust and smoke.",
        "A single band IR detector sees through dense smoke and reaches further, but hot surfaces, sunlight and flare light can disturb it.",
        "UV/IR detectors alarm only when both channels see a flame, and multispectrum IR detectors give the longest range and the strongest false alarm immunity.",
        "Range depends heavily on fuel: one IR detector covers a heptane pan fire at 15 m but methanol only at 7.5 m.",
    ]),
    p("Gas detectors warn you before ignition. A <strong>flame detector</strong> tells you the fire has started, and it has to do that in seconds without tripping the plant every time someone strikes a welding arc. It usually works alongside the plant's fixed " + link("/gas-detectors", "gas detectors") + "."),

    h2("types", "Four Detector Types on One Table"),
    p("The table condenses the selection article Emerson published in Chemical Processing, " + ext("https://emerson.com/documents/automation/article-select-right-flame-detector-en-5429708.pdf", "how to select the right flame detector") + ". Its main point is that the application, not the technology, decides the right choice."),
    table(["Type", "Strengths", "Weak points", "Typical use"], [
        ["UV", "Fast response", "Welding, X ray testing, lightning, direct and reflected sunlight; oil film, dust and smoke cut sensitivity", "Clean burning gas such as natural gas in closed or semi enclosed modules"],
        ["Single band IR", "Long range, sees through dense smoke, strong false alarm rejection", "Hot surfaces, hot exhaust, sunlight, flares and their reflections", "Hydrocarbon gas or liquids, indoors and outdoors"],
        ["UV/IR", "Fast, wide field of view, fewer false alarms than UV", "Cannot see dense smoky fires; strong UV such as arc welding", "Clean burning fuels in closed or semi enclosed modules"],
        ["Multispectrum IR (IR3)", "Longest range, largest area per device, strong false alarm immunity", "Flares and flare reflections can still affect it", "Crude oil tanks, diesel storage, gas compressor buildings"],
    ]),
    p("Emerson also lists video (CCTV) flame detectors for unattended sites. They let the control room confirm a fire on screen, but they are not suited to invisible hydrogen or alcohol flames."),

    h2("spectrum", "What Each Flame Detector Actually Sees"),
    svg(_SVG, "Spectral bands used by flame detectors on a log wavelength scale: UV 185 to 260 nm, visible 400 to 700 nm, near IR 0.7 to 1.1 µm and wide band IR 1.1 to 3.5 µm (Honeywell FS20X), and single band IR 4.4 to 4.6 µm (Dräger SharpEye 40/40R).", 300),
    p("Every optical flame detector works by matching its sensor to the light a flame gives off. Emerson stresses that the spectral response must match the emission of the fuel you are protecting."),
    h3("Two real examples"),
    p("The Honeywell " + ext("https://automation.honeywell.com/gb/en/products/gas-and-flame-detection/fixed-gas-and-flame-detection/fixed-flame-detectors/fs20x-flame-detector", "FS20X") + " combines UV at 185 to 260 nm, visible light at 400 to 700 nm and two IR bands. The Dräger " + ext("https://www.draeger.com/Content/Documents/Products/sharpeye-40-40r-pi-9045432-en.pdf", "SharpEye 40/40R") + " looks at one narrow IR band, 4.4 to 4.6 µm."),
    p("Our " + link("/infrared-gas-detector-working-principle", "infrared gas detector guide") + " covers the same idea from the gas side: a sensor tuned to a band where the target is strong and the background is weak. More background on optical sensing sits in these " + ext("https://www.instrumentationblog.in/category/process-instrumentation/analytical-measurements/", "analytical measurement articles") + "."),

    h2("alarms", "False Alarms and Blinding"),
    h3("UV"),
    p("UV detectors react to welding, radiography and open flame hot work, so Emerson advises inhibiting them during that work. Smoke scatters UV far more than IR, so mount them well below roof level where smoke from cables or oil gathers."),
    h3("IR"),
    p("Emerson's advice is blunt: do not use IR detectors where flare radiation is visible, directly or by reflection. Hot surfaces and hot exhaust gas can also reduce sensitivity or cause alarms."),
    h3("Combined channels"),
    p("A UV/IR unit alarms only when both bands see a flame. MSA notes in its " + ext("https://blog.msasafety.com/how-to-select-a-flame-detector/", "flame detector selection guide") + " that this makes UV/IR and multispectrum IR less prone to false alarms, though smoke, oil and grease still shorten UV/IR range."),

    h2("range", "Detection Range by Fuel"),
    p("Datasheet range is quoted for a test fire, so read it fuel by fuel. Dräger's figures for the SharpEye 40/40R use a 0.1 m² pan at the highest sensitivity; gas fires use a plume 0.75 m high and 0.25 m wide."),
    table(["Fuel", "SharpEye 40/40R, single band IR", "Flame 1350, UV/IR"], [
        ["Heptane", "15 m", "39 m"],
        ["Diesel, JP5, kerosene", "11 m", "36 m"],
        ["Ethanol", "7.5 m (95%)", "30 m"],
        ["Methanol", "7.5 m", "25 m"],
        ["Methane", "9 m (plume)", "30 m"],
        ["Ethylene glycol", "Not listed", "15 m"],
    ]),
    p("The " + ext("https://www.draeger.com/en_me/Products/Flame-1350", "Dräger Flame 1350") + " page does not state the test fire size, so compare rows within a column, not across. The pattern still holds: alcohol and glycol fires are seen at a fraction of the heptane distance."),
    dyk("Emerson describes a compressor building in Brazil where IR detectors chosen for natural gas missed an ethylene glycol fire, because glycol flames give off little IR."),

    h2("choosing", "Choosing a Flame Detector for the Hazard"),
    mistakes([
        ("Picking by technology first.", "Start with the fuel, the false alarm sources and the airborne dirt, as MSA recommends, then match a detector to them."),
        ("Ignoring the cone of vision.", "Most units cover 90° to 120° horizontally. The SharpEye 40/40R covers 100° by 95°, and the Flame 1350 100° by 80°."),
        ("Mounting at ceiling level by habit.", "Emerson suggests placing detectors high in edges or corners with a clear line of sight, but keeping UV units below the smoke layer."),
        ("Leaving out window care.", "Both Dräger units offer a heated window against icing and condensation and an automatic self test of optics and electronics."),
    ]),
    p("For certification, check FM 3260 and EN 54 Part 10; the latter expects a response within 30 seconds. Both Dräger units are SIL 2 rated, and our " + link("/sil-rated-fixed-gas-detection-systems-explained", "SIL rated detection guide") + " with the " + ext("https://zentacalculator.com/engineering/pfd-avg/", "PFDavg calculator") + " helps you check the loop."),
    p("Detectors in a classified area also need the right Ex marking; see our " + link("/hazardous-area-zones-and-gas-detector-selection", "hazardous area zones guide") + ". Their 4 to 20 mA, relay or Modbus outputs usually go to a " + link("/gas-detection-controllers-and-control-panels", "gas detection controller") + " or a PLC chosen with this " + ext("https://zentaengineering.com/automation-robotics/plc-hardware-selection/", "PLC hardware selection") + " guide."),

    h2("faq", "Frequently Asked Questions"),
    faq([
        ("Can one flame detector cover hydrogen and hydrocarbon fires?", "Emerson says IR detectors can see both, but a unit configured for hydrocarbons is wholly unsuitable for hydrogen. Check that the datasheet lists hydrogen as a tested fuel, not just hydrocarbons."),
        ("Is a flame detector enough on its own?", "Emerson says no single technology is best everywhere, and a mix of heat, flame and smoke detection is usually needed. In congested areas or near flares, heat or pneumatic detection may do better."),
        ("How do I stop nuisance trips during maintenance?", "Inhibit UV detectors during welding, radiography and hot work. Emerson also suggests moving or tilting detectors, lowering sensitivity and adding delay where false alarms persist."),
        ("How is a flame detector tested in service?", "Both Dräger units run an automatic built in test of optics and electronics, and the SharpEye also accepts a manual test. Keep windows clean: Honeywell warns against silicone based or commercial window cleaning products on the FS20X. Our " + link("/open-path-gas-detection-explained", "open path gas detection guide") + " covers a related line of sight technology."),
    ]),
]
