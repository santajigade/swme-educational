META = {
    "category": "flow-measurement-guides",
    "title": "Insertion vs Inline Flow Meters",
    "keyword": "insertion flow meters",
    "subtitle": "How point velocity probes compare with full bore meters on accuracy, cost, hot tap installation, insertion depth and straight runs, with a worked example on a 600 mm main",
    "meta_title": "Insertion vs Inline Flow Meters Compared",
    "meta_description": "Insertion vs inline flow meters: accuracy of single and multipoint probes, cost on large pipes, hot tapping, insertion depth, straight runs and an example.",
    "summary": "Where insertion flow meters beat full bore inline meters and where they fall short: accuracy, cost, hot tapping, insertion depth, straight runs and a 600 mm worked example.",
    "card_title": "Insertion vs Inline Flow Meters",
    "author": "SWME Technical Staff",
    "published": "2026-12-17",
    "status": "published",
    "sort_order": 21,
    "thumbnail": "thumbnail.webp",
}

_C = "#1971c2"
_TX = "#14508a"

# Pipe: inner walls at y=120 (top) and y=320 (bottom), D = 200 px. Probe tip at D/8 = 25 px from top wall.
_PROFILE = []
for i in range(0, 41):
    y = 120 + i * 5
    r = abs(y - 220) / 100.0
    v = (1 - r) ** (1 / 7) if r < 1 else 0
    _PROFILE.append(f"{360 + 200 * v:.1f},{y}")

_SVG = (
    arrow_defs(_C)
    + f'<text x="400" y="30" text-anchor="middle" font-size="15" font-weight="700" fill="{_TX}">Where an insertion probe samples the flow</text>'
    # pipe walls
    + '<rect x="60" y="108" width="680" height="12" fill="#adb5bd"/><rect x="60" y="320" width="680" height="12" fill="#adb5bd"/>'
    + '<rect x="60" y="120" width="680" height="200" fill="#e7f5ff"/>'
    # flow arrow
    + f'<line x1="80" y1="290" x2="170" y2="290" stroke="{_C}" stroke-width="3" marker-end="url(#ah)"/>'
    + f'<text x="80" y="280" font-size="13" fill="{_TX}">Flow</text>'
    # hot tap stack: saddle, ball valve, probe
    + '<rect x="235" y="92" width="50" height="16" fill="#868e96"/>'
    + '<rect x="240" y="62" width="40" height="30" rx="4" fill="#ced4da" stroke="#495057"/>'
    + '<circle cx="260" cy="77" r="10" fill="#fff" stroke="#495057"/>'
    + '<rect x="248" y="40" width="24" height="22" fill="#dee2e6" stroke="#495057"/>'
    + f'<rect x="256" y="40" width="8" height="105" fill="{_C}"/>'
    + f'<circle cx="260" cy="145" r="6" fill="{_C}"/>'
    + '<text x="290" y="58" font-size="12" fill="#212529">Packing gland</text>'
    + '<text x="290" y="82" font-size="12" fill="#212529">Isolation ball valve</text>'
    + '<text x="290" y="104" font-size="12" fill="#212529">Saddle on hot tapped hole</text>'
    # depth dimension
    + '<line x1="215" y1="120" x2="215" y2="145" stroke="#212529" marker-end="url(#ah)"/>'
    + '<line x1="200" y1="145" x2="250" y2="145" stroke="#212529" stroke-dasharray="3 3"/>'
    + '<text x="208" y="168" text-anchor="end" font-size="12" fill="#212529">Tip at 1/8 to 1/10 D</text>'
    + '<text x="208" y="184" text-anchor="end" font-size="12" fill="#212529">from the wall</text>'
    # centreline
    + '<line x1="60" y1="220" x2="740" y2="220" stroke="#868e96" stroke-dasharray="8 6"/>'
    + '<text x="70" y="214" font-size="12" fill="#495057">Centreline</text>'
    # velocity profile
    + '<line x1="360" y1="120" x2="360" y2="320" stroke="#495057"/>'
    + f'<polyline points="{" ".join(_PROFILE)}" fill="none" stroke="{_C}" stroke-width="2.5"/>'
    + '<text x="580" y="250" font-size="12" fill="#212529">Turbulent velocity profile:</text>'
    + '<text x="580" y="266" font-size="12" fill="#212529">fastest at the centre,</text>'
    + '<text x="580" y="282" font-size="12" fill="#212529">zero at the wall</text>'
    + f'<line x1="268" y1="145" x2="{360 + 200 * (0.25 ** (1 / 7)):.0f}" y2="145" stroke="#e67700" stroke-width="2" stroke-dasharray="4 3"/>'
    + '<text x="580" y="142" font-size="12" fill="#a35400">At this depth the local</text>'
    + '<text x="580" y="158" font-size="12" fill="#a35400">velocity is close to the</text>'
    + '<text x="580" y="174" font-size="12" fill="#a35400">pipe average</text>'
    + '<text x="400" y="360" text-anchor="middle" font-size="12" fill="#495057">An inline meter sees the whole cross section; a single point probe sees one spot and relies on a developed profile</text>'
)

BODY = [
    takeaways([
        "Inline meters fill the whole bore; insertion flow meters sample velocity at one point or along one line and infer the rest.",
        "Full bore and full profile insertion magmeters are both quoted at 0.5% in clean water, but single point probes are quoted at 2% of scale and are sometimes far worse.",
        "Insertion meters cost less on large pipes and can be fitted through a hot tap without a shutdown.",
        "They need a fully developed flow profile, a correct pipe inside diameter and a repeatable insertion depth.",
    ]),
    p("A full bore meter from our " + link("/flowmeters", "flowmeters") + " range sees every litre that passes. <strong>Insertion flow meters</strong> push a probe through the pipe wall and measure local velocity, so the choice is a trade between accuracy and the cost and disruption of cutting a spool into the line."),
    h2("styles", "Two Ways to Put a Meter in a Pipe"),
    twocol([
        ("Inline (full bore)", "bi-arrows-collapse", [
            "Flanged or threaded spool that becomes part of the pipe",
            "Measures across the whole cross section",
            "Preferred under 2 inches, according to one thermal meter maker",
            "Removal for calibration means isolating and opening the line",
        ]),
        ("Insertion", "bi-arrow-down-circle", [
            "Probe through a fitting, often behind an isolation valve",
            "Measures velocity at a point or across one diameter",
            "Often more economical from 2 inches upward",
            "Can be installed and withdrawn without a shutdown",
        ]),
    ]),
    p("Insertion versions exist for magnetic, turbine, paddlewheel, vortex, thermal mass and differential pressure (pitot) principles. The " + link("/averaging-pitot-tube-flow-measurement", "averaging pitot tube") + " is the best known DP example, and the " + ext("https://control.com/textbook/continuous-fluid-flow-measurement/insertion-flowmeters/", "insertion flowmeter chapter") + " of a free textbook uses it to explain the idea."),
    h2("depth", "Where an Insertion Probe Measures"),
    svg(_SVG, "Pipe section with an insertion probe fitted through a hot tapped saddle and ball valve, its tip at about one eighth of the diameter from the wall, beside a turbulent velocity profile.", 375),
    p("In a turbulent profile the point where local velocity equals the pipe average lies between 1/8 and 1/10 of the diameter in from the wall, according to a " + ext("https://www.controlglobal.com/articles/2013/getting-to-know-insertion-flowmeters", "review of insertion flowmeters") + ". That rule applies to turbine, paddlewheel, mag and pitot probes and only holds when the profile is fully developed."),
    p("With insertion flow meters the probe must sit at the same depth after every withdrawal and point straight upstream. A probe that reads the centre will read high, since velocity there is above the average."),
    h2("accuracy", "Accuracy and Cost of Insertion Flow Meters"),
    table(["Meter style", "Quoted accuracy", "Source"],
          [["Full bore magmeter", "0.5% or better", "Water utility article"],
           ["Full profile insertion magmeter (several electrodes across the diameter)", "0.5% in clean water", "Water utility article"],
           ["Single point insertion magmeter", "2% of scale", "Water utility article"],
           ["Single sensor insertion magmeter in the field", "Often 10% or 15% of rate, or worse", "Insertion flowmeter review"],
           ["Multisensor insertion magmeter", "1% of rate in some applications", "Insertion flowmeter review"]]),
    p("The first three rows come from a " + ext("https://wwdmag.com/magmeters/mag-meter-installation-cost-care-calibration-options", "magmeter installation and cost article") + ", which also claims full profile hot tap meters can save 45% on installation and ownership cost against full bore magmeters. That figure is the meter maker's own claim."),
    p("Note the units. A figure in percent of scale grows as a share of the reading at low flow, which our guide to " + link("/flow-meter-accuracy-percent-of-reading-vs-full-scale", "percent of reading versus full scale") + " works through."),
    h2("example", "A Worked Example on a 600 mm Main"),
    p("Take a water main with a 600 mm inside diameter. The area is π × 0.3² = 0.283 m², so at an average velocity of 1.5 m/s the flow is 0.424 m³/s, or about 1,527 m³/h.", "The " + ext("https://zentacalculator.com/engineering/pipe-flow-velocity/", "pipe flow velocity calculator") + " runs the same sum for other sizes."),
    h3("Depth"),
    p("For this pipe, 1/8 to 1/10 of the diameter puts the tip 75 mm to 60 mm in from the inside wall."),
    h3("Diameter error"),
    p("The transmitter turns velocity into flow using the pipe diameter you enter. If the real bore is 595 mm because of scale or a different wall thickness, the area is 1.7% smaller than the meter assumes, and every reading carries that bias."),
    h3("Scale error"),
    p("With a single point probe at 2% of a 3 m/s scale, the band is plus or minus 0.06 m/s. At 1.5 m/s that is 4% of reading."),
    h2("install", "Installing Without a Shutdown"),
    p("Hot tapping, as the textbook chapter describes it, means welding a saddle tee to the live pipe, bolting on a ball valve and a hot tap drill, cutting the hole, retracting the bit and closing the valve. The probe then goes in through the valve. It is a specialist job."),
    p("One meter maker quotes a 72 inch hot tap taking hours against a two day shutdown for a full bore meter of similar size. The same probe can later be pulled through the valve for a lab check."),
    h3("Straight pipe"),
    p("A " + ext("https://www.processingmagazine.com/process-control-automation/instrumentation/flow-measurement/article/55351615/sage-metering-choosing-the-right-flowmeter-inline-vs-insertion-style-thermal-mass-flowmeters", "thermal mass meter comparison") + " gives 15 to 25 diameters of upstream straight run for insertion probes without a flow conditioner. Our guide to " + link("/straight-pipe-run-requirements-for-flow-meters", "straight pipe runs") + " covers other meter types."),
    h2("choose", "Choosing Between Them"),
    checklist([
        ("Pipe size", "Under 2 inches, inline is usually the better buy. On large mains insertion flow meters cost less, and on the largest lines they may be the only option."),
        ("Shutdown", "If the line cannot be stopped or drained, insertion through a hot tap is the practical route."),
        ("Accuracy need", "If you need 0.5%, the choice is a full bore meter or a full profile probe in clean water. If 2% of scale or worse is acceptable, a single point probe will do."),
        ("Profile", "With no room for straight pipe, either fit a conditioner or choose a full bore meter, such as an " + link("/electromagnetic-flow-meter-working-principle", "electromagnetic flow meter") + "."),
        ("Checks", "Plan how the probe will be verified. An insertion probe can come out through its valve; a spool meter needs the line opened."),
    ]),
    p("If an installed meter disagrees with the plant balance, our article on " + link("/blog/flow-meter-incorrect-readings-causes-fixes", "flow meter reading errors") + " lists the usual causes, and these " + ext("https://www.instrumentationblog.in/category/process-instrumentation/flow-measurement/", "flow measurement tutorials") + " go deeper on each principle."),
    h2("faq", "Frequently Asked Questions"),
    faq([
        ("Can an insertion meter be used in laminar flow?", "Only with care. The 1/8 to 1/10 rule assumes turbulent flow, and the review gives laminar flow as Reynolds numbers below about 2,500, where the profile is bullet shaped rather than flat."),
        ("How do I check a probe in the field?", "Traverse the pipe. A profiling guide suggests inserting to the far wall and logging at least seven points, after checking the centreline reading changes by no more than 2% over five minutes. Two traverses at 90 degrees are best practice."),
        ("Does an insertion probe add much pressure loss?", "Little. One supplier lists low pressure drop as an advantage of insertion meters. The limit is mechanical: vortex shedding off the probe caps the velocity, and makers publish charts of maximum velocity against insertion length."),
        ("Which insertion type suits gas?", "Thermal mass meters are sold in both forms, and one maker suggests inline under 2 inches and insertion from 2 inches up. Our " + link("/thermal-mass-flow-meter-working-principle", "thermal mass flow meter guide") + " explains how they measure gas mass flow."),
    ]),
]
