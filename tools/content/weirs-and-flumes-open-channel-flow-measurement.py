META = {
    "category": "flow-measurement-guides",
    "title": "Open Channel Flow Measurement with Weirs and Flumes",
    "keyword": "open channel flow measurement",
    "subtitle": "How a weir or flume turns a level reading into flow, the USBR equations for V notch, rectangular, Cipolletti and Parshall devices, worked examples in SI units, a weir or flume decision table and the checks that keep readings honest",
    "meta_title": "Open Channel Flow Measurement: Weirs and Flumes",
    "meta_description": "Open channel flow measurement with weirs and flumes: USBR equations, worked V notch, Francis and Parshall examples, submergence limits and troubleshooting.",
    "summary": "How weirs and flumes measure flow in open channels, the head to flow equations from the USBR manual with worked examples, when to choose a flume and how to keep the head reading accurate.",
    "card_title": "Weirs and Flumes for Open Channel Flow",
    "author": "SWME Technical Staff",
    "published": "2026-12-14",
    "status": "published",
    "sort_order": 19,
    "thumbnail": "thumbnail.webp",
}

_C = "#1971c2"
_TX = "#14508a"
_SVG = (
    '<defs><marker id="wa" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">'
    '<path d="M0,0 L10,5 L0,10 z" fill="#495057"/></marker></defs>'
    # upstream water body
    '<path d="M 40 140 L 380 140 C 450 142, 500 152, 522 162 L 522 300 L 40 300 Z" fill="#d0ebff"/>'
    # nappe
    '<path d="M 522 162 C 570 170, 600 220, 612 300 L 588 300 C 580 240, 560 205, 528 192 Z" fill="#a5d8ff"/>'
    # tailwater
    '<rect x="560" y="262" width="200" height="38" fill="#d0ebff"/>'
    # channel bottom
    '<line x1="30" y1="300" x2="770" y2="300" stroke="#495057" stroke-width="4"/>'
    # weir plate
    '<rect x="514" y="190" width="10" height="110" fill="#495057"/>'
    # air under nappe
    '<text x="548" y="255" font-size="12" fill="#495057">air</text>'
    # crest level line
    '<line x1="200" y1="190" x2="514" y2="190" stroke="#868e96" stroke-width="1.5" stroke-dasharray="6 5"/>'
    # head dimension
    '<line x1="230" y1="143" x2="230" y2="187" stroke="#c92a2a" stroke-width="2" marker-start="url(#wa)" marker-end="url(#wa)"/>'
    '<text x="240" y="172" font-size="15" font-weight="700" fill="#c92a2a">H</text>'
    # crest height
    '<line x1="490" y1="193" x2="490" y2="297" stroke="#495057" stroke-width="1.5" marker-start="url(#wa)" marker-end="url(#wa)"/>'
    '<text x="440" y="250" font-size="13" fill="#495057">p at least</text>'
    '<text x="440" y="266" font-size="13" fill="#495057">2 × Hmax</text>'
    # sensor
    f'<rect x="200" y="40" width="60" height="26" rx="4" fill="{_C}"/>'
    '<text x="275" y="58" font-size="13" font-weight="600" fill="#212529">Level sensor</text>'
    f'<line x1="230" y1="66" x2="230" y2="138" stroke="{_C}" stroke-width="2" stroke-dasharray="5 4"/>'
    # distance upstream
    '<line x1="233" y1="330" x2="517" y2="330" stroke="#495057" stroke-width="1.5" marker-start="url(#wa)" marker-end="url(#wa)"/>'
    '<text x="375" y="352" text-anchor="middle" font-size="13" fill="#495057">at least 4 × Hmax upstream (USBR)</text>'
    # labels
    '<text x="520" y="120" text-anchor="middle" font-size="14" font-weight="600" fill="#212529">Sharp crest</text>'
    '<line x1="520" y1="126" x2="520" y2="186" stroke="#868e96" stroke-width="1.2"/>'
    '<text x="660" y="190" text-anchor="middle" font-size="13" fill="#495057">Ventilated nappe</text>'
    '<text x="680" y="245" text-anchor="middle" font-size="13" fill="#495057">Tailwater below crest</text>'
    f'<text x="110" y="120" text-anchor="middle" font-size="14" font-weight="600" fill="{_TX}">Weir pool</text>'
)

BODY = [
    takeaways([
        "In open channel flow measurement, a weir or flume fixes the relationship between upstream water level (head) and flow. The meter is really a level sensor plus that equation.",
        "USBR measures weir head at least 4 times the maximum head upstream of the crest, and Parshall head at two thirds of the converging wall length upstream of the throat.",
        "Head errors grow in flow terms: in our example a 2 mm error is 5.1% of flow at 0.1 m head on a 90 degree V notch, but 1.7% at 0.3 m.",
        "Flumes lose about a quarter of the head a sharp crested weir needs and clear solids themselves; weirs are cheaper and, in the lab, more accurate.",
        "Parshall flumes stay in free flow up to a submergence of 50% to 80% depending on throat width.",
    ]),
    p("Rivers, irrigation canals, storm drains and plant effluent channels have no pipe to clamp a meter on. <strong>Open channel flow measurement</strong> solves this with a primary device that forces a known head to flow relationship, and a level sensor that reads the head. Our " + link("/flowmeters", "flowmeters") + " and " + link("/level-transmitters", "level transmitters") + " cover both halves of that measurement."),
    h2("principle", "How a Weir Turns Level Into Flow"),
    p("A weir is a plate the water flows over. A flume is a shaped channel section that speeds the water up through a throat. In both, open channel flow measurement comes down to the head alone, as long as the device runs free."),
    svg(_SVG, "A sharp crested weir as the USBR Water Measurement Manual describes it: head H read upstream of the drawdown, a crest height of at least twice the maximum head and an air space under the nappe.", 370),
    h3("Where the head is read"),
    p("The USBR " + ext("https://www.usbr.gov/tsc/techreferences/mands/wmm/chap07_05.html", "rules for sharp crested weirs") + " put the head measurement at least four times the maximum head upstream of the crest. Read it closer and drawdown lowers the reading; read it too far upstream and the level no longer relates to the weir."),
    p("Ultrasonic sensors, bubblers and submersible pressure transducers all do this job, as the " + ext("https://www.instrumentationblog.in/open-channel-flow-measurement/", "overview of open channel flow devices") + " explains. A submersible sensor needs barometric correction, which our " + link("/how-submersible-level-transmitters-work", "submersible level transmitter guide") + " covers."),
    h2("equations", "Weir Equations From the USBR Manual"),
    p("USBR publishes these in US units, with Q in ft³/s and head in ft. The metric V notch and Francis forms come from the sources listed in the last column."),
    table(["Weir", "Equation", "Main limits", "Source"],
          [["90° V notch", "Q = 2.49 h<sup>2.48</sup> (ft³/s, ft)", "0.05 to 4.25 ft³/s", ext("https://www.usbr.gov/tsc/techreferences/mands/wmm/chap07_11.html", "USBR 7.11")],
           ["90° V notch, metric", "Q = 1.38 H<sup>2.5</sup> (m³/s, m)", "H from 0.06 to 0.6 m", ext("https://projects.itrcweb.org/bcr-1/Content/Appendix%20D%20Weirs%20Flume%20Size.htm", "ITRC")],
           ["Contracted rectangular (Francis)", "Q = 3.33 h<sup>1.5</sup> (L − 0.2h) (ft³/s, ft)", "h up to about L/3, crest height at least 2 hmax", ext("https://www.usbr.gov/tsc/techreferences/mands/wmm/chap07_09.html", "USBR 7.9")],
           ["Francis, metric", "Q = 1.84 (L − 0.2h) h<sup>1.5</sup> (m³/s, m)", "As above", ext("https://zentacalculator.com/engineering/weir-flow/", "weir flow calculator")],
           ["Cipolletti (trapezoidal)", "Q = 3.367 L h<sup>1.5</sup> (ft³/s, ft)", "h from 0.2 ft to L/3, coefficient within 5%", ext("https://www.usbr.gov/tsc/techreferences/mands/wmm/chap07_12.html", "USBR 7.12")]]),
    p("All sharp crested weirs share the same build rules in USBR chapter 7.5: a crest 0.03 to 0.08 in thick with straight, sharp upstream edges, head above 0.2 ft, tailwater at least 0.2 ft below the crest and a nappe that stays ventilated."),
    h2("examples", "Worked Examples"),
    p("These use the equations above. The " + ext("https://zentacalculator.com/engineering/weir-flow/", "weir flow calculator for V notch and rectangular weirs") + " gives the same results if you want to try other heads."),
    rows([
        ("90° V notch at 0.2 m head", "Q = 1.38 × 0.2<sup>2.5</sup> = 0.0247 m³/s, about 24.7 L/s. At 0.1 m head the flow falls to 4.4 L/s, and at 0.3 m it is 68.0 L/s."),
        ("A 2 mm head error", "At 0.1 m head, reading 0.102 m raises the flow by 5.1%. At 0.3 m the same 2 mm is only 1.7%. USBR's head error table shows the same trend for a 0.01 ft error on a 3 ft weir: 1.0% at 18 ft³/s rising to 7.0% at 1 ft³/s."),
        ("Francis weir, 1 m crest, 0.25 m head", "Q = 1.84 × (1 − 0.05) × 0.25<sup>1.5</sup> = 0.2185 m³/s, or 218.5 L/s. The head is under L/3, the crest must stand at least 0.5 m above the floor and the sensor sits at least 1.0 m upstream."),
        ("Unit check", "0.5 ft is 0.1524 m. The USBR form gives 0.446 ft³/s (12.6 L/s) and the metric form gives about 12.5 L/s, so the two agree."),
    ]),
    h2("flumes", "Parshall and Other Flumes"),
    p("The " + ext("https://www.usbr.gov/tsc/techreferences/mands/wmm/chap08_10.html", "USBR Parshall flume section") + " gives Q = C Ha<sup>n</sup>. A 3 in throat uses C = 0.992 and n = 1.55; a 1 ft throat uses C = 3.95 and n = 1.55; an 8 ft throat uses C = 32.00 and n = 1.61."),
    p("For a 1 ft Parshall flume, Ha of 0.5 ft gives 1.35 ft³/s (38.2 L/s) and Ha of 1.0 ft gives 3.95 ft³/s (111.9 L/s). Ha is read two thirds of the converging wall length upstream of the throat, as the " + ext("https://www.instrumentationblog.in/parshall-flume-open-channel-flow/", "Parshall flume formula guide") + " shows."),
    h3("Submergence"),
    p("Free flow holds while the ratio of downstream head Hb to Ha stays under 50% for 1 to 3 in throats, 60% for 6 to 9 in, 70% for 1 to 8 ft and 80% for 8 to 50 ft. For the 1 ft flume above at Ha of 1.0 ft, Hb must stay under 0.7 ft."),
    p("Past that limit the free flow equation " + ext("https://openchannelflow.com/flumes/parshall-flumes/submergence", "increasingly overstates the flow") + ". USBR adds 4% to 20% uncertainty for submerged readings and calls corrections above 90% unreliable."),
    h3("Other shapes"),
    p("USBR " + ext("https://www.usbr.gov/tsc/techreferences/mands/wmm/chap08_03.html", "chapter 8.3") + " says H flumes should not be submerged more than 30%. Palmer Bowlus flumes fit inside partly full pipes, and trapezoidal flumes sit flush with the channel floor so sediment passes."),
    h2("choose", "Weir or Flume for Open Channel Flow Measurement"),
    p("Openchannelflow's " + ext("https://www.openchannelflow.com/blog/selecting-a-primary-device-part-1-choosing-between-a-weir-and-a-flume", "guide to choosing a primary device") + " sets out the trade offs below."),
    table(["Factor", "Sharp crested weir", "Flume"],
          [["Head loss", "Needs a drop; tailwater 6 in below the crest", "About one quarter of a weir's"],
           ["Solids", "Collects them; generally ruled out for raw wastewater", "Self cleaning"],
           ["Accuracy", "About 2% in the lab", "2% to 5% for H and trapezoidal, 3% to 5% for Parshall, 4% to 6% for Palmer Bowlus"],
           ["In the field", "About 10% for either type", "About 10% for either type"],
           ["Cost", "Lower", "Higher to build and install"],
           ["Approach", "Long straight run and a calm pool", "Tolerates submergence much better"]]),
    h2("drift", "When the Readings Drift"),
    p("USBR's notes on " + ext("https://www.usbr.gov/tsc/techreferences/mands/wmm/chap05_11.html", "head measurement errors") + " and " + ext("https://www.usbr.gov/tsc/techreferences/mands/wmm/chap07_18.html", "weir maintenance") + " point to a short list of checks for open channel flow measurement."),
    checklist([
        ("Crest", "Look for nicks and dents. Even small ones reduce accuracy."),
        ("Pool", "Clear weeds and sediment from the approach pool and any stilling well."),
        ("Zero", "Check that the gauge zero matches the crest. Water ponded level with the crest is a quick reference."),
        ("Submergence", "Check for backwater from downstream that floods the crest or the flume outlet."),
        ("Ultrasonic sensor", "Wind, foam, turbulence, sun on the sensor and echoes off flume walls all upset it. The " + ext("https://zentacalculator.com/engineering/ultrasonic-level/", "ultrasonic level calculator") + " shows that sound speed changes about 0.17% per °C, so a 20 °C error is about 3.5% of distance."),
    ]),
    p("Our " + link("/blog/flow-meter-incorrect-readings-causes-fixes", "guide to incorrect flow meter readings") + " and " + link("/types-of-flow-meters", "flow meter types overview") + " help when a closed pipe meter is the better option."),
    h2("faq", "Frequently Asked Questions"),
    faq([
        ("Can I use a radar sensor instead of an ultrasonic one?", "Yes, any level sensor that reads the head at the right point works. Radar avoids the temperature effect on sound speed but still needs a clear view of the surface."),
        ("How accurate is open channel flow measurement in practice?", "Openchannelflow puts field accuracy at about 10%, against 2% to 6% in the lab. The difference is mostly installation, head reading and maintenance."),
        ("Can a weir measure raw sewage?", "It is generally ruled out, because solids collect behind the plate. A flume is the usual choice; treated effluent is the exception where weirs are common."),
    ]),
]
