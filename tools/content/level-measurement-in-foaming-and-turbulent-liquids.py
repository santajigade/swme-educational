META = {
    "category": "level-measurement-guides",
    "title": "Level Measurement in Foaming and Turbulent Liquids",
    "keyword": "level measurement in foaming liquids",
    "subtitle": "What foam and an agitated surface do to ultrasonic, radar, guided wave radar, hydrostatic and capacitance sensors, still pipe rules, and how to measure the foam itself",
    "meta_title": "Level Measurement in Foaming and Turbulent Liquids",
    "meta_description": "Level measurement in foaming liquids and agitated tanks: how foam affects ultrasonic, radar, GWR, hydrostatic and capacitance sensors, and still pipe rules.",
    "summary": "How foam and turbulence affect ultrasonic, radar, guided wave radar, hydrostatic and capacitance level sensors, with still pipe rules and foam detection.",
    "card_title": "Level Measurement in Foaming and Turbulent Liquids",
    "author": "SWME Technical Staff",
    "published": "2026-12-26",
    "status": "published",
    "sort_order": 25,
    "thumbnail": "thumbnail.webp",
}

_C = "#0c8599"
_TX = "#0a5f6d"


def _bubbles():
    out = []
    for row, y in enumerate((188, 202, 216)):
        for i in range(17):
            x = 212 + i * 22 + (11 if row % 2 else 0)
            if x < 590 and not 515 < x < 565:
                out.append(f'<circle cx="{x}" cy="{y}" r="7" fill="#ffffff" stroke="#99e9f2" stroke-width="1.5"/>')
    return "".join(out)


_SVG = (
    '<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto">'
    f'<path d="M0,0 L10,5 L0,10 z" fill="{_TX}"/></marker></defs>'
    # tank
    + '<rect x="200" y="90" width="400" height="300" fill="#ffffff" stroke="#495057" stroke-width="3"/>'
    + f'<rect x="202" y="225" width="396" height="163" fill="#c5f6fa"/>'
    + f'<rect x="202" y="180" width="396" height="45" fill="#e3fafc"/>' + _bubbles()
    + '<text x="400" y="320" text-anchor="middle" font-size="13" fill="#0a5f6d">Liquid</text>'
    # ultrasonic
    + '<rect x="235" y="62" width="50" height="28" rx="4" fill="#f1f3f5" stroke="#495057" stroke-width="2"/>'
    + '<text x="260" y="54" text-anchor="middle" font-size="12" font-weight="700" fill="#212529">Ultrasonic</text>'
    + "".join(f'<path d="M{245 - k*4},{105 + k*20} Q260,{115 + k*20} {275 + k*4},{105 + k*20}" fill="none" stroke="#868e96" stroke-width="2"/>' for k in range(4))
    + '<text x="260" y="176" text-anchor="middle" font-size="22" font-weight="700" fill="#c92a2a">×</text>'
    # 80 GHz radar
    + '<rect x="375" y="62" width="50" height="28" rx="4" fill="#f1f3f5" stroke="#495057" stroke-width="2"/>'
    + '<text x="400" y="54" text-anchor="middle" font-size="12" font-weight="700" fill="#212529">80 GHz radar</text>'
    + f'<polygon points="392,90 408,90 418,180 382,180" fill="{_C}" fill-opacity="0.18" stroke="{_C}"/>'
    # GWR
    + '<rect x="505" y="62" width="50" height="28" rx="4" fill="#f1f3f5" stroke="#495057" stroke-width="2"/>'
    + '<text x="530" y="54" text-anchor="middle" font-size="12" font-weight="700" fill="#212529">Guided wave</text>'
    + '<line x1="530" y1="90" x2="530" y2="375" stroke="#495057" stroke-width="4"/>'
    + f'<line x1="542" y1="110" x2="542" y2="222" stroke="{_TX}" stroke-width="2" marker-end="url(#ah)"/>'
    + f'<line x1="552" y1="220" x2="552" y2="112" stroke="{_TX}" stroke-width="2" marker-end="url(#ah)"/>'
    # hydrostatic at bottom
    + '<rect x="160" y="360" width="40" height="20" fill="#adb5bd" stroke="#495057" stroke-width="2"/>'
    + '<rect x="110" y="345" width="50" height="50" rx="6" fill="#f1f3f5" stroke="#495057" stroke-width="2"/>'
    + '<text x="135" y="375" text-anchor="middle" font-size="11" font-weight="700" fill="#212529">P</text>'
    # side labels
    + '<text x="20" y="196" font-size="12" fill="#212529">Foam layer:</text>'
    + '<text x="20" y="212" font-size="12" fill="#212529">mostly gas</text>'
    + '<text x="20" y="300" font-size="12" fill="#212529">Hydrostatic:</text>'
    + '<text x="20" y="316" font-size="12" fill="#212529">foam has little</text>'
    + '<text x="20" y="332" font-size="12" fill="#212529">effect on it</text>'
    + '<text x="612" y="120" font-size="12" fill="#212529">Ultrasonic: foam</text>'
    + '<text x="612" y="136" font-size="12" fill="#212529">absorbs the echo</text>'
    + '<text x="612" y="168" font-size="12" fill="#212529">Radar: thick foam</text>'
    + '<text x="612" y="184" font-size="12" fill="#212529">weakens the signal</text>'
    + '<text x="612" y="236" font-size="12" fill="#212529">Guided wave: foam</text>'
    + '<text x="612" y="252" font-size="12" fill="#212529">looks like airspace,</text>'
    + '<text x="612" y="268" font-size="12" fill="#212529">pulse returns from</text>'
    + '<text x="612" y="284" font-size="12" fill="#212529">the liquid surface</text>'
)

BODY = [
    takeaways([
        "Foam is mostly gas, so it absorbs ultrasonic echoes and weakens radar, while hydrostatic sensors barely notice it.",
        "Guided wave radar treats foam as extra airspace and is the usual answer for heavy foam, provided the probe can be fitted around mixers and coils.",
        "A still pipe or bypass chamber calms the surface; for non contacting radar keep holes at 25 mm or less, at least 150 mm apart, on one side only.",
        "If you need the foam height as well as the liquid level, pair two technologies or use a radar with a foam index output.",
    ]),
    p("Agitators, aeration and gas injection all make foam, and foam fools many level instruments. <strong>Level measurement in foaming liquids</strong> and turbulent tanks comes down to what each type of " + link("/level-transmitters", "level transmitter") + " actually responds to."),

    h2("physics", "Why Foam and Turbulence Upset Readings"),
    svg(_SVG, "What each sensor sees in a foaming tank: the ultrasonic echo is absorbed by foam, 80 GHz radar can lose signal in thick foam, guided wave radar treats foam as airspace and reflects from the liquid, and a hydrostatic sensor reads the liquid head only.", 400),
    p("VEGA's " + ext("https://www.vega.com/en-us/company/blog/2019/us-whitepaper-accurate-level-measurements-for-foamy-applications?amp=true", "white paper on foamy applications") + " puts it simply: when liquids are agitated or mixed with gases, foam is inevitable. Foam is mostly gas, held in thin liquid films."),
    p("A churning surface scatters signals as well. VEGA notes that turbulent surfaces disrupt ultrasonic accuracy, while radar copes better."),

    h2("sensors", "Sensor by Sensor"),
    h3("Ultrasonic"),
    p("Endress+Hauser's " + ext("https://www.us.endress.com/_storage/asset/1149160/storage/master/file/7754232/download/WP01012F24EN0215%20Basics%20of%20continuous%20level%20measurement%20.pdf", "level measurement basics") + " says foam can absorb the acoustic signal so that no echo returns. Our " + link("/radar-vs-ultrasonic-level-measurement", "radar vs ultrasonic guide") + " covers the wider comparison."),
    h3("Non contacting radar"),
    p("At 80 GHz the beam can be as narrow as 3°, and the wavelength is 3.5 to 4.0 mm. VEGA still warns that no radar or ultrasonic device is a match for thick foam. Endress+Hauser adds that foam is hard for radar to tell apart from the surface."),
    h3("Guided wave radar"),
    p("The pulse runs down a probe at about 1.2 GHz, and the instrument sees foam as additional airspace. The probe must be immersed, so mixers and heating coils can block it. Coating on the probe distorts reflections; see our " + link("/guided-wave-radar-level-measurement", "guided wave radar guide") + "."),
    h3("Hydrostatic and capacitance"),
    p("A pressure sensor at the bottom reads liquid head, and foam has little to no effect on it, as long as density stays constant. Capacitance can be calibrated to track the foam itself, but foam changes the dielectric seen by the probe."),

    h2("decision", "A Decision Table for Level Measurement in Foaming Liquids"),
    table(["Technology", "Heavy foam", "Agitated surface", "Watch out for"], [
        ["Ultrasonic", "Echo absorbed, may be lost", "Accuracy suffers", "Temperature and vapour change the speed of sound"],
        ["80 GHz radar", "Thick foam can defeat it; a foam index is possible", "Copes better than ultrasonic", "Condensation on the antenna"],
        ["Guided wave radar", "Sees foam as airspace", "Stable", "Probe coating, room around mixers"],
        ["Hydrostatic or DP", "Little or no effect", "No figure given by the sources", "Density changes"],
        ["Capacitance", "Can be set to detect foam", "No figure given by the sources", "Buildup, changing dielectric"],
    ]),
    p("Use the " + ext("https://zentacalculator.com/engineering/hydrostatic-pressure/", "hydrostatic pressure calculator") + " to work out the pressure your liquid height produces, which sets the transmitter range. Our " + link("/hydrostatic-level-measurement-in-open-tanks", "hydrostatic level guide") + " covers the density correction."),

    h2("calm", "Calming the Surface: Still Pipes and Chambers"),
    p("Emerson's " + ext("https://d1-live.emerson.com/documents/automation/technical-note-best-practices-for-using-radar-in-still-pipes-chambers-en-89362.pdf", "technical note on radar in still pipes") + " says a pipe isolates the transmitter from agitation, flow and foam, and gives a stronger surface echo. Its limits differ by technology."),
    table(["Rule", "Non contacting radar", "Guided wave radar"], [
        ["Hole size", "Up to 25 mm", "6 mm minimum, up to half the pipe diameter or 100 mm"],
        ["Hole layout", "One side only, at least 150 mm apart, one hole above the maximum level", "Anywhere around the pipe; spacing does not matter"],
        ["Pipe", "All metal, constant inside diameter, 2 or 3 inch preferred", "Slots under 300 mm long and 40 mm wide"],
        ["Alignment", "Antenna within 1° of vertical", "Probe kept clear of the tank wall"],
    ]),
    p("For ultrasonic sensors, APG's " + ext("https://apgsensors.com/the-art-of-the-stilling-well-blog/", "stilling well practices") + " call for a smooth bore with no joints, a 1/4 inch vent hole inside the blanking distance, and 4 to 6 holes of 1/4 inch near the bottom. A " + link("/bypass-chambers-for-level-instruments", "bypass chamber") + " does the same job outside the vessel."),

    h2("install", "Installation Details"),
    rows([
        ("Agitated vessels", "Endress+Hauser says FMCW radar never loses touch with the material, which makes it better for agitated vessels. A free space radar with a 4 inch horn has a beam of about 8°."),
        ("Blending tanks", "Emerson's " + ext("https://emerson.com/documents/automation/article-get-most-from-your-level-measurement-cpp-en-5887318.pdf", "level measurement article") + " recommends non contacting radar but says success depends on the turbulence; a bypass or stilling well can isolate the surface."),
        ("Guided wave probes", "About 80% of the pulse energy stays within 8 inches of the probe. Low dielectric liquids often need coaxial probes, and chambers need enough diameter and venting to avoid dead zones."),
        ("Condensation", "VEGA notes that shorter wavelengths are more sensitive to condensation, and software can ignore echoes that return too quickly."),
    ]),

    h2("foam", "Measuring the Foam Itself"),
    rows([
        ("Foam index", "In a wastewater case described by " + ext("https://www.wwdmag.com/wastewater-treatment/article/55352205/proactive-foam-control-in-wastewater-treatment-using-high-frequency-radar-sensors", "Water and Wastes Digest") + ", an 80 GHz radar tracked lost signal strength as a foam index, sent out as 4 to 20 mA or a switch."),
        ("Two sensors", "The same plant paired that radar with hydrostatic sensors so the liquid level was recorded independently of the foam."),
        ("Point level", "VEGA notes that a " + link("/vibrating-fork-level-switch-working-principle", "vibrating fork switch") + " ignores foam and only switches when it touches the liquid underneath."),
    ]),
    p("VEGA's advice on level measurement in foaming liquids is that one or even two technologies may be needed to hold the liquid level and prevent foam overs. More background is in these " + ext("https://www.instrumentationblog.in/category/process-instrumentation/level-measurement/", "level measurement articles") + "."),

    h2("faq", "Frequently Asked Questions"),
    faq([
        ("Will an antifoam dose fix my radar reading?", "It may reduce the foam, but plan the instrument for the worst case. VEGA's guidance for extreme foaming is guided wave radar rather than relying on the foam staying thin."),
        ("Why does my reactor radar read well one batch and badly the next?", "Emerson notes that vapour, foam and turbulence are usually present in reactors, and some radars report signal quality to flag foam or a dirty antenna. Trend that value against the batch phase."),
        ("Is a 26 GHz radar worse in foam than 80 GHz?", "The sources we read give no direct foam comparison. Our " + link("/80-ghz-vs-26-ghz-radar-level-transmitters", "80 GHz vs 26 GHz guide") + " covers beam angle and other differences."),
    ]),
]
