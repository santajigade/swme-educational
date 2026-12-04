META = {
    "category": "industrial-valve-guides",
    "title": "Plug Valve Types Explained: Lubricated, Sleeved, Lined, Eccentric and Multiport",
    "keyword": "plug valve",
    "subtitle": "How a quarter turn plug seals, the main plug valve types and where each one fits, port patterns, the standards that apply, torque, and how to install eccentric plug valves the right way round",
    "meta_title": "Plug Valve Types Explained",
    "meta_description": "Plug valve types compared: lubricated, PTFE sleeved, PFA lined, eccentric, expanding plug and multiport, with ports, standards, torque and selection tips.",
    "summary": "Lubricated, sleeved, lined, eccentric, expanding and multiport plug valves: how each seals, where it fits, the standards behind it and the mistakes to avoid.",
    "card_title": "Plug Valve Types Explained",
    "author": "SWME Technical Staff",
    "published": "2026-12-04",
    "status": "published",
    "sort_order": 12,
    "thumbnail": "thumbnail.webp",
    "infographic": {
        "layout": "steps",
        "title": "Five Plug Valve Types and How They Seal",
        "alt": "Infographic with five plug valve types and how each seals: lubricated with sealant, PTFE sleeved, PFA lined, eccentric for wastewater and sludge, and expanding plug for double block and bleed",
        "steps": [
            ["Lubricated", "Sealant injected around the plug seals metal seats and lowers torque."],
            ["PTFE sleeved", "The sleeve is the seal, and there are no body cavities for media to build up in."],
            ["PFA lined", "Body and plug lined with PFA, and every liner spark tested."],
            ["Eccentric", "The plug lifts off the seat; water, wastewater, sewage and sludge."],
            ["Expanding plug", "Slips retract before turning; double block and bleed."],
        ],
    },
}

_C = "#e67700"
_T = "#a35400"


def _t(x, y, s, size=13, w="700", fill=_T, anchor="middle"):
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{size}" font-weight="{w}" fill="{fill}">{s}</text>'


def _panel(cx, open_):
    cy = 190
    out = []
    # pipe
    out.append(f'<rect x="{cx - 185}" y="{cy - 30}" width="80" height="60" fill="#e9ecef" stroke="#495057" stroke-width="2"/>')
    out.append(f'<rect x="{cx + 105}" y="{cy - 30}" width="80" height="60" fill="#e9ecef" stroke="#495057" stroke-width="2"/>')
    # body
    out.append(f'<circle cx="{cx}" cy="{cy}" r="105" fill="#ced4da" stroke="#495057" stroke-width="3"/>')
    out.append(f'<rect x="{cx - 106}" y="{cy - 30}" width="22" height="60" fill="#e9ecef"/>')
    out.append(f'<rect x="{cx + 84}" y="{cy - 30}" width="22" height="60" fill="#e9ecef"/>')
    # sleeve
    out.append(f'<circle cx="{cx}" cy="{cy}" r="82" fill="none" stroke="{_C}" stroke-width="8"/>')
    # plug
    out.append(f'<circle cx="{cx}" cy="{cy}" r="77" fill="#868e96" stroke="#343a40" stroke-width="2"/>')
    if open_:
        out.append(f'<rect x="{cx - 86}" y="{cy - 30}" width="172" height="60" fill="#d0ebff"/>')
        out.append(f'<line x1="{cx - 170}" y1="{cy}" x2="{cx + 170}" y2="{cy}" stroke="#1971c2" stroke-width="3" marker-end="url(#pva)"/>')
    else:
        out.append(f'<rect x="{cx - 30}" y="{cy - 70}" width="60" height="140" fill="#f1f3f5"/>')
        out.append(f'<line x1="{cx - 170}" y1="{cy}" x2="{cx - 120}" y2="{cy}" stroke="#1971c2" stroke-width="3" marker-end="url(#pva)"/>')
        out.append(f'<line x1="{cx - 113}" y1="{cy - 14}" x2="{cx - 113}" y2="{cy + 14}" stroke="#c92a2a" stroke-width="4"/>')
    # stem
    out.append(f'<rect x="{cx - 11}" y="{cy - 11}" width="22" height="22" fill="#343a40"/>')
    return "".join(out)


_diag = (
    '<defs><marker id="pva" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto">'
    '<path d="M0,0 L10,5 L0,10 z" fill="#1971c2"/></marker></defs>'
    + _panel(200, True) + _panel(600, False)
    + _t(200, 40, "Open", 17, "700", _T)
    + _t(200, 62, "Port lines up with the pipe", 13, "400", "#495057")
    + _t(600, 40, "Closed", 17, "700", _T)
    + _t(600, 62, "Plug turned 90°, port across the pipe", 13, "400", "#495057")
    # labels
    + _t(200, 325, "Body", 12, "700", "#495057")
    + '<line x1="200" y1="312" x2="200" y2="296" stroke="#495057" stroke-width="1.2"/>'
    + _t(600, 325, "Plug with port", 12, "700", "#495057")
    + '<line x1="600" y1="312" x2="600" y2="265" stroke="#495057" stroke-width="1.2"/>'
    + _t(400, 112, "PTFE sleeve or", 12, "700", _C)
    + _t(400, 128, "sealant film", 12, "700", _C)
    + '<line x1="372" y1="126" x2="263" y2="141" stroke="' + _C + '" stroke-width="1.2"/>'
    + '<line x1="428" y1="126" x2="537" y2="141" stroke="' + _C + '" stroke-width="1.2"/>'
    + _t(400, 352, "Plan view of a two way plug valve; the square is the stem", 12, "400", "#666")
)

BODY = [
    takeaways([
        "A plug valve is a quarter turn valve with a cylindrical or tapered plug. A 90° turn opens or closes it.",
        "Lubricated valves seal with injected sealant; non lubricated valves seal with a PTFE sleeve or a full PFA lining.",
        "Eccentric plug valves lift the plug off the seat as they open and are built for water, wastewater, sewage and sludge.",
        "API 599 covers metal plug valves; MSS SP 108 and AWWA C517 cover eccentric plug valves.",
    ]),
    p("A <strong>plug valve</strong> has three main parts: a body, a cover and a plug with a passage through it. The plug is the only moving part. GlobalSpec notes that there is usually no bonnet. The differences between plug valve types come down to how the plug seals against the body, and that decides where each one belongs. SWME supplies " + link("/industrial-valves", "industrial valves") + " for oil and gas, chemical and water service."),
    toc([("how", "How a plug valve works"), ("types", "The main types"), ("lubricated", "Lubricated"), ("nonlub", "Sleeved and lined"),
         ("eccentric", "Eccentric"), ("special", "Expanding plug and multiport"), ("ports", "Port patterns"),
         ("standards", "Standards"), ("ball", "Plug valve vs ball valve"), ("select", "Selection checklist"),
         ("mistakes", "Common mistakes"), ("faq", "FAQ")]),
    h2("how", "How a Plug Valve Works"),
    p("Project Materials describes the plug as cylindrical or tapered with a hollow passage through it. Turn it 90° and the passage moves from in line with the pipe to across it. Early metal to metal designs without lubricant suffered from galling and sticking, according to GlobalSpec, and lubricant between the plug and seat solved that: it cuts leakage and wear and lifts the plug slightly, which lowers torque."),
    svg(_diag, "Plan view of a plug valve: open with the port in line with the pipe, closed with the plug turned 90°, and the sleeve or sealant film between plug and body", 370),
    h2("types", "Plug Valve Types at a Glance"),
    INFOGRAPHIC,
    h3("Lubricated plug valves"),
    p("<span id=\"lubricated\"></span>Sealant is pumped under pressure through passages in the plug into grooves on its surface, and a check valve holds it in. Valve World lists three jobs for it: corrosion protection, sealing and lower torque. Flowserve's Nordstrom manual calls the sealant a flexible and renewable seat, and injecting more of it can jack a stuck plug off its taper. Sven Nordstrom's pressure balanced design (US patent 2,319,943, granted in 1943) adds chambers at both ends of the plug to balance the end thrust that would otherwise raise the turning effort."),
    p("As an example, the " + ext("https://flowserve.com/en/products/products-catalog/valves/plug-valves/lubricated-plug-valves-super-nordstrom-steel", "Super Nordstrom steel lubricated plug valve") + " comes in NPS ½ to 4, Class 150 to 600, for minus 29 to 177 °C, with metal to metal seats, and lists API 6D, 6A, 6FA, 599 and ASME B16.34."),
    h3("Sleeved and lined (non lubricated) plug valves"),
    p("<span id=\"nonlub\"></span>In a sleeved valve a PTFE sleeve between plug and body is the seal. The Durco G4 adds a fluoropolymer diaphragm as a secondary seal and covers NPS ½ to 20 in Class 150 and 300. Crane's " + ext("https://cranecpe.com/wp-content/uploads/Xomox_SleevedPlugValves_Brochure_NorthAmerica.pdf", "Xomox sleeved plug valve brochure") + " rates its standard PTFE sleeve from minus 20 to +400 °F, with Tufline 475 and Tufline 600 versions reaching 475 and 600 °F. Its round full port leaves no body cavities, which Crane says prevents media buildup and sticking."),
    p("Lined valves go a step further. The Xomox Tufline lined valve is fully lined with PFA and rated to 400 °F, in Class 150 from ½ to 12 in and Class 300 from 1 to 6 in, and each liner is spark tested at 20,000 V. For the same kind of service in a quarter turn ball design, see our " + link("/lined-ball-valves", "lined ball valves") + "."),
    h3("Eccentric plug valves"),
    p("<span id=\"eccentric\"></span>In an eccentric valve the seat axis is offset from the plug face, so opening lifts the plug off the seat instead of dragging it across. DeZURIK's " + ext("https://www.dezurik.com/wp-content/uploads/2024/10/Plug-Valve-Basics_Dec2024-V2.pdf", "plug valve basics") + " traces the design to the late 1920s, when it was developed in Sartell, Minnesota to deal with pitch buildup in paper mill valves. Valve Magazine's " + ext("https://www.valvemagazine.com/articles/the-basics-of-eccentric-plug-valves", "guide to eccentric plug valves") + " gives sizes of 3 to 72 in, cold working pressures of 150 or 175 psig and a flow rating of 8 ft/s. The design was standardised in MSS SP 108 in 1991, and AWWA C517 followed in 2005."),
    h3("Expanding plug and multiport valves"),
    p("<span id=\"special\"></span>The General Valve Twin Seal puts two slips on a tapered plug. The slips retract from the seat before the plug turns, giving a verifiable double seal without seal abrasion, and the valve is used at fuel terminals, in aviation fuelling and on meters. Project Materials calls expanding plug valves the most mechanically complex type."),
    p("For diverting flow, the Xomox TUFLIN multiport range comes in 3 way, 4 way and 5 way versions, and its Transflow plugs keep flow going while the plug turns."),
    h2("ports", "Port Patterns"),
    table(["Pattern", "Port area", "Note"], [
        ["Short pattern", "40 to 60% of full bore", "Can block a pipeline pig"],
        ["Regular pattern", "50 to 70% of full bore", "Reduced port"],
        ["Full bore", "Round, full size port", "Can be pigged"],
        ["Eccentric, rectangular or round", "Standard 80% or full 100% opening", "Eccentric valves"],
    ]),
    p("Port area figures for the first three come from Project Materials; the eccentric figures come from Valve Magazine. For the pressure loss through a valve or fitting, the " + ext("https://zentacalculator.com/engineering/minor-losses/", "minor losses calculator") + " works out head loss from the fitting's loss coefficient."),
    h2("standards", "Standards That Apply"),
    table(["Standard", "Scope"], [
        ["API 599", "Metal plug valves, lubricated or not, two way only. Flanged or butt weld NPS ½ to 36, threaded or socket weld NPS ½ to 2. Classes 150 to 2500."],
        ["API 6D", "Pipeline ball, check, gate and plug valves, up to Class 2500."],
        ["ASME B16.34", "Pressure classes 150, 300, 600, 900, 1500, 2500 and 4500."],
        ["MSS SP 78", "Cast or grey iron plug valves, flanged or threaded."],
        ["MSS SP 108", "Resilient seated cast iron eccentric plug valves, NPS 3 to 72, for water, wastewater, sewage and sludge."],
        ["API 607", "Fire test for quarter turn valves: 30 minutes at 760 °C ±55 °C. API 6FA was folded into it from the 6th edition."],
    ]),
    p("Our guide to " + link("/valve-pressure-classes-explained", "valve pressure classes") + " explains how a class turns into a pressure rating at temperature."),
    dyk("Plug valves found at Pompeii and in Roman baths are more than 2,000 years old. Valve Magazine's article on " + ext("https://www.valvemagazine.com/articles/ancient-roman-valves", "ancient Roman valves") + " describes a bronze body with a hollow bronze plug, cast from 73% copper, 19% lead and 8% tin, in a design remarkably similar to a modern plug valve."),
    h2("ball", "Plug Valve vs Ball Valve"),
    twocol([
        ("Plug valve", "bi-circle-square", [
            "Larger sealing area, so more operating effort and torque",
            "Less prone to debris buildup",
            "Usually cheaper",
            "Can throttle, according to DeZURIK and GlobalSpec",
        ]),
        ("Ball valve", "bi-circle", [
            "Low torque",
            "Debris can collect in the body cavity",
            "The default choice for shut off in oil and gas, according to Project Materials",
            "See our " + link("/ball-valves", "ball valves") + " range",
        ]),
    ]),
    p("Torque matters when you size an actuator. Crane lists a 2 in sleeved plug valve at 1,100 in·lb to break and 550 in·lb running, and a 12 in valve at 21,000 and 10,500 in·lb. Our " + link("/pneumatic-vs-electric-valve-actuators", "pneumatic vs electric actuators") + " guide covers the choice of drive, and " + link("/floating-vs-trunnion-ball-valves", "floating vs trunnion ball valves") + " shows how ball valves handle the same torque problem."),
    h2("select", "Plug Valve Selection Checklist"),
    checklist([
        ("Sealing method", "Sealant and metal seats, a PTFE sleeve, a PFA lining or an eccentric resilient seat, to suit the fluid."),
        ("Temperature", "Check the sleeve or liner limit, for example 400 °F for a standard PTFE sleeve."),
        ("Pressure class and standard", "API 599, API 6D or MSS SP 108, and the ASME B16.34 class."),
        ("Port", "Full bore if the line is pigged; short pattern only where a reduced port is acceptable."),
        ("Maintenance", "Lubricated valves need a disciplined lubrication schedule or they stick or leak."),
        ("Orientation", "For eccentric valves, decide seat position and pressure direction before installation."),
    ]),
    p("Our blog post on " + link("/blog/how-to-select-the-right-industrial-valve", "how to select the right industrial valve") + " compares plug valves with the other main types, and " + link("/types-of-industrial-valves", "types of industrial valves") + " gives the overview."),
    h2("mistakes", "Common Mistakes to Avoid"),
    mistakes([
        ("Installing an eccentric valve the wrong way round.", "In a horizontal line with settling solids, Valve Magazine puts the shaft horizontal, the plug at the top when open and the seat end toward the pump. Get it wrong and solids can bury the plug."),
        ("Ignoring pressure direction.", "WaterWorld says direct pressure is the preferred installation because it lowers torque; reverse pressure makes a drip tight seal harder."),
        ("Forcing a seized lubricated valve.", "If sealant pressure keeps climbing without levelling off, the sealant path may be blocked or the valve seized. Too much force can break the casing."),
        ("Overgreasing.", "Valve World warns that overgreasing is as dangerous as undergreasing."),
    ]),
    h2("faq", "Frequently Asked Questions"),
    faq([
        ("What is the difference between a lubricated and a non lubricated plug valve?", "A lubricated valve seals with sealant injected around the plug. A non lubricated valve seals with a PTFE sleeve or a fluoropolymer lining."),
        ("Which plug valve type is used for wastewater?", "The eccentric plug valve, covered by MSS SP 108 and AWWA C517, because the plug lifts off the seat as it opens."),
        ("Does API 599 cover 3 way plug valves?", "No. API 599 covers two way valves; 3 way and 4 way valves are excluded."),
    ]),
]
