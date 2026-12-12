META = {
    "category": "flow-measurement-guides",
    "title": "V Cone Flow Meter Working Principle",
    "keyword": "v cone flow meter",
    "subtitle": "How a cone in the middle of the pipe creates a differential pressure, the beta ratio and flow equation with a worked example, what the elbow tests showed about straight runs, and where calibration matters most",
    "meta_title": "V Cone Flow Meter Working Principle Explained",
    "meta_description": "How a V cone flow meter works: cone geometry, beta ratio, flow equation with a worked example, straight run test results, accuracy, turndown and calibration.",
    "summary": "How the cone creates a differential, how beta and the flow equation work, what elbow tests showed about straight runs, and why calibration decides the accuracy you get.",
    "card_title": "V Cone Flow Meters",
    "author": "SWME Technical Staff",
    "published": "2026-12-12",
    "status": "published",
    "sort_order": 18,
    "thumbnail": "thumbnail.webp",
}

_C = "#1971c2"
_T = "#14508a"


def _diagram():
    o = [arrow_defs(_C)]
    # pipe walls
    o.append('<rect x="40" y="120" width="560" height="200" fill="#eef5fd"/>')
    o.append('<line x1="40" y1="120" x2="600" y2="120" stroke="#495057" stroke-width="6"/>')
    o.append('<line x1="40" y1="320" x2="600" y2="320" stroke="#495057" stroke-width="6"/>')
    # cone: point upstream at x=300, base at x=400, diameter 140 of 200 (d/D = 0.7)
    o.append('<path d="M300,220 L400,150 L400,290 Z" fill="#dbeafa" stroke="#14508a" stroke-width="2.5"/>')
    o.append('<path d="M400,150 L430,220 L400,290 Z" fill="#c5ddf6" stroke="#14508a" stroke-width="2.5"/>')
    # support tube to wall (LP tap through cone)
    o.append('<rect x="408" y="70" width="10" height="150" fill="#fff" stroke="#14508a" stroke-width="2"/>')
    o.append('<circle cx="413" cy="220" r="4" fill="#2b8a3e"/>')
    # HP tap upstream
    o.append('<line x1="200" y1="117" x2="200" y2="70" stroke="#a35400" stroke-width="4"/>')
    o.append('<circle cx="200" cy="120" r="4" fill="#e67700"/>')
    # flow arrows
    for yy in (150, 190, 250, 290):
        o.append(f'<line x1="60" y1="{yy}" x2="130" y2="{yy}" stroke="{_C}" stroke-width="2" marker-end="url(#ah)"/>')
    o.append(f'<path d="M318,140 Q350,131 396,131" fill="none" stroke="{_C}" stroke-width="2" marker-end="url(#ah)"/>')
    o.append(f'<path d="M320,302 Q370,312 440,306" fill="none" stroke="{_C}" stroke-width="2" marker-end="url(#ah)"/>')
    o.append('<path d="M440,205 q12,-12 24,0 q12,12 24,0 M440,235 q12,-12 24,0 q12,12 24,0" fill="none" stroke="#868e96" stroke-width="1.5"/>')
    o.append(f'<text x="60" y="140" font-size="12" fill="{_T}">Flow</text>')
    o.append(f'<line x1="424" y1="131" x2="480" y2="138" stroke="{_C}" stroke-width="2" marker-end="url(#ah)"/>')
    o.append('<text x="500" y="250" font-size="12" fill="#495057">Short vortices</text>')
    o.append('<text x="250" y="345" text-anchor="middle" font-size="12" fill="#343a40">Annulus area = π/4 × (D² − d²)</text>')
    # transmitter
    o.append('<line x1="200" y1="70" x2="200" y2="40" stroke="#a35400" stroke-width="2.5"/>')
    o.append('<line x1="200" y1="40" x2="640" y2="40" stroke="#a35400" stroke-width="2.5"/>')
    o.append('<line x1="413" y1="70" x2="413" y2="56" stroke="#1f6a2f" stroke-width="2.5"/>')
    o.append('<line x1="413" y1="56" x2="640" y2="56" stroke="#1f6a2f" stroke-width="2.5"/>')
    o.append('<text x="190" y="96" text-anchor="end" font-size="12" fill="#a35400" font-weight="700">High pressure tap</text>')
    o.append('<text x="190" y="111" text-anchor="end" font-size="12" fill="#a35400">before the cone</text>')
    o.append('<text x="428" y="88" font-size="12" fill="#1f6a2f" font-weight="700">Low pressure tap in the</text>')
    o.append('<text x="428" y="103" font-size="12" fill="#1f6a2f">downstream face of the cone</text>')
    o.append('<rect x="640" y="22" width="140" height="50" rx="8" fill="#eef5fd" stroke="#1971c2" stroke-width="2"/>')
    o.append('<text x="710" y="44" text-anchor="middle" font-size="13" fill="#14508a" font-weight="700">DP transmitter</text>')
    o.append('<text x="710" y="62" text-anchor="middle" font-size="12" fill="#14508a">ΔP = P1 − Pt</text>')
    o.append('<text x="700" y="190" text-anchor="middle" font-size="13" fill="#343a40" font-weight="700">β = √(D² − d²) / D</text>')
    o.append('<text x="700" y="214" text-anchor="middle" font-size="12" fill="#495057">D = pipe bore</text>')
    o.append('<text x="700" y="232" text-anchor="middle" font-size="12" fill="#495057">d = cone diameter</text>')
    return "".join(o)


BODY = [
    takeaways([
        "A V cone flow meter is a differential pressure meter: a cone held in the centre of the pipe forces flow through an annulus, with the high pressure tap upstream and the low pressure tap in the back face of the cone.",
        "The cone flattens the velocity profile, so McCrometer quotes 0 to 3 diameters of straight pipe upstream and 0 to 1 downstream.",
        "McCrometer quotes accuracy from ±0.5% of actual flow and repeatability of ±0.1% or better, but only with a calibration that covers the working Reynolds number range.",
        "Independent work at CEESI found the discharge coefficient near 0.8 with large meter to meter spread, which is why every cone meter is calibrated.",
    ]),
    p("McCrometer introduced the V cone in 1986 and says it can be installed directly after an elbow with negligible effect on accuracy. "
      "A <strong>v cone flow meter</strong> still works like an orifice plate: flow follows the square root of the differential a transmitter reads. "
      "Our " + link("/flowmeters", "flow meters") + " and " + link("/differential-pressure-transmitters", "DP transmitters") + " cover both halves of the loop."),
    toc([("principle", "How the cone creates a differential"), ("beta", "Beta ratio and a worked example"), ("runs", "What the elbow tests showed"),
         ("accuracy", "Accuracy, turndown and calibration"), ("fit", "Where a V cone flow meter fits"), ("faq", "Frequently asked questions")]),
    h2("principle", "How the Cone Creates a Differential"),
    p("The McCrometer " + ext("https://www.crossco.com/wp-content/uploads/2020/02/v-cone-brochure.pdf", "V cone brochure") + " puts one tap slightly upstream of the cone and the other in the downstream face of the cone itself. "
      "As the fluid passes through the annulus its velocity rises and its pressure falls, which McCrometer describes as a derivation of the Bernoulli equation."),
    p("The cone also reshapes the velocity profile ahead of it, so the meter acts as its own flow conditioner. "
      "McCrometer says it forms very short vortices behind the cone, giving a low amplitude, high frequency signal with little noise."),
    svg(_diagram(), "V cone meter in section. The high pressure tap is upstream of the cone; the low pressure tap is in the cone's downstream face, reached through the support tube. Beta is set by the annulus between pipe bore D and cone diameter d.", 370,
        "Cross section of a V cone flow meter showing the cone centred in the pipe, the upstream high pressure tap, the low pressure tap in the back face of the cone and the DP transmitter"),
    h2("beta", "Beta Ratio and a Worked Example"),
    p("Beta compares the open area at the cone with the open pipe area, the same area ratio an orifice beta expresses. With an annulus of area π/4 × (D² − d²), that gives β = √(D² − d²) / D. "
      "McCrometer lists standard betas of 0.45 to 0.85, with special values on request."),
    p("The CEESI paper on " + ext("https://imeko.org/publications/tc9-2010/IMEKO-TC9-2010-036.pdf", "cone DP meter discharge coefficients") + " gives the volume flow as Q = E × A × ε × Cd × √(2ΔP / ρ), where E = 1 / √(1 − β⁴) and A is the annulus area. "
      "For a liquid, the expansibility ε is 1."),
    rows([
        ("Geometry", "D = 100 mm and d = 80 mm, so β = √(10,000 − 6,400) / 100 = 0.60 and A = 0.002827 m²."),
        ("Velocity factor", "E = 1 / √(1 − 0.1296) = 1.072."),
        ("Flow at 25 kPa", "Water at 998 kg/m³ and an assumed Cd of 0.8 gives Q = 0.01716 m³/s, or about 61.8 m³/h."),
        ("Flow at 25% of the differential", "6.25 kPa gives half the flow, about 30.9 m³/h, because flow follows √ΔP."),
    ], "Worked example (illustrative Cd; use the calibrated value)"),
    p("The " + ext("https://zentacalculator.com/engineering/dp-flow-square-root/", "DP flow square root calculator") + " converts between percent differential and percent flow when you range the transmitter."),
    h2("runs", "What the Elbow Tests Showed"),
    p("McCrometer's 1993 " + ext("https://www.mccrometer.com/wp-content/uploads/2026/04/White_Paper_Pipe_Elbow_Effects_on_the_V-Cone_Flowmeter.pdf", "paper on pipe elbow effects") + " tested 50 mm meters with betas of 0.363, 0.650 and 0.750 in water, from about 190 diameters down to zero after the elbows. "
      "The authors note that the work was done in McCrometer's own lab and that more research is needed."),
    table(["Installation", "V cone result (McCrometer)", "Orifice reference quoted in the paper"],
          [["Single 90° elbow", "Maximum effect about +0.12%", "NIST: about −4.5% at 3 D (β 0.750)"],
           ["Two 90° elbows out of plane", "Maximum +0.004%", "NIST: about +2.6% at 3 D (β 0.363)"],
           ["Upstream length recommended", "0 to 3 D upstream, 0 to 1 D downstream", "ISO 5167: 70 D; API 2530: 35 D (β 0.75, double elbows)"]]),
    p("An independent SIRA test on a 0.600 beta meter in kerosene agreed with these results. Our guide to " + link("/straight-pipe-run-requirements-for-flow-meters", "straight pipe run requirements") + " compares other meter types."),
    h2("accuracy", "Accuracy, Turndown and Calibration"),
    p("McCrometer's 2023 note on " + ext("https://www.mccrometer.com/wp-content/uploads/2026/04/V-Cone_Differential-Pressure_Meters_Accuracy_to_Go_with_the_Flow.pdf", "V cone accuracy") + " gives ±0.5% over the standard flow range and up to 40:1 turndown, with about 1% drift in Cd after years of service. "
      "The brochure is more cautious: 10:1 and greater, with special calibration needed for some fluids and Reynolds numbers."),
    dyk("CEESI found two nominally identical 4 inch, 0.45 beta cone meters differing by about 4% in discharge coefficient. A 2 inch meter calibrated only in water under read gas flow by 4.5% when its Cd was extrapolated to higher Reynolds numbers."),
    p("So calibrate across the Reynolds number range the meter will see in service. The " + ext("https://zentacalculator.com/engineering/reynolds-number/", "Reynolds number calculator") + " tells you where your duty sits. "
      "In 2010 the CEESI authors noted that ISO 5167 did not cover cone meters; " + ext("https://www.iso.org/standard/83688.html", "ISO 5167 Part 5") + " now does."),
    h2("fit", "Where a V Cone Flow Meter Fits"),
    twocol([
        ("Good fit", "bi-check-circle", [
            "Tight piping where 20 to 30 D of straight run is not available",
            "Discharge from pump headers and VFD driven pumps, where electrical noise is a concern for magnetic meters",
            "Clean or dirty liquids, wet gases and slurries listed by McCrometer",
            "Line sizes from 0.5 inch to 120 inch",
        ]),
        ("Think twice", "bi-exclamation-triangle", [
            "Duties outside the calibrated Reynolds number range",
            "Heavy solids: McCrometer's water note says the meter tolerates only modest sand or debris",
            "Wide turndown on one transmitter, since 10:1 in flow is 100:1 in differential",
            "Budgets that cannot cover a flow lab calibration",
        ]),
    ]),
    p("For lower cost options with longer runs, compare the " + link("/venturi-tube-vs-orifice-plate", "venturi tube and orifice plate") + " or an " + link("/averaging-pitot-tube-flow-measurement", "averaging pitot tube") + ". "
      "The " + ext("https://www.instrumentationblog.in/category/process-instrumentation/flow-measurement/", "flow measurement articles") + " cover other DP elements."),
    h2("faq", "Frequently Asked Questions"),
    faq([
        ("Does a V cone flow meter lose less pressure than an orifice plate?", "McCrometer says it has a lower permanent pressure loss than orifice plates, and that the cone size can be chosen to reduce it further. The loss still varies with beta and differential, so ask for the figure at your design flow."),
        ("Can I fit the transmitter far from the meter?", "Yes, with impulse lines, as for any DP meter. Follow the usual rules for gas, liquid and steam so the lines do not trap liquid or gas."),
        ("Is the discharge coefficient constant?", "No. CEESI reports a Cd of about 0.8 that varies between individual meters. Each meter carries its own calibrated value."),
    ]),
]
