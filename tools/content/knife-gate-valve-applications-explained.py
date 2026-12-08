META = {
    "category": "industrial-valve-guides",
    "title": "Knife Gate Valve Applications Explained",
    "keyword": "knife gate valve",
    "subtitle": "Where knife gate valves work best, from slurry and pulp stock to dry powders, how unidirectional and bidirectional designs seal, which seats and pressure ratings to expect, what MSS SP81 covers and how to install them",
    "meta_title": "Knife Gate Valve Applications Explained",
    "meta_description": "Knife gate valve applications: slurry, pulp, wastewater, ash and powders. Unidirectional vs bidirectional, seats, pressure ratings, MSS SP81 and installation.",
    "summary": "A thin, sharp gate that cuts through slurry and pulp: where knife gate valves fit, how they seal, which seats and ratings to choose and how to install them.",
    "card_title": "Knife Gate Valves",
    "author": "SWME Technical Staff",
    "published": "2026-12-08",
    "status": "published",
    "sort_order": 15,
    "thumbnail": "thumbnail.webp",
    "infographic": {
        "layout": "levels",
        "title": "Knife Gate Valve Pressure Ratings",
        "alt": "Infographic ranking knife gate valve pressure ratings from a 90 psi bidirectional wafer valve, through 150 psi conventional valves, to Class 150 at 285 psi and Class 300 at 740 psi",
        "top_label": "Higher",
        "bottom_label": "Lower",
        "levels": [
            ["Class 300", "Up to 740 psi, high performance carbon steel (DeZURIK).", 0.92],
            ["Class 150", "Up to 285 psi, high performance carbon steel (DeZURIK).", 0.66],
            ["150 psi CWP", "Conventional knife gate valves (DeZURIK).", 0.38],
            ["90 psi", "Bray Series 765 bidirectional wafer valve, 6.2 bar.", 0.1],
        ],
    },
}

_C = "#e67700"
_T = "#a35400"


def _t(x, y, s, size=13, w="600", fill="#343a40", anchor="start"):
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{size}" font-weight="{w}" fill="{fill}">{s}</text>'


def _section():
    metal, slurry = "#495057", "#d8c3a5"
    o = ['<defs><marker id="ahk" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#7f5539"/></marker></defs>']
    # upstream pipe full of slurry, downstream empty
    o.append(f'<rect x="60" y="220" width="334" height="100" fill="{slurry}"/>')
    o.append(f'<line x1="60" y1="220" x2="372" y2="220" stroke="{metal}" stroke-width="3"/>')
    o.append(f'<line x1="60" y1="320" x2="372" y2="320" stroke="{metal}" stroke-width="3"/>')
    o.append(f'<line x1="428" y1="220" x2="740" y2="220" stroke="{metal}" stroke-width="3"/>')
    o.append(f'<line x1="428" y1="320" x2="740" y2="320" stroke="{metal}" stroke-width="3"/>')
    # wafer body
    o.append(f'<rect x="372" y="150" width="56" height="70" fill="#dee2e6" stroke="{metal}" stroke-width="2"/>')
    o.append(f'<rect x="372" y="320" width="56" height="35" fill="#dee2e6" stroke="{metal}" stroke-width="2"/>')
    # packing chamber
    o.append(f'<rect x="378" y="125" width="44" height="25" fill="#ffe8cc" stroke="{metal}" stroke-width="2"/>')
    for x in (384, 392, 400, 408, 416):
        o.append(f'<line x1="{x}" y1="127" x2="{x - 4}" y2="148" stroke="{_T}" stroke-width="1.2"/>')
    # yoke and handwheel
    o.append(f'<line x1="378" y1="125" x2="378" y2="45" stroke="{metal}" stroke-width="4"/>')
    o.append(f'<line x1="422" y1="125" x2="422" y2="45" stroke="{metal}" stroke-width="4"/>')
    o.append(f'<line x1="366" y1="45" x2="434" y2="45" stroke="{metal}" stroke-width="4"/>')
    o.append(f'<ellipse cx="400" cy="28" rx="48" ry="9" fill="none" stroke="{metal}" stroke-width="4"/>')
    o.append(f'<rect x="397" y="28" width="6" height="72" fill="#212529"/>')
    # gate (closed), thin blade with bevel at bottom on upstream side
    o.append('<polygon points="394,100 406,100 406,318 400,318 394,306" fill="#868e96" stroke="#212529" stroke-width="1.5"/>')
    # seat on downstream face
    o.append('<rect x="406" y="222" width="8" height="96" fill="#2b2b2b"/>')
    # flow and pressure arrows
    o.append('<line x1="110" y1="270" x2="330" y2="270" stroke="#7f5539" stroke-width="4" marker-end="url(#ahk)"/>')
    o.append(_t(220, 258, "Slurry and line pressure", 12, "700", "#5c3d1e", "middle"))
    o.append(_t(585, 275, "Downstream side", 12, "600", "#868e96", "middle"))
    # labels
    o.append(_t(460, 32, "Handwheel or actuator", 12, "700", _T))
    o.append(_t(460, 48, "turns the stem and lifts the gate", 12, "400", "#555"))
    o.append(_t(460, 132, "Packing chamber", 12, "700", _T))
    o.append(_t(460, 148, "seals around the gate", 12, "400", "#555"))
    o.append('<line x1="344" y1="140" x2="394" y2="185" stroke="#212529" stroke-width="1"/>')
    o.append(_t(340, 132, "Thin gate", 12, "700", _T, "end"))
    o.append(_t(340, 148, "slides through", 12, "400", "#555", "end"))
    o.append('<line x1="412" y1="300" x2="470" y2="366" stroke="#212529" stroke-width="1"/>')
    o.append(_t(474, 378, "Seat on the downstream face:", 12, "700", "#343a40"))
    o.append(_t(474, 394, "pressure pushes the gate onto it", 12, "400", "#555"))
    o.append('<line x1="396" y1="312" x2="300" y2="372" stroke="#212529" stroke-width="1"/>')
    o.append(_t(296, 378, "Bevelled edge cuts", 12, "700", "#343a40", "end"))
    o.append(_t(296, 394, "through solids as it closes", 12, "400", "#555", "end"))
    return "".join(o)


BODY = [
    takeaways([
        "A knife gate valve closes with a thin, sharp edged blade that cuts through slurry, pulp and viscous media. Its body has almost no cavity for solids to collect in.",
        "Unidirectional valves seal because line pressure pushes the gate onto the seat, so the flow direction on installation matters. Bidirectional valves seal both ways.",
        "MSS SP81 is the standard for stainless steel, bonnetless, flanged knife gate valves. DeZURIK says unidirectional seats are tested at 40 psi under it.",
        "Most are isolation valves. DeZURIK warns that not all knife gate valves are suitable for throttling.",
    ]),
    p("A <strong>knife gate valve</strong> is a gate valve with a thin blade in place of a wedge. Project Materials describes a sharp edged blade that slices through heavy slurries, pulp and viscous media, with a thin profile that minimises the force needed to push through thick product. SWME supplies " + link("/gate-valves", "gate valves") + " and a wide range of " + link("/industrial-valves", "industrial valves") + " for slurry, water and process lines."),
    toc([("how", "How a knife gate valve seals"), ("apps", "Knife gate valve applications"), ("direction", "Unidirectional vs bidirectional"),
         ("seats", "Seats and materials"), ("ratings", "Pressure ratings and standards"), ("install", "Installation and actuation"),
         ("mistakes", "Common mistakes"), ("faq", "FAQ")]),
    h2("how", "How a Knife Gate Valve Seals"),
    svg(_section(), "Simplified section of a unidirectional knife gate valve, closed, with the seat on the downstream face", 405),
    p("The blade travels vertically through elastomer or metal seats. As it closes, its sharpened bottom edge cuts through solids in the flow. Project Materials contrasts this with a wedge gate valve, whose large body cavity traps solids, while a knife gate has almost no pocket. Packing at the top of the body seals around the gate as it moves. For the wider gate valve family, see our " + link("/gate-valve-vs-globe-valve", "gate valve vs globe valve") + " guide."),
    INFOGRAPHIC,
    h2("apps", "Knife Gate Valve Applications"),
    p("Project Materials calls knife gate valves standard in mining, wastewater, pulp and paper, and power plant ash handling. Its examples include mining tailings and slurry, paper stock, wastewater sludge and grit, and limestone slurry in flue gas desulphurisation. Emerson's Clarkson KS1 data sheet adds oil sands, coal preparation and steel processing. The " + ext("https://www.dezurik.com/wp-content/uploads/2024/08/Knife_Gate_Valve_Selection_White_Paper_DeZURIK_Oct24.pdf", "DeZURIK knife gate valve selection white paper") + " sorts applications by what they demand from the valve:"),
    table(["Application", "What the valve needs (DeZURIK)"], [
        ["Slurry", "Packing chambers with scraping rings to clean the gate, and full porting with no cavities where grit can collect and stop the gate closing"],
        ["High solids or abrasive slurry", "Liners or wear resistant components"],
        ["Dry material handling", "Powders and granules: seat side facing upward, and in some cases dry packing so lubricant does not leach into the product"],
        ["Vacuum", "Attention to the packing, because media can be drawn upward through the packing chamber"],
        ["Fugitive emissions", "Bonneted designs with ring style packing instead of rope packing"],
        ["Corrosive media", "Stainless steel or other corrosion resistant alloys, coatings or linings"],
        ["Free discharge", "Push through designs that clean media from the gate and discharge it to atmosphere"],
    ]),
    p("Line velocity affects wear in slurry service. The " + ext("https://zentacalculator.com/engineering/pipe-flow-velocity/", "pipe flow velocity calculator") + " works out the velocity from flow rate and bore, which is useful when you compare valve and pipe sizes."),
    h2("direction", "Unidirectional vs Bidirectional"),
    p("DeZURIK explains that a unidirectional knife gate valve shuts off because the gate jams into the seat and system pressure pushes it against the seat, and that proper installation makes the flow help the seal. Project Materials says most knife gate valves are unidirectional, and that bidirectional designs put seats on both sides of the gate but cost more and are limited in pressure rating."),
    twocol([
        ("Unidirectional", "bi-arrow-right-circle", [
            "Seals with line pressure pushing the gate onto the seat.",
            "Metal seats for higher temperatures or resilient seats for tighter shutoff (DeZURIK).",
            "Must be installed the right way round.",
            "The most common design.",
        ]),
        ("Bidirectional", "bi-arrow-left-right", [
            "Seals in both directions, needed for dead end service and backflow (DeZURIK).",
            "Bray's Series 765 uses metal reinforced elastomer sleeves for zero leakage both ways.",
            "Emerson's KS1 can be installed in either direction.",
            "Costs more and can be limited in pressure rating.",
        ]),
    ]),
    h2("seats", "Seats and Materials"),
    p("Resilient seats are commonly EPDM, NBR or polyurethane, according to Project Materials. Temperature limits depend on the seat elastomer and differ between suppliers:"),
    table(["Seat", "Emerson Clarkson KS1", "Bray Series 765"], [
        ["Natural rubber", "80 °C (175 °F)", "74 °C (165 °F)"],
        ["EPDM", "150 °C (300 °F)", "120 °C (248 °F)"],
        ["HNBR", "150 °C (300 °F)", "Not listed"],
    ]),
    p("Emerson's " + ext("https://emerson.com/documents/automation/data-sheet-model-ks1-severe-service-knife-gate-valve-en-7453862.pdf", "KS1 severe service data sheet") + " describes replaceable Ni Resist wear rings that can be rotated three times through four positions before replacement, a full round port and a fully piggable bore. Body materials across the two ranges include ductile iron, carbon steel and CF8M stainless steel."),
    dyk("A knife gate valve can be very large. Project Materials lists sizes from 2 inch up to 96 inch, while ranges such as the Bray Series 765 cover NPS 2 to 12 and the Clarkson KS1 covers NPS 2 to 16."),
    h2("ratings", "Pressure Ratings and Standards"),
    p("DeZURIK says MSS SP81 is the standard used to design stainless steel, bonnetless, flanged knife gate valves, and that it defines leakage rates and test procedures where leakage is allowed. Unidirectional seats are tested at 40 psi under SP81, so for lines below 40 psi DeZURIK recommends asking the manufacturer. Higher pressure designs follow MSS SP135, and the Clarkson KS1 is hydrotested to MSS SP151."),
    p("Conventional valves are rated to 150 psi cold working pressure, while DeZURIK's high performance carbon steel valves meet ASME Class 150, up to 285 psi, and Class 300, up to 740 psi. The " + ext("https://www.bray.com/valves-actuators-controls/knife-gate-valves/bidirectional/series-765-knife-gate-valve", "Bray Series 765 bidirectional valve") + " has a maximum allowable operating pressure of 90 psi (6.2 bar). Our " + link("/valve-pressure-classes-explained", "valve pressure classes") + " guide explains how class ratings fall with temperature."),
    h2("install", "Installation and Actuation"),
    checklist([
        ("Check the flow direction", "On a unidirectional valve, install it so line pressure pushes the gate onto the seat, as DeZURIK describes."),
        ("Seat side up on dry solids", "For dry material handling, DeZURIK says the seat side faces upward so media does not build up in the seat area."),
        ("Support large valves in horizontal lines", "DeZURIK calls for extra support for the gate and actuator, such as roller gate supports, to prevent side loads."),
        ("Fit dust covers where needed", "They stop build up that could cause packing failure and higher actuating thrust."),
        ("Use the purge ports", "Bray offers a drain plate with tapped purge ports for safe discharge of media and a flush water connection."),
        ("Choose the actuator", "Bray lists handwheel, bevel gear, pneumatic, hydraulic and electric. The KS1 has a manual bevel gear as standard on NPS 8 (DN 200) and larger. Our " + link("/pneumatic-vs-electric-valve-actuators", "pneumatic vs electric valve actuators") + " guide compares the powered options."),
    ]),
    h2("mistakes", "Common Mistakes"),
    mistakes([
        ("Installing a unidirectional valve backwards.", "Pressure then pushes the gate away from the seat. If flow can reverse, specify a bidirectional valve."),
        ("Using an isolation valve to throttle.", "DeZURIK says valves must be specified for on and off or for throttling service, and not all knife gate valves suit control duty."),
        ("Ignoring low line pressure.", "DeZURIK tests unidirectional seats at 40 psi and recommends asking the manufacturer for lines below that."),
        ("Choosing the seat on price alone.", "Natural rubber seats are limited to about 74 to 80 °C in the data sheets above."),
    ]),
    p("For a broader view of valve types, read " + link("/blog/how-to-select-the-right-industrial-valve", "how to select the right industrial valve") + ", and the " + ext("https://blog.projectmaterials.com/quick-answers/valves/what-is-knife-gate-valve/", "knife gate valve overview") + " from Project Materials covers more construction detail."),
    h2("faq", "Frequently Asked Questions"),
    faq([
        ("What is a knife gate valve used for?", "Isolating slurries, pulp, sludge, ash and dry powders. Its thin, sharp gate cuts through solids and its body has almost no cavity for them to collect in."),
        ("Can a knife gate valve be used for throttling?", "Only if it is designed for it. DeZURIK warns that not all knife gate valves are suitable for control, and special throttling designs use fully supported square gates."),
        ("What standard covers knife gate valves?", "MSS SP81 covers stainless steel, bonnetless, flanged knife gate valves, including seat testing. Higher pressure designs follow MSS SP135."),
    ]),
]
