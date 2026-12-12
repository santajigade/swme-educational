META = {
    "category": "industrial-valve-guides",
    "title": "Valve Flow Coefficient Cv Explained with Worked Examples",
    "keyword": "valve flow coefficient",
    "subtitle": "What Cv and Kv mean, the liquid sizing formula, worked examples for water and propane, typical Cv per inch squared by valve style, piping factors and choked flow",
    "meta_title": "Valve Flow Coefficient Cv Explained",
    "meta_description": "Valve flow coefficient Cv explained: definition, Kv conversion, liquid formula, worked sizing examples, Cv per inch squared by valve style and choked flow.",
    "summary": "How Cv is defined, how to calculate it for a liquid duty, how to turn it into a valve size, and where piping and choked flow change the answer.",
    "card_title": "Valve Flow Coefficient Cv",
    "author": "SWME Technical Staff",
    "published": "2026-12-10",
    "status": "published",
    "sort_order": 16,
    "thumbnail": "thumbnail.webp",
}

_C = "#e67700"
_T = "#a35400"

# Cv/d2 at rated travel, from Baumann, Control Valve Primer chapter 5, table 5-4
_DATA = [("Single seated globe", 10), ("Eccentric rotary plug", 12), ("Double seated globe", 12.5),
         ("High capacity cage, to 3 in", 14), ("Butterfly at 60°", 17), ("Angle venturi, flow to close", 22),
         ("Contoured ball at 90°", 25), ("Fluted butterfly at 70°", 25), ("Butterfly at 70°", 27)]


def _chart():
    x0, top, bh, gap, scale = 250, 30, 26, 10, 16  # 16 px per unit of Cv/d2
    o = [f'<line x1="{x0}" y1="{top - 8}" x2="{x0}" y2="{top + len(_DATA) * (bh + gap)}" stroke="#495057" stroke-width="1.5"/>']
    for v in (10, 20, 30):
        x = x0 + v * scale
        o.append(f'<line x1="{x}" y1="{top - 8}" x2="{x}" y2="{top + len(_DATA) * (bh + gap)}" stroke="#dee2e6" stroke-width="1" stroke-dasharray="4 4"/>')
        o.append(f'<text x="{x}" y="{top + len(_DATA) * (bh + gap) + 18}" text-anchor="middle" font-size="12" fill="#495057">{v}</text>')
    for i, (name, v) in enumerate(_DATA):
        y = top + i * (bh + gap)
        fill = _C if "globe" in name or "plug" in name or "cage" in name else "#ffa94d"
        o.append(f'<text x="{x0 - 10}" y="{y + 18}" text-anchor="end" font-size="13" font-weight="600" fill="#343a40">{name}</text>')
        o.append(f'<rect x="{x0}" y="{y}" width="{v * scale}" height="{bh}" rx="4" fill="{fill}"/>')
        o.append(f'<text x="{x0 + v * scale + 8}" y="{y + 18}" font-size="13" font-weight="700" fill="{_T}">{v}</text>')
    o.append(f'<text x="{x0 + 240}" y="{top + len(_DATA) * (bh + gap) + 40}" text-anchor="middle" font-size="13" font-weight="700" fill="{_T}">Typical Cv per d² at rated travel (d in inches)</text>')
    return "".join(o)


BODY = [
    takeaways([
        "Cv, the valve flow coefficient, is the flow of 60 °F water in US gpm that passes with a 1 psi pressure drop.",
        "For liquids, Cv = q × √(SG / ΔP). Kv = 0.865 × Cv (Emerson).",
        "Divide the required Cv by 0.8 and by d² to get a first body size (Baumann).",
        "Reducers lower the installed Cv, and choked flow caps the flow however much pressure drop you add.",
    ]),
    p("The <strong>valve flow coefficient</strong> is the one number that ties a valve's size to the flow it can pass. Sizing any of our "
      + link("/pneumatic-control-valves", "pneumatic control valves") + " starts with it, and so does checking whether a manual valve will choke a line. "
      "For how the body, trim and actuator work, see our "
      + link("/control-valve-basics", "control valve basics") + " guide."),
    h2("definition", "What the Valve Flow Coefficient Measures"),
    p("Cv is defined as the number of US gallons per minute of water at 60 °F that flows through a valve with a pressure drop of 1 psi across it. "
      "The metric equivalent, Kv, is the flow in m³/h with a 1 bar drop. Emerson's "
      + ext("https://www.emerson.com/is/content/emerson/en/final-control/flow-controls/documents/cat12_s2.pdf", "Fisher valve sizing catalogue")
      + " gives Kv = 0.865 × Cv, so Cv is about 1.156 × Kv. The same catalogue notes that the ANSI/ISA S75.01 sizing equations are harmonised with the IEC 534 sizing standards."),
    p("Baumann's " + ext("https://www.isa.org/getmedia/c37b8eb0-dbf9-4cb8-a29a-aac88db297a0/Baumann-ControlValvePrimer_Chapter5.pdf", "control valve primer chapter on sizing")
      + " describes Cv as combining the flow area of the orifice, the contraction coefficient and the head loss coefficient in one figure. "
      "The size of that figure depends heavily on valve style. Wikipedia's article on the "
      + ext("https://en.wikipedia.org/wiki/Flow_coefficient", "flow coefficient") + " gives the example of a 1 inch ball valve at about 80 against about 10 for a similar globe valve."),
    h2("examples", "Calculating the Valve Flow Coefficient for a Liquid"),
    p("For turbulent liquid flow the formula is Cv = q × √(SG / ΔP), with q in US gpm, ΔP in psi and SG the specific gravity (water = 1). Rearranged, q = Cv × √(ΔP / SG). "
      "Baumann says the equation holds above a Reynolds number of about 5,000, and that you can ignore viscosity for Cv above 0.1 and viscosity below 40 cSt. "
      "The same relationship between flow, area and pressure drop is laid out in this " + ext("https://www.instrumentationblog.in/flow-rate-formula/", "flow rate formula") + " explanation."),
    h3("Example 1: water at 200 gpm"),
    p("Take water (SG 1.0) at 200 gpm with 16 psi available across the valve. Cv = 200 × √(1 / 16) = 50, which is Kv = 0.865 × 50 = 43.3. "
      "Baumann's rule of thumb is to divide the required Cv by 0.8 (a 10% margin plus a ±10% tolerance), giving 62.5, and then divide by a typical Cv/d² for the style. "
      "With a single seated globe at Cv/d² = 10, d² = 6.25 and d is about 2.5 inches. With a contoured ball at 25, d² = 2.5 and d is about 1.6 inches. "
      "The same duty gives two quite different body sizes, so pick the style before the size."),
    h3("Example 2: propane with reducers"),
    p("Emerson's catalogue sizes a valve for liquid propane at 800 gpm, 25 psi drop and SG 0.50 in an NPS 8 line. Without piping effects, Cv = 800 × √(0.50 / 25) = 113.1. "
      "Fitting an NPS 4 valve between reducers gives a piping geometry factor Fp of 0.93 on the first pass, so the required Cv rises to 121.7. After rechecking, Emerson arrives at Fp = 0.97, a required Cv of 116.2, and an NPS 4 valve about 75% open."),
    p("The calculator below converts Kv and Cv and works out the coefficient a liquid duty needs, a quick check on the hand calculations above."),
    '<div class="my-4"><iframe src="https://zentacalculator.com/embed/engineering/control-valve-kv-cv/" title="Control Valve Kv / Cv Calculator" width="100%" height="640" loading="lazy" style="border:1px solid #e2e5ee;border-radius:12px;max-width:720px;"></iframe>'
    '<p>' + ext_nf("https://zentacalculator.com/engineering/control-valve-kv-cv/", "Control Valve Kv / Cv Calculator") + ' by ' + ext_nf("https://zentacalculator.com/", "Zenta Calculator") + '</p></div>',
    h2("styles", "Cv per Inch Squared by Valve Style"),
    p("Baumann's table of typical valve flow coefficient values at rated travel gives Cv/d² with d in inches. Multiply by the square of the body size to estimate rated Cv: his own example is a 6 inch eccentric rotary plug valve at 12 × 6² = 432."),
    svg(_chart(), "Typical Cv/d² at rated travel by valve style, from the typical values table in Baumann's Control Valve Primer. Darker bars are globe and plug designs.", 400,
        "Bar chart of typical Cv per inch squared: single seated globe 10, eccentric rotary plug 12, double seated globe 12.5, cage globe 14, butterfly at 60 degrees 17, angle venturi 22, contoured ball 25, fluted butterfly 25, butterfly at 70 degrees 27"),
    p("The higher capacity styles pay for it elsewhere. In the same table, the liquid pressure recovery factor FL drops from 0.9 for globe designs to 0.68 for a butterfly at 60°, 0.6 for a contoured ball and 0.57 for a butterfly at 70°, and a lower FL means the valve chokes at a smaller pressure drop. "
      "Reducers matter more for these styles too. With the line twice the valve size, Baumann's table gives:"),
    table(["Cv/d² of the valve", "Piping geometry factor Fp (D/d = 2)", "Installed Cv as % of rated"],
          [["10", "0.96", "96%"], ["20", "0.85", "85%"], ["30", "0.74", "74%"], ["40", "0.63", "63%"]]),
    p("Baumann notes that globe valves at Cv up to 10d² have Fp of about 1, while butterfly and ball valves can fall as low as 0.6. "
      "Our ranges of " + link("/globe-valves", "globe valves") + ", " + link("/ball-valves", "ball valves") + " and " + link("/butterfly-valves", "butterfly valves") + " cover all three families."),
    h2("choked", "Choked Flow, Gas and Steam"),
    p("A liquid valve stops gaining flow once the pressure drop reaches ΔPmax = FL² × (P1 − FF × Pv), where FF = 0.96 − 0.28 × √(Pv / Pc). "
      "Emerson's water example, with P1 = 389.7 psia, Pv = 41.9 psia, FL = 0.84 and FF taken as 0.90, gives ΔPmax = 248.4 psi. The actual drop was 275 psi, so the flow is choked and the sizing uses 248.4: Cv = 2,200 × √(0.93 / 248.4) = 134.6. "
      "Emerson adds that choked flow is cavitation if the outlet pressure stays above the vapour pressure and flashing if it falls below."),
    p("Gas and steam use absolute pressures and an expansion factor. Emerson gives Y = 1 − x / (3 × Fk × xT), with x = ΔP / P1, and Y never falls below 0.667. "
      "Simpler forms treat flow as critical when the outlet is below half the inlet pressure; Wikipedia's example is a Cv of 1.0 at 200 psia inlet passing 100 scfm. "
      "The " + ext("https://engineeringtoolbox.com/amp/flow-coefficients-d_277.html", "Cv formulas for liquid, steam and gas") + " lists the simplified versions, but its critical point (about 47% drop) differs from the FL based method, so use the full ISA method for anything close to choking."),
    h2("rules", "Sizing Checks Before You Order"),
    checklist([
        ("Set a realistic pressure drop", "Baumann suggests the higher of 5% of the total system pressure or 5 psi for rotary valves and 10 psi for globe valves."),
        ("Leave margin on Cv", "Pick a rated Cv at least 20% above your maximum requirement, and keep minimum travel at 5% or more."),
        ("Do not oversize", "The Engineering ToolBox notes an oversized valve spends more time at low openings with more dead band."),
        ("Apply Fp", "Any reducer lowers installed Cv, most of all on high Cv/d² styles."),
        ("Check FL and choking", "Work out ΔPmax and size on it if the real drop is larger."),
        ("Check authority", "The " + ext("https://zentacalculator.com/engineering/valve-authority/", "valve authority calculator") + " shows whether the valve takes enough of the system drop to control well."),
    ]),
    p("For material, end connection and pressure class choices, our blog on " + link("/blog/how-to-select-the-right-industrial-valve", "how to select the right industrial valve") + " picks up where Cv leaves off."),
]
