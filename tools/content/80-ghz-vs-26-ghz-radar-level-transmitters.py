META = {
    "category": "level-measurement-guides",
    "title": "80 GHz vs 26 GHz Radar Level Transmitters",
    "keyword": "80 GHz radar level transmitter",
    "subtitle": "What a higher frequency changes in beam angle, footprint, accuracy and bandwidth, where 26 GHz and lower frequencies still make sense, and how to choose for your vessel",
    "meta_title": "80 GHz vs 26 GHz Radar Level Transmitters",
    "meta_description": "80 GHz vs 26 GHz radar level: beam angle, footprint at 10 m, accuracy, bandwidth, condensation, turbulence and stilling wells, with a selection table.",
    "summary": "How beam angle, footprint, accuracy and bandwidth differ between 80 GHz and 26 GHz radar, and which vessels still suit a lower frequency.",
    "card_title": "80 GHz vs 26 GHz Radar",
    "author": "SWME Technical Staff",
    "published": "2026-12-10",
    "status": "published",
    "sort_order": 17,
    "thumbnail": "thumbnail.webp",
}

_C = "#0c8599"
_T = "#0a5f6d"


def _t(x, y, s, size=12, w="600", fill="#343a40", anchor="middle"):
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{size}" font-weight="{w}" fill="{fill}">{s}</text>'


def _tank(x0, half, title, foot):
    # tank 6 m wide (180 px) and 10 m from antenna to surface (300 px): 30 px per metre, true scale
    cx = x0 + 90
    o = [_t(cx, 22, title, 14, "700", _T),
         f'<rect x="{x0}" y="40" width="180" height="330" fill="#f8f9fa" stroke="#495057" stroke-width="2"/>',
         f'<rect x="{x0 + 2}" y="340" width="176" height="28" fill="#c5f6fa"/>',
         f'<line x1="{x0}" y1="340" x2="{x0 + 180}" y2="340" stroke="{_C}" stroke-width="2"/>',
         f'<rect x="{cx - 10}" y="30" width="20" height="14" fill="#495057"/>',
         f'<polygon points="{cx},44 {cx - half:.1f},340 {cx + half:.1f},340" fill="{_C}" fill-opacity="0.25" stroke="{_C}" stroke-width="1.5"/>',
         f'<line x1="{cx - half:.1f}" y1="352" x2="{cx + half:.1f}" y2="352" stroke="{_T}" stroke-width="2"/>',
         f'<line x1="{cx - half:.1f}" y1="346" x2="{cx - half:.1f}" y2="358" stroke="{_T}" stroke-width="2"/>',
         f'<line x1="{cx + half:.1f}" y1="346" x2="{cx + half:.1f}" y2="358" stroke="{_T}" stroke-width="2"/>',
         _t(cx, 392, foot, 12, "700", _T)]
    return "".join(o)


_diag = (
    _tank(110, 7.9, "80 GHz, 80 mm antenna, 3° beam", "Footprint about 0.52 m")
    + _tank(510, 26.2, "26 GHz, 80 mm antenna, 10° beam", "Footprint about 1.75 m")
    + f'<line x1="60" y1="44" x2="60" y2="340" stroke="#868e96" stroke-width="1.5"/>'
    + f'<line x1="54" y1="44" x2="66" y2="44" stroke="#868e96" stroke-width="1.5"/>'
    + f'<line x1="54" y1="340" x2="66" y2="340" stroke="#868e96" stroke-width="1.5"/>'
    + _t(48, 196, "10 m", 12, "700", "#495057", "end")
    + _t(400, 196, "Same vessel,", 12, "600", "#495057")
    + _t(400, 214, "6 m diameter,", 12, "600", "#495057")
    + _t(400, 232, "drawn to scale", 12, "600", "#495057")
)

BODY = [
    p("An <strong>80 GHz radar level transmitter</strong> and a 26 GHz unit both time a microwave echo from the product surface. "
      "What changes with frequency is how tightly the antenna can focus that energy, how finely the electronics can separate two echoes, "
      "and how the signal copes with water on the antenna. "
      "Our " + link("/level-transmitters", "level transmitters") + " page lists the units we supply."),
    h2("beam", "Beam Angle and Footprint"),
    p("Beam angle depends on two things: frequency and antenna size. Endress+Hauser's white paper on "
      + ext("https://www.us.endress.com/_storage/asset/3767202/storage/master/file/13732586/download/WP01062F24EN0117-Frequency%20and%20Antenna%20Selection%20Effects%20on%20Accuracy%20of%20Free%20Space%20Radar-v002.pdf", "frequency and antenna selection for free space radar")
      + " puts it simply: the lower the frequency and the smaller the antenna, the wider the beam. VEGA gives the numbers. With an 80 mm antenna, a 26 GHz sensor "
      "is limited to about 10°, while its 80 GHz sensor with the same size antenna reaches 3°."),
    p("Those angles turn into a footprint on the liquid. Using the cone width 2 × distance × tan(half angle), our own figures at 10 m are about 0.52 m for 3° "
      "and about 1.75 m for 10°. That matches KROHNE's statement on "
      + ext("https://krohne.com/en/technologies/80-ghz-radar-level-measurement", "80 GHz radar level measurement")
      + " that the 80 GHz beam at 10 m is only about 30% as wide as a 24 GHz beam (0.5 m against 1.75 m)."),
    svg(_diag, "Beam cones of a 3° and a 10° radar at 10 m in a 6 m vessel, drawn to scale. Footprints calculated from the beam angles VEGA quotes for an 80 mm antenna.", 410,
        "Two tanks drawn to scale showing a narrow 3 degree 80 GHz radar beam with a 0.52 m footprint and a wider 10 degree 26 GHz beam with a 1.75 m footprint at 10 m"),
    p("A narrow cone matters most in tall, narrow or crowded vessels. Agitators, heating coils and thermowells can all interfere, and Endress says a narrow 80 GHz beam "
      "avoids most of them while the rest can be mapped out. According to Control Global's report on "
      + ext("https://www.controlglobal.com/measure/level/article/11318576/liquid-radar-level-moves-up-to-80-ghz", "liquid radar moving up to 80 GHz")
      + ", the narrow beam also lets a sensor sit in nozzles or standpipes, or behind a ball valve between sensor and vessel. Hitting the wall costs some energy, but Endress calls that \"often inconsequential\"."),
    dyk("For bulk solids, KROHNE quotes a relative permittivity (Er) of about 1.4 as the lowest value that can still be measured reliably, and says backscatter from fine powders increases at higher frequency. That is one reason 80 GHz has taken over many silo applications, covered in our guide to "
        + link("/level-measurement-in-silos-and-bulk-solids", "level measurement in silos and bulk solids") + "."),
    h2("accuracy", "Accuracy, Bandwidth and Dynamic Range"),
    p("Frequency also changes how sharp the echo is. Endress compares pulse lengths: a 26 GHz pulse is roughly half the length of a 6 GHz pulse, which narrows the reading to a single point. "
      "The same paper gives typical process accuracies, which we have put in the table with the bandwidth and dynamic range figures from KROHNE and Control Global."),
    table(["Property", "6 GHz", "26 GHz (24 GHz band)", "80 GHz"],
          [["Beam angle, 80 mm antenna (VEGA)", "Not quoted", "About 10°", "3°"],
           ["Footprint at 10 m (our calculation)", "Not quoted", "About 1.75 m", "About 0.52 m"],
           ["Typical process accuracy (Endress)", "6 to 10 mm", "2 to 3 mm", "1 mm"],
           ["Sweep bandwidth (KROHNE)", "Not quoted", "2 GHz (24 to 26 GHz)", "4 GHz (78 to 82 GHz)"],
           ["Dynamic range (Control Global, VEGA sensor)", "Not quoted", "96 dB", "120 dB"]]),
    p("Bandwidth sets resolution. KROHNE explains that with 4 GHz, targets 10 cm apart can be told apart, which a 2 GHz sweep cannot do under the same conditions. "
      "VEGA says an 80 GHz unit can read a liquid down to the last millimetre, where a lower frequency radar may see just one echo at low fill and report the tank as empty. "
      "Endress also notes custody transfer and tank gauging work below 0.5 mm. Treat the 120 dB figure with care: it is a vendor claim, and a Pumps &amp; Systems "
      + ext("https://pumpsandsystems.com/through-air-radar-level-measurements-explained", "explanation of through air radar") + " warns that higher sensitivity can also pick up more noise from buildup, condensation and internals, which the software then has to filter."),
    p("Once you have a stable level reading, the " + ext("https://zentacalculator.com/engineering/vertical-tank-volume/", "vertical tank volume calculator")
      + " turns it into a volume for a plain cylinder, and our guide to " + link("/tank-strapping-tables-explained", "tank strapping tables") + " covers vessels that are not."),
    h2("lower", "Where 26 GHz and Lower Frequencies Still Fit"),
    p("Endress makes a point worth keeping in mind: the idea that a higher frequency is always better is \"not necessarily true\". The sources point to a few cases where a lower frequency or a different method deserves a look."),
    rows([
        ("Condensation and buildup", "Water has a dielectric of about 80, so droplets in a horn absorb and scatter energy. Endress says enough condensation can lock the radar in the near zone and cause failure, and VEGA notes that mounting close in small vessels raises the risk of splashing, sublimation and condensation on the antenna face. Endress lists purging the horn with 60 to 70 psi air through a solenoid as the common fix."),
        ("Turbulent surfaces", "Endress says the recognised answer used to be a low frequency radar with a wide beam. Newer algorithms let high frequency units cope, but in Endress's words this is \"not a fix for all applications\"."),
        ("Long range", "Lower frequencies travel farther, according to Endress. Its paper puts high frequency units at ranges of about 100 feet, while VEGA quotes up to 30 m or more for its small 80 GHz antennas."),
        ("Heavy foam", "Pumps &amp; Systems says radar is not always the right answer with rampant foam, because foam can absorb the microwaves. None of our sources says a lower frequency solves this, so consider a contact method such as " + link("/guided-wave-radar-level-measurement", "guided wave radar") + "."),
        ("Stilling wells", "Endress says a horn in a stilling well gives less than its normal accuracy because energy bounces down the pipe. For best accuracy it recommends a planar antenna, and the horn must match the inside diameter of the well."),
    ]),
    p("Mounting matters at any frequency. Endress suggests placing the antenna about one third of the vessel diameter from the wall where possible, and warns that the centre of a domed roof can cause strong secondary reflections. "
      "If the readings go wrong after start up, these " + ext("https://www.instrumentationblog.in/guided-wave-radar-troubleshooting/", "radar level troubleshooting steps")
      + " cover echo curves and false echo mapping, and our comparison of " + link("/radar-vs-ultrasonic-level-measurement", "radar and ultrasonic level measurement") + " explains how the two non contact methods differ."),
    h2("choose", "Choosing an 80 GHz Radar Level Transmitter or a 26 GHz Unit"),
    p("Use this table as a first pass before you check the datasheet of any 80 GHz radar level transmitter or 26 GHz unit against your vessel."),
    table(["Your vessel", "Leaning", "Why"],
          [["Tall, narrow tank with agitator, coils or ladders", "80 GHz", "3° beam with an 80 mm antenna keeps clear of internals"],
           ["Long nozzle, standpipe or isolation ball valve", "80 GHz", "Narrow beam fits nozzles and can look through a ball valve (Control Global)"],
           ["Small tank where the last few millimetres matter", "80 GHz", "4 GHz bandwidth separates echoes 10 cm apart (KROHNE)"],
           ["Silo with fine, low Er powder", "80 GHz", "Better backscatter from fine powders (KROHNE)"],
           ["Heavy condensation on the antenna", "Check either with purge", "Droplets can lock the reading in the near zone (Endress)"],
           ["Stilling well", "Planar antenna", "Horns lose accuracy in a pipe (Endress)"],
           ["Heavy, unpredictable foam", "Consider contact methods", "Foam can absorb microwaves (Pumps &amp; Systems)"]]),
    p("For more background, see our "
      + link("/level", "level measurement products") + " and the wider set of articles on " + ext("https://www.instrumentationblog.in/category/process-instrumentation/level-measurement/", "level measurement principles") + "."),
]
