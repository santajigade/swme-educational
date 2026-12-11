META = {
    "category": "industrial-valve-guides",
    "title": "Double Block and Bleed vs Double Isolation and Bleed Valves",
    "keyword": "double block and bleed",
    "subtitle": "What API 6D means by DBB and DIB, how self relieving and bidirectional seats behave when only one side is under pressure, DIB 1 and DIB 2, cavity relief, and what to write in the specification",
    "meta_title": "Double Block and Bleed vs Double Isolation Valves",
    "meta_description": "Double block and bleed vs double isolation and bleed: API 6D definitions, seat behaviour, DIB 1 and DIB 2, cavity relief, valve types and specification checks.",
    "summary": "Why a valve sold as double block and bleed may not give double isolation, how the seats behave, where DIB 1 and DIB 2 fit, and the checks to put in a valve specification.",
    "card_title": "DBB vs DIB Valves",
    "author": "SWME Technical Staff",
    "published": "2026-12-11",
    "status": "published",
    "sort_order": 17,
    "thumbnail": "thumbnail.webp",
}

_C = "#e67700"
_T = "#a35400"


def _valve(x0, title, sub, up_seal, dn_seal, dn_note, relief):
    o = [f'<text x="{x0 + 180}" y="28" text-anchor="middle" font-size="15" font-weight="700" fill="{_T}">{title}</text>',
         f'<text x="{x0 + 180}" y="48" text-anchor="middle" font-size="12" fill="#495057">{sub}</text>']
    # pipe in and out
    o.append(f'<rect x="{x0}" y="130" width="90" height="60" fill="#fff4e6" stroke="#495057" stroke-width="2"/>')
    o.append(f'<rect x="{x0 + 270}" y="130" width="90" height="60" fill="#ffffff" stroke="#495057" stroke-width="2"/>')
    o.append(f'<text x="{x0 + 45}" y="165" text-anchor="middle" font-size="12" font-weight="700" fill="{_T}">Pressure</text>')
    o.append(f'<text x="{x0 + 315}" y="165" text-anchor="middle" font-size="12" fill="#495057">Open to</text>')
    o.append(f'<text x="{x0 + 315}" y="180" text-anchor="middle" font-size="12" fill="#495057">atmosphere</text>')
    # body
    o.append(f'<rect x="{x0 + 90}" y="80" width="180" height="160" rx="30" fill="#f8f9fa" stroke="#495057" stroke-width="3"/>')
    o.append(f'<circle cx="{x0 + 180}" cy="160" r="52" fill="#dee2e6" stroke="#495057" stroke-width="2"/>')
    o.append(f'<text x="{x0 + 180}" y="164" text-anchor="middle" font-size="12" fill="#343a40">Closed ball</text>')
    # seats
    for sx, ok in ((x0 + 118, up_seal), (x0 + 234, dn_seal)):
        col = "#2b8a3e" if ok else "#e03131"
        o.append(f'<rect x="{sx}" y="128" width="8" height="64" fill="{col}"/>')
    o.append(f'<text x="{x0 + 122}" y="258" text-anchor="middle" font-size="12" fill="#343a40">Upstream</text>')
    o.append(f'<text x="{x0 + 122}" y="273" text-anchor="middle" font-size="12" fill="#343a40">seat</text>')
    o.append(f'<text x="{x0 + 238}" y="258" text-anchor="middle" font-size="12" fill="#343a40">Downstream</text>')
    o.append(f'<text x="{x0 + 238}" y="273" text-anchor="middle" font-size="12" fill="#343a40">seat</text>')
    # bleed
    o.append(f'<line x1="{x0 + 180}" y1="80" x2="{x0 + 180}" y2="62" stroke="#495057" stroke-width="3"/>')
    o.append(f'<text x="{x0 + 192}" y="74" font-size="12" fill="#495057">Cavity bleed</text>')
    if relief:
        o.append(f'<line x1="{x0 + 180}" y1="240" x2="{x0 + 180}" y2="284" stroke="#495057" stroke-width="3"/>')
        o.append(f'<rect x="{x0 + 162}" y="284" width="36" height="18" rx="3" fill="#fff" stroke="{_C}" stroke-width="2"/>')
        o.append(f'<text x="{x0 + 206}" y="298" font-size="12" fill="{_T}">External cavity relief</text>')
    for k, ln in enumerate(dn_note):
        o.append(f'<text x="{x0 + 180}" y="{330 + k * 17}" text-anchor="middle" font-size="12" fill="#343a40">{ln}</text>')
    return "".join(o)


def _diagram():
    a = _valve(20, "DBB: self relieving seats", "API 6D: seals against pressure from both ends",
               True, True, ["Downstream seat held by springs only.", "If the bleed clogs, cavity pressure can", "lift it and pass to the open side."], False)
    b = _valve(420, "DIB: bidirectional seat(s)", "API 6D: each seat seals pressure from a single source",
               True, True, ["Each bidirectional seat seals on its own,", "so the downstream seat still isolates", "if the upstream seat leaks."], True)
    return a + b + '<line x1="400" y1="20" x2="400" y2="380" stroke="#dee2e6" stroke-width="2"/>'


BODY = [
    p("A maintenance team closes a trunnion ball valve marked <strong>double block and bleed</strong>, opens the body bleed, sees it go quiet and starts work downstream. The upstream seat is weeping, and the bleed has clogged. "
      "Rudy Garza of ExxonMobil explains what can happen next in Valve Magazine's piece on " + ext("https://valvemagazine.com/articles/the-true-meaning-of-double-block-and-bleed/", "the true meaning of double block and bleed")
      + ": cavity pressure builds to around 200 psi, overcomes the springs holding the downstream seat, and the seat lifts and discharges toward the open pipe. The valve behaved as a DBB valve is designed to; it was never designed for positive isolation."),
    p("The difference matters whenever our " + link("/ball-valves", "ball valves") + ", "
      + link("/api-6d-gate-valves", "API 6D gate valves") + " or other " + link("/industrial-valves", "industrial valves") + " are specified for isolation duty."),
    h2("definitions", "What API 6D Actually Defines"),
    p("Both definitions describe a single valve with two seating surfaces and a bleed between them. In Valve Magazine's article "
      + ext("https://valvemagazine.com/articles/dbb-and-dib-which-is-which/", "DBB and DIB: which is which?") + ", Manson and Varma of Cameron set out the API 6D wording: a DBB valve seals against pressure from both ends of the valve, while a DIB valve has two seats that each seal against pressure from a single source. "
      "Garza quotes a 2008 API note that a DBB valve does not provide positive double isolation when only one side is under pressure. That is exactly the maintenance case above."),
    p("The term has other meanings too. Manson and Varma point out that OSHA uses double block and bleed for two separate valves in line, locked or tagged, with a drain or vent opened between them, and the UK's BVAA uses it for a manifold of isolation valves and a bleed. "
      "Crall and Torre Pujol of Richards Industrials write in their article on "
      + ext("https://valvemagazine.com/articles/differences-between-double-block-and-bleed-and-double-isolation/", "the differences between DBB and DIB")
      + " that the two terms are often used interchangeably in industry."),
    svg(_diagram(), "Seat behaviour with pressure on one side only. A DBB valve with self relieving seats relies on springs at the downstream seat; a DIB valve has bidirectional seats that each seal on their own but cannot vent cavity pressure past the seats.", 390,
        "Two trunnion ball valve schematics side by side: on the left a double block and bleed valve with self relieving seats and a note that a clogged bleed lets cavity pressure lift the downstream seat; on the right a double isolation and bleed valve with bidirectional seats and an external cavity relief valve"),
    h2("seats", "Self Relieving Seats Against Bidirectional Seats"),
    twocol([
        ("Double block and bleed", "bi-arrow-left-right", [
            "Usually two unidirectional, self relieving seats (Manson and Varma).",
            "Upstream seat is energised by line pressure; downstream seat by springs only (Garza).",
            "Cavity overpressure relieves past a seat with no external device.",
            "Garza places meter provers, where both ends see pressure, in his DBB class.",
        ]),
        ("Double isolation and bleed", "bi-shield-lock", [
            "One or two bidirectional seats, also called double piston effect seats.",
            "Each bidirectional seat seals against pressure from either side of it.",
            "Cannot relieve body cavity pressure past the seats, so an external relief is needed (Manson and Varma).",
            "Can isolate either side regardless of upstream or downstream pressure (Crall and Torre Pujol).",
        ]),
    ]),
    p("Garza also notes that single body designs with dual positive seals need cavity overpressure protection in expansive fluid services. Our "
      + link("/safety-relief-valves", "safety relief valves") + " and " + link("/manifolds-fittings", "manifolds and fittings") + " cover the small bore side of that arrangement, and the reason the trunnion design is needed at all is explained in "
      + link("/floating-vs-trunnion-ball-valves", "floating vs trunnion ball valves") + "."),
    h2("dib", "DIB 1, DIB 2 and the Valve Types Behind Them"),
    p("SLB's explainer on " + ext("https://www.slb.com/resource-library/article/valve-insights/how-it-works-dbb-and-dib", "how DBB and DIB work")
      + " splits DIB in two. DIB 1 has both seats bidirectional, as in slab gate, expanding plug, expanding gate and trunnion ball valves with two bidirectional seats. "
      "DIB 2 has one bidirectional and one unidirectional seat, and a trunnion ball valve of this type only gives double isolation when the bidirectional seat is on the downstream side, so flow direction and orientation matter."),
    p("Garza's article also gives ExxonMobil's own isolation classes, which he stresses are not aligned with the API 6D classifications."),
    table(["Valve type (Garza, ExxonMobil)", "Class", "Notes"],
          [["Floating ball, standard plug, butterfly, rising stem ball", "A", "Below DBB in that scheme"],
           ["Trunnion ball, self relieving or double piston effect seats", "B, with exceptions", "Double block and bleed"],
           ["Slab gate, unported flexible wedge gate", "B", "Double block and bleed"],
           ["Expanding gate, plug with mechanically energised seats", "C", "Single body, dual positive seals; cavity overpressure protection in expansive fluids"],
           ["Two independent obturators with separate stems", "D", "Two closures with a bleeder between them"]]),
    p("In that scheme toxic or highly corrosive services call for class C and meter provers for class B, and a blind can stand in for one of the two isolation points. Garza adds that local regulations vary, and that designs differ by manufacturer, so check what each vendor means by the term. "
      "Manson and Varma note that plug valves get their DBB action from a mechanical wedge, which compresses the seals without help from line pressure. For more on those designs, see "
      + link("/plug-valve-types-explained", "plug valve types") + "."),
    h2("specify", "Specifying Double Block and Bleed or DIB"),
    p("Manson and Varma list LNG, petrochemical, transmission and storage, mainline and manifold valves in liquid pipelines and refined product lines as typical services, along with meter calibration, where every closed valve must seal drop tight. "
      "Crall and Torre Pujol single out instrument bypass loops around flow meters and pressure gauges that are calibrated periodically: they recommend DIB there, warning that a DBB trunnion valve with self venting seals can leak past its first seal and clog its vent."),
    checklist([
        ("Name the function, not the acronym", "State whether you need isolation with pressure on one side only. If so, the API 6D DBB definition is not enough."),
        ("Choose DIB 1 or DIB 2", "For DIB 2, mark which seat is bidirectional and the side it must face."),
        ("Ask for cavity relief", "A DIB valve cannot vent its cavity past the seats, so include the external relief in the scope."),
        ("Ask the vendor to confirm the seat design", "Garza warns designs vary between manufacturers."),
        ("Test what you specify", "Manson and Varma say the isolation features should be fully tested during factory acceptance testing; our guide to " + link("/api-598-valve-testing-explained", "API 598 valve testing") + " explains how a DBB test is ordered."),
    ]),
    p("For the wider choice of body, trim and end connections, our blog on " + link("/blog/how-to-select-the-right-industrial-valve", "how to select the right industrial valve") + " is the next step."),
]
