META = {
    "category": "gas-detection-guides",
    "title": "Photoionization Detectors (PID) for VOC Detection",
    "keyword": "photoionization detector",
    "subtitle": "How a PID lamp ionizes VOCs, which lamp to choose, which gases a 10.6 eV lamp cannot see, how to apply correction factors to single gases and mixtures, and what upsets the reading",
    "meta_title": "Photoionization Detectors (PID) for VOCs",
    "meta_description": "How a photoionization detector measures VOCs: lamp energies, ionization energies, correction factors with worked examples, mixtures, humidity and lamp care.",
    "summary": "How a PID measures VOCs in ppm, which compounds a 10.6 eV lamp misses, and how to turn an isobutylene reading into a real concentration.",
    "card_title": "PID for VOC Detection",
    "author": "SWME Technical Staff",
    "published": "2026-12-10",
    "status": "published",
    "sort_order": 17,
    "thumbnail": "thumbnail.webp",
}

_C = "#2b8a3e"
_T = "#1f6a2f"


def _t(x, y, s, size=12, w="600", fill="#343a40", anchor="middle"):
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{size}" font-weight="{w}" fill="{fill}">{s}</text>'


def _ion(x, y, sign, col):
    return (f'<circle cx="{x}" cy="{y}" r="9" fill="#fff" stroke="{col}" stroke-width="2"/>'
            + _t(x, y + 4, sign, 13, "700", col))


_diag = (
    '<defs><marker id="ahp" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto">'
    f'<path d="M0,0 L10,5 L0,10 z" fill="#495057"/></marker></defs>'
    # lamp
    + '<rect x="30" y="110" width="130" height="120" rx="14" fill="#f3f0ff" stroke="#5f3dc4" stroke-width="2"/>'
    + _t(95, 160, "UV lamp", 14, "700", "#5f3dc4") + _t(95, 180, "krypton, 10.6 eV", 12, "600", "#5f3dc4")
    + '<rect x="160" y="130" width="12" height="80" fill="#d0bfff" stroke="#5f3dc4" stroke-width="1.5"/>'
    + _t(140, 250, "Window", 11, "600", "#5f3dc4")
    # chamber
    + f'<rect x="172" y="80" width="330" height="180" fill="#ebfbee" stroke="{_C}" stroke-width="2"/>'
    + _t(337, 72, "Ionization chamber", 13, "700", _T)
    # electrodes
    + '<rect x="210" y="96" width="260" height="12" fill="#c92a2a"/>' + _t(486, 106, "Bias electrode (+)", 12, "700", "#c92a2a", "start")
    + '<rect x="210" y="232" width="260" height="12" fill="#1864ab"/>' + _t(486, 242, "Collector (−)", 12, "700", "#1864ab", "start")
    # photons
    + ''.join(f'<path d="M176,{y} q8,-6 16,0 t16,0 t16,0" fill="none" stroke="#7048e8" stroke-width="2"/>' for y in (150, 170, 190))
    + _t(200, 138, "hν", 12, "700", "#7048e8")
    # ions
    + _ion(300, 150, "e", "#c92a2a") + _ion(300, 200, "+", "#1864ab")
    + _ion(380, 140, "e", "#c92a2a") + _ion(380, 205, "+", "#1864ab")
    + '<line x1="300" y1="140" x2="300" y2="114" stroke="#c92a2a" stroke-width="1.5" marker-end="url(#ahp)"/>'
    + '<line x1="380" y1="130" x2="380" y2="114" stroke="#c92a2a" stroke-width="1.5" marker-end="url(#ahp)"/>'
    + '<line x1="300" y1="210" x2="300" y2="226" stroke="#1864ab" stroke-width="1.5" marker-end="url(#ahp)"/>'
    + '<line x1="380" y1="215" x2="380" y2="226" stroke="#1864ab" stroke-width="1.5" marker-end="url(#ahp)"/>'
    + _t(340, 176, "VOC ionized", 12, "700", _T)
    # gas in and out
    + '<line x1="337" y1="320" x2="337" y2="268" stroke="#495057" stroke-width="2.5" marker-end="url(#ahp)"/>'
    + _t(337, 338, "Sample air in (VOCs plus N₂, O₂, H₂O)", 12, "600", "#495057")
    + _t(337, 356, "Air components need more than 12 eV, so they pass through", 12, "500", "#495057")
    # signal path
    + '<polyline points="455,244 455,290 610,290 610,200" fill="none" stroke="#1864ab" stroke-width="2" marker-end="url(#ahp)"/>'
    + '<rect x="530" y="140" width="110" height="58" rx="8" fill="#fff" stroke="#495057" stroke-width="2"/>'
    + _t(585, 165, "Amplifier", 13, "700", "#343a40") + _t(585, 184, "ion current", 11, "500", "#495057")
    + '<line x1="640" y1="169" x2="672" y2="169" stroke="#495057" stroke-width="2" marker-end="url(#ahp)"/>'
    + f'<rect x="674" y="138" width="100" height="62" rx="8" fill="{_C}"/>'
    + _t(724, 166, "Display", 13, "700", "#fff") + _t(724, 186, "ppm isobutylene", 11, "600", "#fff")
)

BODY = [
    p("A <strong>photoionization detector</strong> (PID) measures volatile organic compounds in parts per million, and in some cases parts per billion, where a combustible gas sensor reads in % LEL. "
      "Our " + link("/gas-detectors", "gas detectors") + " page lists the fixed and portable detectors we supply, "
      "and our overview of " + link("/types-of-gas-sensors", "types of gas sensors") + " places the PID alongside the other principles."),
    toc([("works", "How a photoionization detector works"), ("lamp", "Choosing the lamp"), ("see", "What a 10.6 eV lamp can see"),
         ("cf", "Correction factors with worked examples"), ("reliable", "What upsets the reading"), ("faq", "Common questions")]),
    h2("works", "How a Photoionization Detector Works"),
    p("A UV lamp sends high energy photons into a small chamber. Any molecule whose ionization energy is at or below the photon energy can lose an electron, and the "
      + ext("https://en.wikipedia.org/wiki/Photoionization_detector", "photoionization detector article on Wikipedia") + " describes how the resulting ions produce a current that is amplified and displayed. "
      "Blackline Safety's " + ext("https://help.blacklinesafety.com/en/cartridges-and-sensors/sensor-documentation/sensor-technical-notes/photoionization-detector-pid-sensor-technical-notes/photoionization-detector-pid-sensor-technical-notes", "PID sensor technical note")
      + " describes the ions forming between two charged plates. The main components of clean air have ionization energies above 12.0 eV, so they pass through without adding to the signal."),
    svg(_diag, "Inside a PID sensor: lamp photons ionize VOC molecules, the ions move to the electrodes, and the current is shown as ppm isobutylene.", 370,
        "Diagram of a photoionization detector showing a 10.6 eV krypton UV lamp, window, ionization chamber with bias and collector electrodes, VOC ions moving to the plates, and the current going to an amplifier and display"),
    p("The display reads in isobutylene units because that is the usual calibration gas. Blackline calibrates with 100 ppm isobutylene in synthetic air after a zero in clean air, the same split that our guide to "
      + link("/bump-test-vs-calibration-gas-detectors", "bump tests and calibration") + " describes for other sensors."),
    h2("lamp", "Choosing the Lamp"),
    p("The lamp sets what the detector can see. Wikipedia lists the common lamps and their windows:"),
    table(["Lamp energy", "Gas and window", "Notes from the sources"],
          [["9.6 eV", "Xenon, BaF₂", "Lower energy, more selective"],
           ["10.0 eV", "Krypton, CaF₂", "Lower energy, more selective"],
           ["10.6 eV", "Krypton, MgF₂", "Most robust; strong output, longest life, responds to many compounds"],
           ["11.7 eV", "Argon, LiF", "Short lived; also sees propane and ethane (weakly)"]]),
    p("Honeywell's " + ext("https://automation.honeywell.com/content/dam/his-sandbox/products/gas-and-flame-detection/documents/Technical-Note-158_Conversion-of-PID-Readings-to-Methane-Equivalent-or-Hexane-Equivalent.pdf", "note on PID methane and hexane equivalents")
      + " gives a simple rule: the 10.6 eV lamp responds to pentane and heavier hydrocarbons, and should be the choice unless propane or butane are known to be present, because it lasts considerably longer than the 11.7 eV lamp."),
    h2("see", "What a 10.6 eV Lamp Can and Cannot See"),
    p("RAE Systems' " + ext("https://ehss.syr.edu/wp-content/uploads/2019/08/Technical-Note-106_A-Guideline-for-Pid-Instrument-Response.pdf", "TN 106 guideline for PID response")
      + " lists ionization energies and correction factors (CF) for hundreds of compounds. A selection for the 10.6 eV lamp:"),
    table(["Compound", "Ionization energy (eV)", "10.6 eV lamp (TN 106)"],
          [["Xylene (meta)", "8.56", "CF 0.44"], ["Toluene", "8.82", "CF 0.45"], ["Benzene", "9.25", "CF 0.47"],
           ["Isobutylene", "9.24", "CF 1.00 (calibration gas)"], ["Hexane", "10.13", "CF 5.1"],
           ["Methanol", "10.85", "No response"], ["Dichloromethane", "11.32", "No response"], ["Methane", "12.61", "No response"]]),
    p("Aromatics give the strongest response and alkanes the weakest, matching the sensitivity order Wikipedia gives for the 10.6 eV lamp. Blackline adds that methane, ethane, acetylene, propane and some fluorocarbons are not detected, nor are mists and aerosols. "
      "For flammable gases a PID is no substitute for a % LEL sensor; our guide to " + link("/lel-and-uel-explained", "LEL and UEL") + " explains that scale."),
    dyk("The first commercial hand held PID went into use in 1973 to find leaks of vinyl chloride monomer, according to Wikipedia. Because methane gives no PID response, Honeywell notes the detector avoids false positives from natural gas and biogenic sources."),
    h2("cf", "Correction Factors with Worked Examples"),
    p("TN 106 defines the correction: true ppm = PID reading × CF, with the instrument calibrated on isobutylene. A low CF means the PID is more sensitive to that compound than to isobutylene. Its worked examples:"),
    rows([
        ("Single gas", "A 10 ppm reading of butyl acetate (CF 2.6) means 26 ppm. The same reading of trichloroethylene (CF 0.54) means 5.4 ppm."),
        ("Programmed span", "Instead of multiplying, you can calibrate on isobutylene and enter CF × 100 as the span. For a CF of 0.6 that is 60."),
        ("Mixture", "CFmix = 1 ÷ Σ(Xi ÷ CFi), with Xi the mole fractions. For 5% benzene and 95% hexane, using CFs of 0.53 and 4.3, CFmix is 3.2. A reading of 100 then means 320 ppm in total: 16 ppm benzene and 304 ppm hexane."),
        ("Alarm setting", "The same mixture has a combined exposure limit of 8.4 ppm from benzene at 0.5 ppm and hexane at 50 ppm. Divided by CFmix, TN 106 suggests alarms at 1.3 and 2.6 ppm on the isobutylene scale."),
    ]),
    p("Note that the mixture example uses 0.53 and 4.3, the values Honeywell's TN 158 gives, not the 0.47 and 5.1 in TN 106's own table. Correction factors vary between makers and tables, so use the one published for your instrument. "
      "Blackline's " + ext("https://help.blacklinesafety.com/en/cartridges-and-sensors/sensor-documentation/sensor-technical-notes/voc-correction-factor-cf-technical-notes/voc-correction-factor-cf-technical-notes", "VOC correction factor note")
      + " uses the same method, for example a 100 ppm reading of isopropanol (CF 4) meaning 400 ppm."),
    h2("reliable", "What Upsets a Photoionization Detector Reading"),
    mistakes([
        ("Reading far above the CF range.", "TN 106 says its CFs apply from ppb up to about 1,000 ppm and may change above that; Wikipedia gives a typical range up to 10,000 ppm and says the response turns non linear at high levels through ion recombination."),
        ("Ignoring a dirty lamp.", "Blackline cleans lamps every 100 hours in normal use and every 20 hours around esters, amines and halogenated compounds. A blue hue on the window under angled light shows contamination. TN 106 marks phosphine as a compound that coats the lamp."),
        ("Leaving a high exposure uncleared.", "After gas at hundreds of times the alarm level, Blackline flushes with synthetic air until the reading is 0 ppm, then bump tests."),
        ("Trusting old filters.", "TN 106 warns dirty filters can adsorb VOCs and shift calibration."),
    ]),
    p("If you use a PID for portable checks, see our guides to " + link("/portable-vs-fixed-gas-detectors", "portable vs fixed gas detectors") + " and "
      + link("/gas-detection-in-confined-spaces", "gas detection in confined spaces") + ". For how other sensors respond to gases they were not calibrated on, see "
      + link("/combustible-gas-detector-response-factors", "combustible gas detector response factors") + ", and the wider set of articles on "
      + ext("https://www.instrumentationblog.in/category/process-instrumentation/analytical-measurements/", "analytical measurement") + " covers other analyser types."),
    h2("faq", "Common Questions"),
    faq([
        ("Why does my PID read lower on humid days?", "Water vapour absorbs UV. Blackline puts the drop at typically 2 to 7%, and TN 106 measured about 20% at 15,000 ppm and about 40% at 30,000 ppm of water vapour, methane or methanol."),
        ("Does low oxygen affect the reading?", "TN 106 says the response with 10.6 eV lamps is independent of oxygen, and hydrogen and CO₂ up to 5 vol% have no effect."),
        ("Can a PID give an exact concentration?", "Only for a known single compound with its CF applied. Blackline says its PID is not an analytical instrument and that alarms should be treated as potential exposure events."),
    ]),
]
