META = {
    "category": "pressure-measurement-guides",
    "title": "Bourdon Tube vs Diaphragm vs Capsule Pressure Elements",
    "keyword": "pressure measuring elements",
    "subtitle": "Ranges, media, overload safety, accuracy and temperature effects of the three elastic elements inside mechanical pressure gauges, with three worked selections",
    "meta_title": "Bourdon Tube vs Diaphragm vs Capsule Elements",
    "meta_description": "Bourdon tube, diaphragm and capsule pressure measuring elements compared: ranges from 2.5 mbar to 6,000 bar, media, overload safety, accuracy and selection.",
    "summary": "How the Bourdon tube, diaphragm and capsule elements work, the pressure range and media each suits, overload safety, accuracy, temperature error and how to pick one.",
    "card_title": "Bourdon vs Diaphragm vs Capsule",
    "author": "SWME Technical Staff",
    "published": "2026-12-17",
    "status": "published",
    "sort_order": 21,
    "thumbnail": "thumbnail.webp",
}

_C = "#5f3dc4"
_TX = "#3b2a8c"
_M = "\u2212"


def _x(bar):
    import math
    # log axis from 0.001 bar (1 mbar) to 10,000 bar mapped to 150..750
    return 150 + (math.log10(bar) + 3) * 600 / 7


def _bar(y, name, lo, hi, lo_t, hi_t, col, note):
    return (f'<text x="20" y="{y + 20}" font-size="14" font-weight="700" fill="{_TX}">{name}</text>'
            f'<rect x="{_x(lo):.0f}" y="{y}" width="{_x(hi) - _x(lo):.0f}" height="30" rx="4" fill="{col}"/>'
            f'<text x="{_x(lo) - 6:.0f}" y="{y + 20}" text-anchor="end" font-size="12" fill="#212529">{lo_t}</text>'
            f'<text x="{_x(hi) + 6:.0f}" y="{y + 20}" font-size="12" fill="#212529">{hi_t}</text>'
            f'<text x="{(_x(lo) + _x(hi)) / 2:.0f}" y="{y + 48}" text-anchor="middle" font-size="12" fill="#495057">{note}</text>')


_TICKS = "".join(
    f'<line x1="{_x(v):.0f}" y1="60" x2="{_x(v):.0f}" y2="300" stroke="#e9ecef"/>'
    f'<text x="{_x(v):.0f}" y="318" text-anchor="middle" font-size="12" fill="#868e96">{t}</text>'
    for v, t in ((0.001, "1 mbar"), (0.01, "10 mbar"), (0.1, "100 mbar"), (1, "1 bar"),
                 (10, "10 bar"), (100, "100 bar"), (1000, "1,000 bar"), (10000, "10,000 bar")))

_SVG = (
    f'<text x="400" y="32" text-anchor="middle" font-size="15" font-weight="700" fill="{_TX}">Full scale ranges by element (logarithmic scale)</text>'
    + _TICKS
    + _bar(80, "Capsule", 0.0025, 0.6, "2.5 mbar", "600 mbar", "#d0bfff", "Dry gases")
    + _bar(160, "Diaphragm", 0.025, 25, "25 mbar", "25 bar", "#b197fc", "Liquids and gases, including viscous and crystallising media")
    + _bar(240, "Bourdon tube", 0.6, 6000, "0.6 bar", "6,000 bar", "#9775fa", "Media that are not crystallising or highly viscous")
    + '<text x="400" y="345" text-anchor="middle" font-size="12" fill="#495057">Ranges as listed in one manufacturer\'s comparison table. Its product pages quote</text>'
    + '<text x="400" y="361" text-anchor="middle" font-size="12" fill="#495057">16 mbar to 40 bar for diaphragms and up to 7,000 bar for Bourdon tubes.</text>'
)

BODY = [
    takeaways([
        "Of the three pressure measuring elements, the capsule covers the lowest range, about 2.5 to 600 mbar, and suits dry gases only.",
        "Diaphragm elements cover about 25 mbar to 25 bar, handle viscous, crystallising and dirty media, and are normally overload safe to 3 or 5 times full scale.",
        "Bourdon tubes cover about 0.6 to 6,000 bar for liquids and gases that are not crystallising or highly viscous.",
        "A standard capsule gauge only tolerates 1.3 times full scale, against 3 or 5 times for a standard diaphragm gauge.",
    ]),
    p("Each dial gauge in our " + link("/pressure-gauges", "pressure gauges") + " range has one of three elastic <strong>pressure measuring elements</strong> behind its pointer: a Bourdon tube, a diaphragm or a capsule. The pressure range and the medium decide which one you want, and the overload you expect decides the rest."),
    h2("ranges", "Which range does each element cover?"),
    svg(_SVG, "Full scale ranges for capsule, diaphragm and Bourdon tube elements on a logarithmic pressure axis, from 2.5 mbar to 6,000 bar.", 375),
    p("The ranges of the three pressure measuring elements overlap, so between 25 and 600 mbar either a capsule or a diaphragm can work, and between 0.6 and 25 bar a diaphragm or a Bourdon tube. In those bands the medium and the overload decide."),
    p("The figures come from a " + ext("https://blog.wika.com/us/knowhow/what-is-a-diaphragm-pressure-gauge-and-how-does-it-work/", "comparison of diaphragm, capsule and Bourdon gauges") + ". The same maker's " + ext("https://www.wika.com/en-en/pressuregauge", "pressure gauge overview") + " lists 16 mbar to 40 bar for diaphragm gauges and 0.6 to 7,000 bar for Bourdon tubes, so check the datasheet of the model you buy."),
    h2("how", "How does each element move the pointer?"),
    rows([
        ("Bourdon tube", "A C shaped, helical or spiral tube straightens slightly as pressure rises. The free end drives a pinion through a link, or on direct drive designs turns the pointer shaft itself. The process medium fills the tube."),
        ("Diaphragm", "A thin corrugated metal disc is clamped between an upper and a lower flange. Its deflection pushes a rod that turns the movement, and the diaphragm can rest against the upper flange, which is where its overload safety comes from."),
        ("Capsule", "Two corrugated discs are joined at the rim with a pressure tight seal. Pressure fed into the capsule makes it expand, and the movement carries that to the pointer. The inlet is narrow, which is one reason capsules are kept to dry gas."),
    ]),
    p("Bourdon tube gauges are covered by EN 837 Part 1, which the " + ext("https://knowledge.bsigroup.com/products/pressure-gauges-bourdon-tube-pressure-gauges-dimensions-metrology-requirements-and-testing?version=standard", "BSI listing for EN 837 Part 1") + " describes as circular, spiral or coiled tubes, nominal sizes 40 to 250 and ranges up to 1,600 bar. Capsule gauges are built to EN 837 Part 3.", "Our guide on " + link("/how-to-select-a-pressure-gauge", "how to select a pressure gauge") + " walks through the Bourdon movement step by step."),
    h2("compare", "Pressure measuring elements compared"),
    table(["Point", "Bourdon tube", "Diaphragm", "Capsule"],
          [["Typical range", "0.6 to 6,000 bar", "25 mbar to 25 bar", "2.5 to 600 mbar"],
           ["Media", "Liquids and gases that do not crystallise and are not highly viscous", "All liquids and gases, including aggressive, viscous, crystallising and dirty media", "Dry gases; the standard copper beryllium capsule needs gas that does not attack copper alloys"],
           ["Overload safety", "No figure published in the sources read", "3 or 5 times full scale as standard; special versions to 400 bar", "1.3 times full scale as standard; 10 times as an option"],
           ["Accuracy classes", "Down to 0.1, 0.25 or 0.6 on precision models", "Down to 0.1, 0.25 or 0.6 on precision models", "0.1 to 2.5; class 1.6 on a standard catalogue model"],
           ["Process connection", "Threaded", "Threaded or flanged, including open flanges for viscous media", "Threaded, G 1/4 B on 63 mm and G 1/2 B on 80 to 100 mm gauges"]]),
    p("Overload and connection data for capsules come from a " + ext("https://issuu.com/kaptinvimes/docs/ae-ch09-pressure-gauges/6", "capsule gauge catalogue page") + ". To see what a class means in bar at your reading, the " + ext("https://zentacalculator.com/engineering/instrument-accuracy/", "instrument accuracy calculator") + " converts percent of span into an error band."),
    h2("choose", "Which element fits your duty?"),
    h3("Filter monitoring on a 0 to 400 mbar air line"),
    p("This sits inside both the capsule and the diaphragm range. Dry air at low pressure is the job the maker lists for capsule gauges, along with laboratory, vacuum and medical work, so a capsule is the cheaper fit unless the line can spike above 1.3 times full scale."),
    h3("A crystallising liquid at 0 to 10 bar"),
    p("A Bourdon tube is a poor fit because the medium has to enter the tube. A diaphragm gauge keeps the product on the wetted side of the disc, and an open flange version also handles highly viscous and contaminated media.", "Larger diaphragms (160 mm) are used for ranges of 250 mbar and below, smaller ones (100 mm) above that."),
    h3("A hydraulic line at 0 to 400 bar"),
    p("Only the Bourdon tube reaches this range. Clean hydraulic oil suits it, and a liquid filled case helps where there is heavy pulsation or vibration, which our comparison of " + link("/liquid-filled-vs-dry-pressure-gauges", "liquid filled and dry gauges") + " covers."),
    h3("When the medium rules out all three"),
    p("A Bourdon gauge can also sit behind one of our " + link("/diaphragm-seals", "diaphragm seals") + ", which keeps the medium out of the tube. The same maker notes that such a seal assembly only measures down to about 0.6 bar and needs a fill liquid. The " + link("/diaphragm-seals-explained", "diaphragm seals guide") + " covers the trade offs."),
    h2("errors", "Where do these gauges go wrong?"),
    mistakes([
        ("Overpressuring a capsule.", "The standard capsule catalogue model allows a static load of full scale, a dynamic load of 0.9 times full scale and overload of 1.3 times full scale. A 0 to 100 mbar capsule on a line that can reach 200 mbar needs the 10 times overload option or a different element."),
        ("Ignoring temperature on low ranges.", "The same capsule model shifts by about 0.6% of full scale per 10 K. If the gauge sits 20 K away from its reference temperature, a 0 to 100 mbar gauge reads about 1.2 mbar off, close to its class 1.6 limit of 1.6 mbar."),
        ("Reading class as percent of reading.", "Accuracy class is a percent of the span. Class 1.0 on a 0 to 100 bar gauge means plus or minus 1 bar anywhere on the dial, which our guide to " + link("/pressure-gauge-accuracy-classes-explained", "pressure gauge accuracy classes") + " explains in full."),
        ("Choosing pressure measuring elements on range alone.", "The overlap bands mean two elements often fit the range. The medium and the worst case overload then settle it."),
        ("Putting liquid into a capsule.", "The catalogue model is for gaseous, dry media at up to 60 °C. Wet or hot gas belongs on a diaphragm gauge."),
    ]),
    p("More background on elastic elements and electronic sensors is in this collection of " + ext("https://www.instrumentationblog.in/category/process-instrumentation/pressure-measurement/", "pressure measurement articles") + "."),
    h2("faq", "Frequently Asked Questions"),
    faq([
        ("Can a capsule gauge read vacuum?", "Yes. The catalogue lists vacuum and compound ranges alongside 0 to 25 mbar up to 0 to 1,000 mbar, with overpressure protection available. For deeper vacuum, see our guide to " + link("/vacuum-gauge-types-explained", "vacuum gauge types") + "."),
        ("Are absolute pressure gauges built on these elements?", "Yes. The maker lists absolute pressure gauges with capsule or diaphragm elements from 0 to 25 mbar absolute up to 0 to 25 bar absolute, in accuracy classes 0.6 to 2.5."),
        ("Does EN 837 Part 1 cover gauges with electrical contacts?", "No. The BSI listing states that Part 1 does not apply to pressure gauges with electrical contacts."),
        ("Does a diaphragm gauge need a fill liquid like a seal?", "No. The diaphragm acts on the movement directly, so there is no system fill, though the case can be dry or liquid filled. The drawback is fewer connection options and no remote mounting. For two pressures at once, see our " + link("/differential-pressure-gauges", "differential pressure gauges") + "."),
    ]),
]
