META = {
    "category": "level-measurement-guides",
    "title": "Radar Level Installation: Nozzles, Stilling Wells and False Echoes",
    "keyword": "radar level installation",
    "subtitle": "Where to put a non contact radar on the tank roof, maximum nozzle heights from VEGA, Endress+Hauser and Emerson manuals, still pipe and bypass rules, false echo mapping and a symptom to fix troubleshooting table",
    "meta_title": "Radar Level Installation: Nozzles, Stilling Wells",
    "meta_description": "Radar level installation from the manuals: wall distance, beam footprint, nozzle height limits, still pipes and bypasses, false echo mapping and fault finding.",
    "summary": "How to mount a non contact radar: wall distance, nozzle length, still pipes, bypass chambers, false echo suppression and a troubleshooting table from four makers' manuals.",
    "card_title": "Radar Level Installation Guide",
    "author": "SWME Technical Staff",
    "published": "2026-12-14",
    "status": "published",
    "sort_order": 20,
    "thumbnail": "thumbnail.webp",
}

_C = "#0c8599"
_TX = "#0a5f6d"
_SVG = (
    '<defs><marker id="ra" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">'
    '<path d="M0,0 L10,5 L0,10 z" fill="#495057"/></marker></defs>'
    # liquid
    '<rect x="152" y="230" width="496" height="108" fill="#c5f6fa"/>'
    # tank
    '<path d="M 150 80 L 650 80 L 650 340 L 150 340 Z" fill="none" stroke="#495057" stroke-width="3"/>'
    # nozzle and transmitter
    '<rect x="244" y="52" width="32" height="28" fill="#dee2e6" stroke="#495057" stroke-width="2"/>'
    f'<rect x="236" y="22" width="48" height="30" rx="5" fill="{_C}"/>'
    # horn protruding
    f'<path d="M 252 80 L 268 80 L 274 94 L 246 94 Z" fill="{_TX}"/>'
    # beam
    f'<path d="M 252 94 L 268 94 L 292 230 L 228 230 Z" fill="{_C}" fill-opacity="0.18" stroke="{_C}" stroke-dasharray="5 4"/>'
    # agitator
    '<line x1="400" y1="80" x2="400" y2="300" stroke="#868e96" stroke-width="5"/>'
    '<rect x="360" y="296" width="80" height="10" fill="#868e96"/>'
    '<rect x="390" y="62" width="20" height="18" fill="#868e96"/>'
    # inlet
    '<rect x="550" y="50" width="22" height="40" fill="#adb5bd" stroke="#495057" stroke-width="2"/>'
    '<path d="M 556 90 C 556 150, 562 190, 560 230" fill="none" stroke="#1971c2" stroke-width="5" stroke-dasharray="8 5"/>'
    # wall distance
    '<line x1="153" y1="110" x2="241" y2="110" stroke="#495057" stroke-width="1.5" marker-start="url(#ra)" marker-end="url(#ra)"/>'
    '<text x="196" y="130" text-anchor="middle" font-size="12" fill="#212529">at least</text>'
    '<text x="196" y="145" text-anchor="middle" font-size="12" fill="#212529">200 mm</text>'
    # labels
    f'<text x="300" y="42" font-size="14" font-weight="600" fill="{_TX}">Radar transmitter</text>'
    '<text x="20" y="62" font-size="13" fill="#212529">Antenna 10 mm</text>'
    '<text x="20" y="78" font-size="13" fill="#212529">below nozzle end</text>'
    '<line x1="140" y1="74" x2="246" y2="90" stroke="#868e96" stroke-width="1.2"/>'
    '<text x="415" y="200" font-size="13" fill="#495057">Agitator: keep</text>'
    '<text x="415" y="216" font-size="13" fill="#495057">out of the beam</text>'
    '<text x="580" y="130" font-size="13" fill="#c92a2a">Not above</text>'
    '<text x="580" y="146" font-size="13" fill="#c92a2a">the fill stream</text>'
    '<text x="412" y="115" font-size="13" fill="#c92a2a">Not in the centre</text>'
    '<text x="400" y="368" text-anchor="middle" font-size="13" fill="#495057">Beam footprint grows with distance: 10° beam gives about 1.8 m at 10 m</text>'
)

BODY = [
    takeaways([
        "Keep the antenna at least 200 mm from the tank wall (VEGA, Emerson), off the tank centre and out of the fill stream.",
        "The antenna should reach past the end of the nozzle: at least 10 mm for Emerson cones and Siemens horns. Longer nozzles are allowed only within the maker's height tables.",
        "Still pipes help with foam, turbulence and low dielectric liquids. They need a constant, smooth bore, deburred holes and joints with almost no gap.",
        "Run false echo suppression with the tank as empty as possible and the agitator running.",
        "Most field faults (stuck at 100%, stuck mid range, drops to zero) trace back to the antenna, the nozzle or the mapping.",
    ]),
    p("Emerson rates the Rosemount 5408 non contact radar at ±1 mm (Ultra) or ±2 mm (Standard). In the tank, the accuracy you get depends on the <strong>radar level installation</strong>.", "This guide collects the mounting rules from four manufacturers' manuals for our " + link("/level-transmitters", "level transmitters") + " customers."),
    h2("position", "Where should the radar sit on the roof?"),
    p("The " + ext("https://www.instrumart.com/assets/vega-vegapuls-6x-radar-sensor-Operating-Instructions.pdf", "VEGAPULS 6X operating instructions") + " and the " + ext("https://www.emerson.com/documents/automation/manual-rosemount-5408-5408-sis-level-transmitters-en-202470.pdf", "Rosemount 5408 reference manual") + " agree on the main rules."),
    rows([
        ("Wall distance", "At least 200 mm. VEGA says to run a false signal suppression if that cannot be kept. Endress+Hauser suggests about one sixth of the vessel diameter, with 15 cm minimum."),
        ("Not in the centre", "Endress+Hauser warns that interference in the centre can cause signal loss. VEGA notes that dished or round tops can cause multiple echoes."),
        ("Not over the fill", "Every manual says to keep the beam out of the filling stream."),
        ("Clear beam", "Keep heating coils, ladders, pipes, beams and agitators out of the cone. Emerson allows a cone antenna 1.5° of tilt at most."),
    ]),
    svg(_SVG, "Good radar level installation: antenna away from the wall, off the centre, clear of the fill stream and agitator, and reaching past the nozzle end.", 380),
    h3("Beam angle sets the footprint"),
    p("Emerson lists beam angles of 22°, 18°, 14° and 10° for 1½, 2, 3 and 4 inch cones; at 10 m the 4 inch cone lights up a spot about 1.8 m wide. VEGA's 80 GHz 75 mm horn has a 3° beam, about 0.5 m at 10 m. Our " + link("/80-ghz-vs-26-ghz-radar-level-transmitters", "80 GHz vs 26 GHz guide") + " explains why."),
    h2("nozzle", "How long can the nozzle be in a radar level installation?"),
    p("The nozzle end should be smooth and free of burrs, ideally rounded, according to VEGA. Threaded VEGA versions must protrude at least 5 mm. The " + ext("https://www.rshydro.co.uk/PDFs/Siemens/LR250%20HART%20manual.pdf", "Siemens SITRANS LR250 manual") + " asks for 10 mm on its 25 GHz horns."),
    table(["Nozzle size", "VEGAPULS 6X, thread with integrated antenna", "VEGAPULS 6X, horn antenna", "Micropilot FMR60B, 50 mm PTFE antenna"],
          [["DN50", "200 mm", "150 mm", "750 mm (50 to 80 mm bore)"],
           ["DN80", "300 mm", "300 mm", "1,150 mm (80 to 100 mm bore)"],
           ["DN100", "400 mm", "", "1,450 mm (100 to 150 mm bore)"],
           ["DN150", "600 mm", "", "2,200 mm (150 mm bore and up)"]]),
    p("VEGA calls its values typical. The " + ext("https://bdih-download.endress.com/file/9009487bcd8b50cbdabcda1b63c2de4b/BA02247FEN_0625-00.pdf", "Micropilot FMR60B operating instructions") + " say long nozzles must be mapped, and reduced performance should be expected. Emerson recommends 145 mm, 143 mm and 166 mm as the maximum for 2, 3 and 4 inch cones without a purge ring."),
    h2("still", "When does a stilling well help?"),
    p("Emerson recommends a still pipe for heavy foam or turbulence, or to avoid obstructions. VEGA uses one for low dielectric liquids (εr ≤ 1.6) but not for very adhesive products. The two makers' rules differ, so follow the manual for your instrument."),
    twocol([
        ("Still pipe in the tank", "bi-arrow-down-up", [
            "All metal, constant inside diameter and smooth bore (Emerson)",
            "Emerson: holes up to 25 mm, 150 mm apart, on one side, deburred, one above the maximum level",
            "VEGA: holes up to 5 mm, joint gaps up to 0.1 mm, weld beads removed inside",
            "Pipe reaches below the zero level; any ball valve full bore",
        ]),
        ("Bypass chamber", "bi-box-arrow-in-right", [
            "Gaps up to 1 mm and a constant diameter (VEGA)",
            "Antenna diameter matched to the tube",
            "Readings may deviate up to 200 mm near the connecting pipes (VEGA)",
            "Siemens: 40 to 100 mm pipe, vent at the top",
        ]),
    ]),
    p("The " + ext("https://www.instrumentationblog.in/stilling-well-level-measurement/", "stilling well design rules") + " add pipe sizing, slot width and a worked example of the speed correction a radar needs inside a pipe. For sticky or foaming media, our " + link("/guided-wave-radar-level-measurement", "guided wave radar guide") + " covers the contact alternative."),
    h2("echoes", "How do you map out false echoes?"),
    p("False signal suppression records the echoes from fixed objects so the transmitter ignores them. VEGA warns that if the distance you enter is too large, the real level is saved as a false signal."),
    h3("Doing the mapping"),
    p("Siemens says to learn the echo profile with the level below all obstructions, ideally empty, with the agitator running. It sets the mapping range to the measured distance minus 0.5 m. Emerson sets the amplitude threshold at about 10% of the surface echo and not below 150 mV."),
    h3("Low dielectric liquids and buildup"),
    p("The " + ext("https://bdih-download.endress.com/file/005056A5E3831EDABF937E9F86D559C4/TI01302FEN_0720.pdf", "Micropilot FMR60 technical information") + " needs εr of at least 1.9 for liquids. For εr below 2, the FMR60B manual puts the zero point 50 to 80 mm above the tank floor. Air purging is the usual fix for condensation and sticky dust on the antenna."),
    p("Near the antenna there is a zone where the reading cannot be trusted. Emerson's default upper null zone for a 2 inch cone is 0.165 m. The " + ext("https://www.instrumentationblog.in/blocking-distance-radar-ultrasonic-level/", "blocking distance calculator") + " shows how much tank height that costs."),
    h2("faults", "Which fault matches which symptom?"),
    p("Most faults after a radar level installation show up as one of these symptoms. This table combines the troubleshooting sections of the Emerson, VEGA and Siemens manuals."),
    table(["Symptom", "Likely cause", "Fix"],
          [["Reading stuck at full", "Buildup or a disturbance near the antenna", "Clean the antenna, raise the upper null zone"],
           ["Sporadic jumps to 100%", "Changing condensation or dirt on the antenna", "Increase close range suppression"],
           ["Stuck mid range", "Obstruction or misalignment", "Map the false echo, rotate the device about 15° at a time"],
           ["Stuck while the level moves", "Burrs or an obstruction in the nozzle", "Check the nozzle, rotate 90°, run auto false echo suppression"],
           ["Drops to zero near the bottom", "Bottom echo stronger than the surface (εr below 2.5)", "Enable tank bottom projection, check medium and floor settings"],
           ["Wrong above 50%", "Double bounce echo", "Enable double bounce handling"],
           ["Fluctuating reading", "Foam or turbulence", "Increase damping, enable the foam setting"]]),
    p("Once the level is right, the " + ext("https://zentacalculator.com/engineering/vertical-tank-volume/", "vertical tank volume calculator") + " converts it to volume, and our " + link("/tank-strapping-tables-explained", "tank strapping table guide") + " covers irregular tanks. Our " + link("/blog/level-transmitter-calibration-mistakes", "level transmitter calibration mistakes") + " article covers errors after commissioning."),
    h2("faq", "Frequently Asked Questions"),
    faq([
        ("Can I install the radar on an existing manway or long nozzle?", "Often yes, if the nozzle height is inside the maker's table for that antenna. Beyond it, expect to map the nozzle and accept reduced performance, or choose a different antenna."),
        ("Can the transmitter tell me when the antenna is fouling?", "Some can. The Micropilot FMR60 technical information describes buildup detection that can trigger compressed air cleaning of the antenna."),
        ("Is radar better than ultrasonic for this kind of tank?", "Radar is not affected by vapour temperature the way sound is. Our " + link("/radar-vs-ultrasonic-level-measurement", "radar vs ultrasonic guide") + " compares the two in detail."),
    ]),
]
