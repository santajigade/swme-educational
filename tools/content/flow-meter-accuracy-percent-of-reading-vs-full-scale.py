META = {
    "category": "flow-measurement-guides",
    "title": "Flow Meter Accuracy: Percent of Reading vs Percent of Full Scale",
    "keyword": "flow meter accuracy",
    "subtitle": "How percent of reading, percent of full scale and combined specifications turn into real error at your flow rate, with worked examples, zero stability, the DP square root effect and the VDI/VDE 3513 rule for variable area meters",
    "meta_title": "Flow Meter Accuracy: % of Reading vs % of Full Scale",
    "meta_description": "Flow meter accuracy explained: percent of reading vs full scale, combined specs, Coriolis zero stability, DP square root error, rotameter classes and examples.",
    "summary": "Why two meters with the same 1% accuracy can differ tenfold at low flow, and how to turn any datasheet figure into the error at your own flow rate.",
    "card_title": "Flow Meter Accuracy: % of Reading vs % FS",
    "author": "SWME Technical Staff",
    "published": "2026-12-03",
    "status": "published",
    "sort_order": 12,
    "thumbnail": "thumbnail.webp",
    "infographic": {
        "layout": "steps",
        "title": "From Datasheet Figure to Real Flow Error",
        "alt": "Infographic in four steps showing how to turn a flow meter accuracy figure into the error at your flow rate: read the basis, convert to units, divide by your flow, then add installation and signal chain errors",
        "steps": [
            ["Read the basis", "Is the figure a percent of reading, of full scale, of span, or a mix of both?"],
            ["Convert to units", "1% of a 100 L/min full scale is ±1 L/min at every flow rate."],
            ["Divide by your flow", "At 10 L/min that ±1 L/min becomes ±10% of reading."],
            ["Add the rest of the loop", "Transmitter, input card and installation add to the meter's own figure."],
        ],
    },
}

_C = "#1971c2"
_T = "#14508a"


def _t(x, y, s, size=13, w="700", fill=_T, anchor="middle"):
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{size}" font-weight="{w}" fill="{fill}">{s}</text>'


# x: flow 10% at 110, 100% at 730. y: 0% error at 300, 10% at 60 (24 px per %)
def _px(q):
    return 110 + (q - 10) * (620 / 90)


def _py(e):
    return 300 - e * 24


def _curve(fn, col, dash=""):
    pts = " ".join(f"{_px(q):.1f},{_py(fn(q)):.1f}" for q in range(10, 101, 2))
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<polyline points="{pts}" fill="none" stroke="{col}" stroke-width="3"{d}/>'


_diag = (
    "".join(f'<line x1="110" y1="{_py(e):.0f}" x2="730" y2="{_py(e):.0f}" stroke="#e9ecef" stroke-width="1"/>'
            + _t(100, _py(e) + 4, f"{e}%", 12, "600", "#495057", "end") for e in range(0, 11, 2))
    + "".join(f'<line x1="{_px(q):.0f}" y1="300" x2="{_px(q):.0f}" y2="308" stroke="#495057" stroke-width="1.5"/>'
              + _t(f"{_px(q):.0f}", 324, f"{q}%", 12, "600", "#495057") for q in (10, 20, 40, 60, 80, 100))
    + '<line x1="110" y1="300" x2="730" y2="300" stroke="#495057" stroke-width="1.5"/>'
    + '<line x1="110" y1="60" x2="110" y2="300" stroke="#495057" stroke-width="1.5"/>'
    + _t(420, 348, "Flow rate, percent of full scale", 13, "700", "#495057")
    + f'<text x="28" y="180" text-anchor="middle" font-size="13" font-weight="700" fill="#495057" transform="rotate(-90 28 180)">Error, percent of reading</text>'
    + _curve(lambda q: 100 / q, "#c92a2a")
    + _curve(lambda q: 0.75 + 25 / q, "#e67700", "8,5")
    + _curve(lambda q: 1.0, _C)
    # legend
    + '<rect x="470" y="72" width="250" height="88" rx="8" fill="#ffffff" stroke="#dee2e6" stroke-width="1"/>'
    + '<line x1="484" y1="94" x2="520" y2="94" stroke="#c92a2a" stroke-width="3"/>'
    + _t(530, 99, "1% of full scale", 13, "700", "#c92a2a", "start")
    + '<line x1="484" y1="118" x2="520" y2="118" stroke="#e67700" stroke-width="3" stroke-dasharray="8,5"/>'
    + _t(530, 123, "VDI/VDE 3513 class 1", 13, "700", "#a35400", "start")
    + f'<line x1="484" y1="142" x2="520" y2="142" stroke="{_C}" stroke-width="3"/>'
    + _t(530, 147, "1% of reading", 13, "700", _T, "start")
    + _t(_px(10) + 8, _py(10) + 4, "10%", 12, "700", "#c92a2a", "start")
    + _t(_px(10) + 8, _py(3.25) - 6, "3.25%", 12, "700", "#a35400", "start")
)

_embed = (
    '<div class="my-4"><iframe src="https://zentacalculator.com/embed/engineering/instrument-accuracy/" '
    'title="Instrument Accuracy Calculator (% of Span vs % of Reading)" width="100%" height="640" loading="lazy" '
    'style="border:1px solid #e2e5ee;border-radius:12px;max-width:720px;"></iframe>'
    '<p>' + ext_nf("https://zentacalculator.com/engineering/instrument-accuracy/", "Instrument Accuracy Calculator (% of Span vs % of Reading)")
    + ' by ' + ext_nf("https://zentacalculator.com/", "Zenta Calculator") + '</p></div>'
)

BODY = [
    takeaways([
        "Percent of full scale gives a fixed error in flow units, so the error as a share of the reading grows as flow falls. Percent of reading stays the same share at every flow in the rated range.",
        "1% of full scale on a 100 L/min meter is ±1 L/min everywhere, which is ±10% of reading at 10 L/min.",
        "Many datasheets combine both, such as 1.0% of reading plus 0.2% of full scale, or add a zero stability term that dominates at low flow.",
        "DP flow meters lose accuracy fast at low flow because flow follows the square root of differential pressure.",
    ]),
    p("Two meters can both claim 1% <strong>flow meter accuracy</strong> and still differ tenfold at low flow. The difference is the basis of the figure: percent of reading or percent of full scale. SWME supplies " + link("/flowmeters", "flow meters") + " in every major technology."),
    toc([("basis", "Two ways to state accuracy"), ("example", "Worked example"), ("combined", "Combined specifications"),
         ("zero", "Zero stability and turndown"), ("dp", "DP meters and the square root"), ("va", "Variable area meters"),
         ("tech", "Typical figures by technology"), ("loop", "Total loop error"), ("repeat", "Repeatability and uncertainty"),
         ("mistakes", "Common mistakes"), ("faq", "FAQ")]),
    h2("basis", "Flow Meter Accuracy: Two Ways to State It"),
    p("Bronkhorst's note on " + ext("https://www.bronkhorst.com/int/blog-1/flow-meter-accuracy-repeatability/", "flow meter accuracy and repeatability") + " expresses percent of full scale (% FS) against the maximum scale value and percent of reading (% Rd) against the actual value. A meter calibrated at 200 ln/min with 1% FS accuracy is within ±2 ln/min. At 100 ln/min the error is still ±2 ln/min, now 2% of reading."),
    rows([
        ("Percent of full scale", "Error = figure × full scale flow. Fixed in flow units, so it grows as a share of reading at low flow. Max Machinery also calls it percent of range."),
        ("Percent of reading", "Error = figure × actual flow. The same share of the reading anywhere in the rated range. Also written percent of rate or of actual reading."),
        ("Percent of calibrated span", "Used for DP transmitters. Error = figure × calibrated span of the transmitter, in pressure units."),
    ], "Accuracy bases"),
    INFOGRAPHIC,
    h2("example", "Worked Example: 0.5% of Full Scale vs 0.5% of Reading"),
    p("Max Machinery's note on " + ext("https://www.maxmachinery.com/wp-content/uploads/2021/05/TECH-ART-1022-Accuracy-Reading-vs-Full-Scale.pdf", "accuracy as percent of reading vs full scale") + " takes a 1000 cc/min meter. At 0.5% FS the error is a fixed ±5 cc/min."),
    table(["Flow rate", "Error at 0.5% FS", "As % of reading", "Error at 0.5% of reading"], [
        ["1000 cc/min", "±5 cc/min", "0.5%", "±5 cc/min"],
        ["500 cc/min", "±5 cc/min", "1%", "±2.5 cc/min"],
        ["100 cc/min", "±5 cc/min", "4%", "±0.5 cc/min"],
        ["50 cc/min", "±5 cc/min", "10%", "±0.25 cc/min"],
        ["10 cc/min", "±5 cc/min", "50%", "±0.05 cc/min"],
    ]),
    p("At 10 cc/min the percent of reading meter is 100 times better, even though both carry the same 0.5% label. The chart shows the same effect for three 1% specifications."),
    svg(_diag, "Error as percent of reading against flow rate: 1% of full scale reaches 10% at 10% flow, VDI/VDE 3513 class 1 reaches 3.25%, and 1% of reading stays flat", 360),
    p("The calculator below turns a percent of span figure into units and into percent of reading for your own range and flow rate."),
    _embed,
    h2("combined", "Combined Specifications"),
    p("Many meters quote a reading term and a full scale term together. Alicat's page on " + ext("https://www.alicat.com/support/calibration-and-accuracy-specifications-for-alicat-devices", "calibration and accuracy specifications") + " works through ±0.8% of reading plus ±0.2% of full scale on a 5 SLPM device. At full scale the error is 40 + 10 = ±50 SCCM. At 25 SCCM it is 0.2 + 10 = ±10.2 SCCM, almost all of it from the full scale term. Some Alicat certificates instead state \"±0.6% of reading or ±0.1% of full scale, whichever is greater\"."),
    p("Other forms add a fixed velocity term. Endress+Hauser quotes the Promag W 400 electromagnetic meter at ±0.5% of reading ±1 mm/s as standard, or ±0.2% of reading ±2 mm/s as an option. Sierra quotes its thermal mass meters at 1.0% of reading plus 0.2% of full scale on air and nitrogen, and 1.5% of reading plus 0.5% of full scale on other gases."),
    h2("zero", "Zero Stability and Turndown"),
    p("Coriolis meters carry a small fixed offset called zero stability. Emerson's Micro Motion ELITE datasheet gives the rule for flows below the specified range: accuracy = (zero stability ÷ flow rate) × 100%. Its sample table shows ±0.05% from 1:1 to 30:1 turndown and ±0.25% at 60:1. As a Processing article on " + ext("https://www.processingmagazine.com/home/article/55349692/coriolis-mass-flow-meter-zero-stability", "Coriolis zero stability") + " notes, the fixed offset dominates at low flow."),
    p("Rangeability is Qmax divided by Qmin, so a 100:1 meter covers 1 to 100 GPM. An ISA InTech article gives the practical side: with a typical 10:1 turndown, a 0 to 30 Mgd meter is accurate only from 3 to 30 Mgd. The " + ext("https://zentacalculator.com/engineering/turndown-ratio/", "turndown ratio calculator") + " shows the flow range a given ratio covers and the DP ratio it implies."),
    dyk("Below 10% flow on a DP meter, the differential pressure is under 1% of the transmitter range, so signal noise is amplified ten times or more. That is why the low flow cutoff is usually set near that point."),
    h2("dp", "DP Meters and the Square Root Effect"),
    p("Flow through an orifice follows the square root of differential pressure. ISA's note on low flow cutoff shows that 1% of DP input gives 10% flow output. A guide on " + ext("https://www.instrumentationblog.in/flow-meter-accuracy-reading-vs-full-scale/", "percent of reading vs full scale accuracy") + " works the consequence: a 0.1% of span DP error at 10% flow becomes about 5% flow error. The arithmetic checks out: DP of 1.1% instead of 1% gives a flow of √0.011 = 10.49% instead of 10%."),
    p("That is why Dwyer Omega says DP meters have historically been limited to 3:1 or 4:1 turndown, while an orifice with a modern smart transmitter can hold about 1% of rate over 10:1. Use the " + ext("https://zentacalculator.com/engineering/dp-flow-square-root/", "DP to flow square root calculator") + " to see the flow at any DP, and our " + link("/orifice-plate-flow-measurement-basics", "orifice plate guide") + " for sizing. SWME supplies the " + link("/differential-pressure-transmitters", "differential pressure transmitters") + " for these loops."),
    h2("va", "Variable Area Meters: The VDI/VDE 3513 Rule"),
    p("Rotameters use their own blend. ABB's " + ext("https://library.e.abb.com/public/149eeaf584d09f52c1257b0c00548f4e/03_VA-FLOW-EN.pdf", "variable area flow meter handbook") + " explains that under VDI/VDE 3513 the total error is three quarters of the class as percent of rate plus one quarter of the class as percent of full scale. Classes are 1, 1.6, 2.5, 4 and 6. A class 1 meter at 10% flow therefore allows 0.75% + 2.5% = 3.25% of rate. Our " + link("/how-a-rotameter-works", "rotameter guide") + " covers reading and correction, and SWME supplies " + link("/rotameters", "rotameters") + " in glass and metal tube versions."),
    h2("tech", "Typical Flow Meter Accuracy by Technology"),
    table(["Meter type", "Typical accuracy as published", "Basis", "Source"], [
        ["Coriolis (Micro Motion ELITE, liquid)", "±0.05% premium, ±0.10% standard", "Of rate, plus zero stability", "Emerson"],
        ["Electromagnetic (Promag W 400)", "±0.5% ±1 mm/s", "Of reading plus velocity", "Endress+Hauser"],
        ["Vortex (Rosemount 8800)", "±0.65% liquid, ±1.00% gas and steam", "Of volumetric rate", "Emerson"],
        ["Turbine, barstock", "±0.25% over 10:1", "Of actual reading", "Dwyer Omega"],
        ["Clamp on ultrasonic (Siemens FST020)", "±1.0% above 0.3 m/s", "Of flow", "Siemens"],
        ["Thermal mass (Sierra, air)", "1.0% plus 0.2% FS", "Combined", "Sierra"],
        ["DP flow meter (Rosemount 3051 based)", "±1.75% to ±3.00% at 8:1", "Of flow rate", "Emerson"],
    ]),
    p("Our " + link("/types-of-flow-meters", "types of flow meters guide") + " compares the principles behind these figures."),
    h2("loop", "Total Loop Error"),
    p("The flow meter accuracy on the datasheet covers only part of the loop. The ISA InTech article on " + ext("https://www.isa.org/intech-home/2022/october-2022/departments/instrumentation-lessons-selecting-and-sizing-flowm", "selecting and sizing flow meters") + " combines a ±0.5% meter, a ±0.5% transmitter, a ±0.4% PLC input card and two ±0.01% wire connections by root sum square, giving about ±0.813%. Installation adds more: Emerson notes that vortex accuracy depends on straight runs and vibration, and our guide to " + link("/straight-pipe-run-requirements-for-flow-meters", "straight pipe run requirements") + " lists the distances."),
    h2("repeat", "Repeatability and Uncertainty"),
    p("Repeatability is the ability of a meter to give the same result each time the same conditions return. Readings of 96, 94 and 95 against a true 100 are repeatable but not accurate. The US Bureau of Reclamation's water measurement manual adds that a ± accuracy claim is usually taken as two standard deviations, covering about 95% of readings. In addition, ask for an accredited calibration certificate: Endress+Hauser's flow rigs, for example, have been accredited to ISO/IEC 17025 since 1994."),
    h2("mistakes", "Common Mistakes to Avoid"),
    mistakes([
        ("Comparing 1% FS with 1% of reading as if they were equal.", "At 10% flow the first is ten times worse."),
        ("Oversizing the meter.", "At 20% of full scale a percent of full scale error is five times its rated share of the reading, and a Coriolis meter moves closer to its zero stability limit."),
        ("Ignoring the second term of a combined spec.", "At low flow the full scale term usually decides the error."),
        ("Quoting the meter figure as the loop figure.", "Add the transmitter, input card and installation effects."),
    ]),
    p("For more background, browse these " + ext("https://www.instrumentationblog.in/category/process-instrumentation/flow-measurement/", "flow measurement articles") + "."),
    h2("faq", "Frequently Asked Questions"),
    faq([
        ("Which is better, percent of reading or percent of full scale?", "For the same number, percent of reading is better everywhere below full scale. At full scale the two give the same error."),
        ("How do I compare two flow meter accuracy figures?", "Convert both to flow units at your normal and minimum flow rates, then compare those numbers."),
        ("Why is my DP flow reading poor at low flow?", "At 10% flow the DP is only 1% of span, so small DP errors become large flow errors."),
    ]),
]
