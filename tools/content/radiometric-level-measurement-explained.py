META = {
    "category": "level-measurement-guides",
    "title": "Radiometric Level Measurement Explained: Gamma Sources, Detectors and Safety",
    "keyword": "radiometric level measurement",
    "subtitle": "How a gamma source and detector on the outside of a vessel infer level, Cs 137 against Co 60, scintillator and Geiger Mueller detectors, the errors to expect, radiography interference and the safety rules around the source",
    "meta_title": "Radiometric Level Measurement Explained",
    "meta_description": "How radiometric level measurement works: gamma sources, Cs 137 vs Co 60, detectors, point and continuous setups, accuracy limits, interference and safety.",
    "summary": "Questions engineers ask before specifying a gamma level gauge: how it works, which isotope, which detector, how accurate it is, what disturbs it and what the safety rules require.",
    "card_title": "Radiometric Level Measurement",
    "author": "SWME Technical Staff",
    "published": "2026-12-11",
    "status": "published",
    "sort_order": 18,
    "thumbnail": "thumbnail.webp",
}

_C = "#0c8599"
_T = "#0a5f6d"


def _diagram():
    o = []
    # vessel
    o.append('<rect x="260" y="40" width="240" height="320" rx="30" fill="#ffffff" stroke="#495057" stroke-width="6"/>')
    o.append('<path d="M263,190 L497,190 L497,330 Q497,357 470,357 L290,357 Q263,357 263,330 Z" fill="#99e9f2" opacity="0.8"/>')
    o.append('<rect x="260" y="40" width="240" height="320" rx="30" fill="none" stroke="#495057" stroke-width="6"/>')
    o.append('<text x="380" y="280" text-anchor="middle" font-size="14" font-weight="700" fill="#0a5f6d">Process</text>')
    o.append('<line x1="263" y1="190" x2="497" y2="190" stroke="#0a5f6d" stroke-width="2"/>')
    o.append('<text x="380" y="182" text-anchor="middle" font-size="12" fill="#0a5f6d">Level</text>')
    # source holder left
    o.append('<rect x="150" y="185" width="80" height="60" rx="6" fill="#495057"/>')
    o.append('<circle cx="222" cy="215" r="6" fill="#fab005"/>')
    o.append('<rect x="230" y="200" width="12" height="30" fill="#868e96"/>')
    o.append('<text x="190" y="170" text-anchor="middle" font-size="12" font-weight="700" fill="#343a40">Source holder</text>')
    o.append('<text x="190" y="264" text-anchor="middle" font-size="12" fill="#343a40">lead lined, lockable</text>')
    o.append('<text x="190" y="280" text-anchor="middle" font-size="12" fill="#343a40">shutter</text>')
    # fan beam
    o.append('<path d="M242,215 L560,75 L560,345 Z" fill="#fab005" opacity="0.18" stroke="#e67700" stroke-width="1.5" stroke-dasharray="6 4"/>')
    # rod detector right
    o.append(f'<rect x="560" y="70" width="26" height="280" rx="6" fill="#e3fafc" stroke="{_C}" stroke-width="2.5"/>')
    o.append(f'<text x="600" y="150" font-size="12" font-weight="700" fill="{_T}">Rod detector</text>')
    o.append('<text x="600" y="168" font-size="12" fill="#495057">(scintillator)</text>')
    o.append('<text x="600" y="200" font-size="12" fill="#495057">Higher level, more</text>')
    o.append('<text x="600" y="216" font-size="12" fill="#495057">attenuation, lower</text>')
    o.append('<text x="600" y="232" font-size="12" fill="#495057">count rate</text>')
    o.append(f'<line x1="586" y1="320" x2="640" y2="320" stroke="{_T}" stroke-width="2"/>')
    o.append(f'<text x="600" y="340" font-size="12" fill="{_T}">4 to 20 mA, HART,</text>')
    o.append(f'<text x="600" y="356" font-size="12" fill="{_T}">Profibus PA or FF</text>')
    o.append('<text x="40" y="70" font-size="12" fill="#343a40">Beam slot about 6° wide</text>')
    o.append('<text x="40" y="86" font-size="12" fill="#343a40">and 5°, 20° or 40° tall</text>')
    return "".join(o)


BODY = [
    p("When the process is too hot, too toxic, too abrasive or too awkward for anything inside the vessel, the last option is usually to measure from outside it. <strong>Radiometric level measurement</strong> does that with a sealed gamma source on one side and a detector on the other. "
      "It is rarely the first choice among our " + link("/level-transmitters", "level transmitters") + " and " + link("/level-switches", "level switches") + "."),
    dyk("VEGA notes that the process industry has made measurements with radioactive sources since the 1950s, and that the source itself is about the size of a dime, sealed in dense ceramic and double encapsulated in stainless steel."),
    h2("how", "How does a gamma gauge measure level from outside the vessel?"),
    p("Gamma radiation leaves the source holder, crosses the vessel wall and the contents, and reaches the detector opposite. The more material in the beam path, the less radiation arrives. VEGA's white paper on "
      + ext("https://www.vega.com/-/media/pdf-files/vega-us/wp_level-measurement-101_radiometric-level.pdf", "radiometric level basics")
      + " stresses the point: the instrument does not measure level directly, it measures energy from the source and infers level from it. Nothing touches the process and nothing penetrates the wall."),
    p("For a continuous reading, a point source in a shielded holder throws a fan shaped beam across the measuring range onto a long rod detector. Gene Henry's ISA article on "
      + ext("https://www.automation.com/article/radiometric-level-measurement-when-other-industrial-measuring-techniques-fail", "radiometric measurement when other techniques fail")
      + " gives the emission slot as about 6 degrees wide and 5, 20 or 40 degrees tall. The same principle gives a level switch with a point detector, a density reading across a pipe, or an interface reading in a separator."),
    svg(_diagram(), "Continuous radiometric level measurement: a shielded point source sends a fan beam across the vessel to a rod detector. As the level rises, more of the beam is attenuated and the count rate falls.", 380,
        "Diagram of a vessel with a source holder on the left emitting a fan shaped gamma beam through the vessel and liquid to a vertical rod scintillation detector on the right"),
    h2("isotope", "Cs 137 or Co 60?"),
    table(["", "Caesium 137", "Cobalt 60"],
          [["Half life (Henry, ISA)", "30.17 years", "5.2 years"],
           ["Radiation", "Lower energy", "Higher energy, more penetrating"],
           ["Typical use", "Most level and density duties", "Thick walls and dense contents"],
           ["Decays to (control.com)", "Barium 137", "Nickel 60"]]),
    p("Henry's earlier ISA piece, " + ext("https://www.automation.com/article/back-to-basics-radiometric-level-and-density-measu", "Back to Basics: radiometric level and density")
      + ", explains that caesium is the usual choice because it needs replacing far less often. A Berthold paper on "
      + ext("https://digitalrefining.com/article/1002346/radiometric-measurements-accuracy-repeatability-and-errors", "radiometric accuracy, repeatability and errors")
      + " separates activity (how much radiation) from gamma energy (how far it penetrates), and puts the usual working life of a source at 10 to 15 years whatever the isotope. "
      "Sources for radiometric level measurement are sized on the ALARA principle: the smallest activity that does the job."),
    h2("detector", "Which detector, and why does it change the source size?"),
    p("Scintillation detectors, using a sodium iodide crystal or a PVT plastic, are far more sensitive than the ionisation chambers once used for density, and Geiger Mueller tubes are cheaper but less sensitive, which is fine for point level. "
      "Henry's example shows what sensitivity is worth: an 18 inch slurry pipe needed a 250 mCi Cs 137 source with an older ionisation detector, against 30 mCi with a scintillator. "
      "He also notes that modern detectors compensate for source decay, where older systems needed frequent recalibration, and that flexible scintillators are easier to install but less sensitive than rigid ones. Detectors report over 4 to 20 mA with HART, Profibus PA or FOUNDATION Fieldbus."),
    h2("accuracy", "How accurate is radiometric level measurement?"),
    p("Not very. The control.com textbook chapter on "
      + ext("https://control.com/textbook/continuous-level-measurement/radiation/", "radiation level measurement")
      + " says accuracy varies with the stability of the process density, coating on the vessel wall, source decay and detector drift. It calls the accuracy generally poor and notes these instruments are more often level switches than continuous transmitters. For a switch, statistical scatter in the count rate is the main error source, according to the Berthold authors."),
    p("External radiography is a less obvious problem: Henry describes a weld inspection nearby flooding the detector so that the transmitter reads a much lower level than is really there, and a gamma modulator that rotates absorber rods in the beam so the detector can subtract the background. "
      "If you are scaling the output, the " + ext("https://zentacalculator.com/engineering/4-20ma-scaling/", "4 to 20 mA scaling calculator") + " turns a measured loop current into level over the calibrated range."),
    h2("safety", "What do the safety rules require?"),
    p("Henry cites US NRC guidelines requiring a lockable shutter or a mechanism that rotates the source away from the beam, and says the beam path must be screened so no hand or finger can enter it. "
      "Control.com describes a lead shutter with lockout and tagout provisions that doubles as a simulator for empty and full checks. For scale, Henry says a person sitting on a source holder for 2.5 hours would receive about the same dose as a flight from New York to Miami, while adding that nobody should do it. "
      "VEGA notes that buying sources needs licences and training in almost every application, that isotopes are expensive, and Henry adds the cost of disposing of old sources. Henry also says the supplier must know the gamma licensing requirements."),
    h2("when", "When is it the right answer?"),
    p("Control.com names alkylation acid separators and delayed coking drums; Henry lists extreme temperatures and pressures, toxic, abrasive or corrosive media, agitators and vortices; VEGA adds viscous crude, catalyst in reformers, cement and power plant solids and paper digesters, and points out that the gauge is unaffected by thermal shock or sharp pressure swings and can be fitted while the plant is running. "
      "Before settling on radiometric level measurement, compare non contact radar, covered in our guide to " + link("/80-ghz-vs-26-ghz-radar-level-transmitters", "80 GHz vs 26 GHz radar") + ", and the options in "
      + link("/level-measurement-in-silos-and-bulk-solids", "level measurement in silos and bulk solids") + ". If only an alarm is needed, our "
      + link("/point-level-vs-continuous-level-measurement", "point vs continuous level") + " guide helps decide, and for separators see "
      + link("/interface-level-measurement-basics", "interface level measurement") + ". The wider set of "
      + ext("https://www.instrumentationblog.in/category/process-instrumentation/level-measurement/", "level measurement techniques") + " is a useful cross check, and calibration pitfalls common to all transmitters are in our post on "
      + link("/blog/level-transmitter-calibration-mistakes", "level transmitter calibration mistakes") + "."),
]
