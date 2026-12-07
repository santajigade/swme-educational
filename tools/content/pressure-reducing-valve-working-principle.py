META = {
    "category": "industrial-valve-guides",
    "title": "Pressure Reducing Valve Working Principle",
    "keyword": "pressure reducing valve",
    "subtitle": "How direct acting and pilot operated reducing valves balance spring force against downstream pressure, why droop happens, reduction ratio limits, how to lay out a steam reducing station and how to fix hunting, creep and low outlet pressure",
    "meta_title": "Pressure Reducing Valve Working Principle Explained",
    "meta_description": "How a pressure reducing valve works: direct acting vs pilot operated, droop, the 10:1 ratio limit, critical pressure drop, station layout, sizing and faults.",
    "summary": "The force balance inside a reducing valve, how much droop to expect, when to use two valves in series, and the installation details that keep outlet pressure steady.",
    "card_title": "Pressure Reducing Valves",
    "author": "SWME Technical Staff",
    "published": "2026-12-07",
    "status": "published",
    "sort_order": 14,
    "thumbnail": "thumbnail.webp",
    "infographic": {
        "layout": "grid",
        "title": "Four Parts of a Steam Reducing Station",
        "alt": "Infographic with four parts of a steam pressure reducing station: separator and trap upstream, strainer before the valve, the reducing valve with its sensing line downstream, and a safety valve sized for full flow",
        "steps": [
            ["Separator and trap", "Spirax Sarco fits a line size separator before every reducing station to drain wet steam."],
            ["Strainer", "Fit it on its side, just before the valve, to keep dirt off the seat."],
            ["Reducing valve", "Sized on flow and pressure drop, not line size. Sensing line on a straight run downstream."],
            ["Safety valve", "Needed when downstream equipment cannot take full inlet pressure. Sized for the valve's full open flow."],
        ],
    },
}

_C = "#e67700"
_T = "#a35400"


def _t(x, y, s, size=13, w="600", fill="#343a40", anchor="start"):
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{size}" font-weight="{w}" fill="{fill}">{s}</text>'


def _section():
    hp, lp, metal = "#ffc9c9", "#d0ebff", "#495057"
    o = [arrow_defs(_C), '<defs><marker id="ahr" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#c92a2a"/></marker><marker id="ahb" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#1864ab"/></marker></defs>']
    # bonnet with spring
    o.append(f'<rect x="340" y="40" width="120" height="110" fill="#f8f9fa" stroke="{metal}" stroke-width="2"/>')
    o.append(f'<rect x="392" y="12" width="16" height="40" fill="{metal}"/>')
    o.append(f'<rect x="370" y="50" width="60" height="8" fill="{metal}"/>')
    pts = " ".join(f"{372 if i % 2 else 428},{60 + i * 9}" for i in range(11))
    o.append(f'<polyline points="400,58 {pts} 400,150" fill="none" stroke="{_C}" stroke-width="3"/>')
    # diaphragm and lower chamber
    o.append(f'<rect x="300" y="150" width="200" height="40" fill="{lp}" stroke="{metal}" stroke-width="2"/>')
    o.append('<line x1="300" y1="150" x2="500" y2="150" stroke="#212529" stroke-width="5"/>')
    o.append(f'<rect x="380" y="144" width="40" height="8" fill="{metal}"/>')
    # neck
    o.append(f'<rect x="388" y="190" width="24" height="30" fill="{lp}" stroke="{metal}" stroke-width="1.5"/>')
    # body chambers
    o.append(f'<rect x="150" y="220" width="500" height="70" fill="{lp}" stroke="{metal}" stroke-width="2"/>')
    o.append(f'<rect x="150" y="290" width="500" height="80" fill="{hp}" stroke="{metal}" stroke-width="2"/>')
    # web with seat gap
    o.append(f'<line x1="150" y1="290" x2="370" y2="290" stroke="{metal}" stroke-width="8"/>')
    o.append(f'<line x1="430" y1="290" x2="650" y2="290" stroke="{metal}" stroke-width="8"/>')
    # ports
    o.append(f'<rect x="60" y="310" width="90" height="44" fill="{hp}" stroke="{metal}" stroke-width="2"/>')
    o.append(f'<rect x="650" y="232" width="90" height="44" fill="{lp}" stroke="{metal}" stroke-width="2"/>')
    o.append('<line x1="152" y1="312" x2="152" y2="352" stroke="' + hp + '" stroke-width="4"/>')
    o.append('<line x1="648" y1="234" x2="648" y2="274" stroke="' + lp + '" stroke-width="4"/>')
    # stem and plug (plug below seat, opens downward)
    o.append(f'<rect x="396" y="150" width="8" height="150" fill="#212529"/>')
    o.append(f'<rect x="362" y="298" width="76" height="18" rx="4" fill="#212529"/>')
    # flow arrows
    o.append(f'<line x1="70" y1="332" x2="140" y2="332" stroke="#c92a2a" stroke-width="3" marker-end="url(#ahr)"/>')
    o.append(f'<line x1="660" y1="254" x2="735" y2="254" stroke="#1864ab" stroke-width="3" marker-end="url(#ahb)"/>')
    # force arrows
    o.append(f'<line x1="470" y1="70" x2="470" y2="130" stroke="{_C}" stroke-width="3" marker-end="url(#ah)"/>')
    o.append(f'<line x1="330" y1="185" x2="330" y2="158" stroke="#1864ab" stroke-width="3" marker-end="url(#ahb)"/>')
    # labels
    o.append(_t(480, 80, "Spring force pushes", 12, "700", _T))
    o.append(_t(480, 96, "the plug open", 12, "400", "#555"))
    o.append(_t(415, 30, "Adjusting screw", 12, "600"))
    o.append(_t(510, 160, "Diaphragm", 12, "700"))
    o.append(_t(290, 172, "Outlet pressure", 12, "700", "#1864ab", "end"))
    o.append(_t(290, 188, "pushes it closed", 12, "400", "#555", "end"))
    o.append(_t(422, 210, "Internal sensing", 11, "600", "#1864ab"))
    o.append(_t(60, 392, "Inlet, high pressure", 12, "700", "#c92a2a"))
    o.append(_t(656, 222, "Outlet, reduced", 12, "700", "#1864ab"))
    o.append(_t(400, 340, "Plug opens downward, away from the seat", 12, "600", "#343a40", "middle"))
    return "".join(o)


BODY = [
    takeaways([
        "A pressure reducing valve balances an adjustable spring against downstream pressure acting on a diaphragm or bellows.",
        "Direct acting valves droop as flow rises; Fisher quotes 10 to 20% at higher set pressures. Pilot operated valves hold within about 1 to 3%.",
        "Spirax Sarco treats 10:1 as the practical maximum ratio for one self acting valve. Larger drops use two valves in series.",
        "Size on flow and pressure drop, never on line size. An oversized valve hunts and wears its seat.",
    ]),
    p("A <strong>pressure reducing valve</strong> takes a high, often varying inlet pressure and delivers a steady lower pressure to the equipment downstream, using energy from the line itself. Fisher's regulator handbook describes it this way: downstream pressure opposes a spring that moves the diaphragm and valve plug. SWME supplies " + link("/pressure-reducing-valves", "pressure reducing valves") + " for steam, water, air and gas."),
    toc([("direct", "Direct acting valves and droop"), ("pilot", "Pilot operated valves"), ("compare", "Accuracy compared"),
         ("ratio", "Reduction ratio and critical pressure drop"), ("station", "Laying out a reducing station"), ("sizing", "Sizing"),
         ("trouble", "Troubleshooting"), ("faq", "FAQ")]),
    h2("direct", "How a Direct Acting Pressure Reducing Valve Works"),
    p("The adjusting screw compresses a spring, and the spring pushes the valve open. Downstream pressure acts on the underside of a diaphragm or bellows and pushes the other way. When outlet pressure falls because demand rises, the spring wins and the valve opens further. When demand falls, outlet pressure builds under the diaphragm and closes the valve."),
    svg(_section(), "Simplified section of a direct acting pressure reducing valve with internal sensing", 405),
    p("The same force balance causes droop. Spirax Sarco says downstream pressure is highest when the valve is closed and only equals the set pressure at one load. Fisher defines droop as the deviation from setpoint at a given flow, expressed as a percentage of setpoint, and says the lightest available spring gives the least droop. Fisher also gives a scale for it in its " + ext("https://www.emerson.com/documents/automation/manual-introduction-to-regulators-fisher-en-140700.pdf", "introduction to regulators") + ": at control pressures up to 500 psig, 10 to 20% control is typical, while below 1 psig a direct operated regulator can hold ±1%."),
    p("Direct acting valves have relatively low capacity, and Spirax Sarco recommends them for small loads where accurate control is not vital. Its bellows type has a proportional band of 30 to 40% of upstream pressure and suits small jacketed pans and tracer lines."),
    h2("pilot", "Pilot Operated Valves"),
    p("A pilot operated pressure reducing valve uses a small pilot regulator to drive a larger main valve. The pilot senses downstream pressure through a sensing pipe and lets a small flow of steam or fluid onto the main diaphragm. Spirax Sarco says only a very small amount of steam has to flow through the pilot to pressurise the main diaphragm chamber, and the control pressure is proportional to the pilot opening."),
    p("Fisher puts it in terms of gain: a pilot with a gain of 20 multiplies the effect of a 1 psi change on the main diaphragm by 20. Spirax Sarco's " + ext("https://www.spiraxsarco.com/learn-about-steam/control-hardware---self-acting-actuation/self-acting-pressure-controls-and-applications", "notes on self acting pressure controls") + " say the outlet pressure on its pilot valves typically drops by less than 0.03 bar (0.5 psi) from fully open to closed, and that a pilot operated valve is usually smaller than a direct acting valve of the same capacity."),
    INFOGRAPHIC,
    h2("compare", "Accuracy Compared"),
    p("Droop is a percentage of setpoint, so the table converts Fisher's figures for a 4 bar g setpoint:"),
    table(["Type", "Typical droop (source)", "At a 4 bar g setpoint", "Best suited to"], [
        ["Direct acting, high set pressure", "10 to 20% (Fisher)", "0.4 to 0.8 bar below setpoint at full flow", "Small loads, tracers, simple duties"],
        ["Direct acting, below 1 psig", "±1% (Fisher)", "Not applicable at this pressure", "Low pressure gas"],
        ["Pilot operated", "1 to 3%, under 1% possible (Fisher)", "0.04 to 0.12 bar", "High flows, accurate control"],
        ["Control valve with controller", "Set by the controller", "Set by tuning", "50:1 rangeability, large ratios (Spirax Sarco)"],
    ]),
    p("A back pressure regulator is the mirror image. Fisher says it holds upstream pressure by varying the flow, and Kimray notes its sense line comes from the upstream side, while a reducing valve senses downstream. For the control valve route, see our " + link("/control-valve-basics", "control valve basics") + " guide."),
    dyk("Plants distribute steam at high pressure and reduce it near the user because latent heat rises as pressure falls. Spirax Sarco lists 2,257 kJ/kg at 0 bar g against 2,048 kJ/kg at 7 bar g, and says high pressure mains can be smaller bore, which lowers capital cost."),
    h2("ratio", "Reduction Ratio and Critical Pressure Drop"),
    p("Spirax Sarco recommends 10:1 as a practical maximum pressure ratio for a self acting reducing valve. Its diaphragm type can handle 50:1 in small sizes but only 10:1 in large sizes. For bigger drops, two valves in series share the work: 25 bar g reduced to 5 bar g and then to 1 bar g gives a combined ratio of 25:1. Swagelok adds that a two stage scheme also reduces the effect of supply pressure changes on the outlet."),
    p("Spirax Sarco's steam valve sizing notes set the critical pressure for saturated steam at 58% of the upstream absolute pressure; below that, lowering outlet pressure further does not raise mass flow. Take 10 bar g, which is about 11 bar a. Critical pressure is 0.58 × 11 = 6.4 bar a, about 5.4 bar g. Reducing to 3 bar g is therefore past critical, and the valve passes no more steam than at 5.4 bar g. The " + ext("https://zentacalculator.com/engineering/absolute-gauge-pressure/", "absolute and gauge pressure converter") + " gives the absolute values for your local atmosphere. High drops also bring noise: Spirax Sarco warns that outlet velocity above 0.3 Mach makes noise unacceptable."),
    h2("station", "Laying Out a Reducing Station"),
    svg_chain(["Separator|and trap", "Isolation|valve", "Strainer", "Reducing|valve", "Isolation|valve", "Safety|valve"],
              "A steam pressure reducing station in flow order, with gauges on both sides of the valve",
              ["Drains wet steam", "Gate type", "On its side", "Sensing line", "Larger pipe", "Full flow"]),
    checklist([
        ("Drain the steam", "Spirax Sarco fits a line size separator before every reducing station, with a thermodynamic trap on the supply."),
        ("Strain the flow", "Fit the strainer immediately before the valve and on its side so the body does not fill with water. Our " + link("/y-strainer-vs-basket-strainer", "Y strainer vs basket strainer") + " guide helps choose the type, and SWME stocks " + link("/strainers", "strainers") + "."),
        ("Isolate and bypass", "Spirax Sarco recommends gate type isolation valves and a bypass so the valve can be serviced without shutdown."),
        ("Fit gauges both sides", "The 25P manual requires pressure gauges upstream and downstream. Our " + link("/how-to-select-a-pressure-gauge", "pressure gauge selection guide") + " covers range and accessories."),
        ("Place the sensing line on a straight run", "Spirax Sarco says 10 pipe diameters from the nearest fitting; Emerson says at least 6 diameters downstream, with a line at least as large as the control tap."),
        ("Enlarge the outlet pipe", "Increase downstream pipe size so the only appreciable pressure drop is across the valve."),
        ("Protect the downstream side", "A safety valve is required when downstream equipment cannot withstand full inlet pressure. Set it at or below the equipment's maximum allowable working pressure, sized for full open flow. See our " + link("/safety-relief-valve-basics", "safety relief valve basics") + "."),
    ]),
    h2("sizing", "Sizing"),
    p("Spirax Sarco selects reducing valves on capacity and application, and warns that oversizing should be avoided. A plug working close to its seat in wet steam suffers wiredrawing and early erosion, and Emerson adds that it becomes unstable. Fisher recommends the smallest orifice that handles the flow, checked at minimum inlet pressure and maximum flow. Spirax Sarco sizes steam valves on Kv, comparing the Kvs of the valve with the Kvr the duty needs. The " + ext("https://zentacalculator.com/engineering/control-valve-kv-cv/", "control valve Kv and Cv calculator") + " works out the required coefficient from flow and pressure drop."),
    h2("trouble", "Troubleshooting"),
    mistakes([
        ("Outlet creeps up at no flow.", "Swagelok says dirt leaves a fine gap between seat and poppet. Emerson notes a damaged plug or orifice raises lockup pressure. Clean or replace the trim and improve upstream filtration."),
        ("Hunting or cycling.", "Emerson links it to oversizing, turbulence near the sensing port and an overly sensitive setup. Move the sensing tap, try a heavier spring or add a valve in series upstream. This " + ext("https://www.instrumentationblog.in/control-valve-hunting-oscillation/", "guide to control valve hunting") + " covers the same instability in control loops."),
        ("Low outlet pressure at full load.", "Swagelok says the valve is most often undersized. Emerson reminds that inlet pressure must stay above setpoint."),
        ("Valve fails to close.", "The 25P manual lists a blocked or missing pilot sensing line and a leaking bypass valve."),
        ("Diaphragm failure.", "A ruptured main diaphragm needs replacement. Emerson advises checking elastomers for cuts, cracks or chemical attack."),
    ]),
    p("For a wider view of valve choice, read " + link("/blog/how-to-select-the-right-industrial-valve", "how to select the right industrial valve") + "."),
    h2("faq", "Frequently Asked Questions"),
    faq([
        ("What is the difference between direct acting and pilot operated reducing valves?", "A direct acting valve uses the spring and diaphragm to move the main plug itself, so it droops more. A pilot operated valve amplifies small pressure changes through a pilot and holds outlet pressure closely over a wide flow range."),
        ("What is the maximum pressure ratio for one valve?", "Spirax Sarco recommends 10:1 as a practical maximum for self acting valves. Use two valves in series for larger reductions."),
        ("Why do I need a safety valve after a pressure reducing valve?", "If the valve fails open, full inlet pressure reaches the downstream side. A safety valve sized for full open flow protects equipment that cannot take that pressure."),
    ]),
]
