META = {
    "category": "industrial-valve-guides",
    "title": "Pressure Seal vs Bolted Bonnet Valves",
    "keyword": "pressure seal bonnet",
    "subtitle": "How each body to bonnet joint seals, which gaskets they use, where each fits by pressure class, and the hot torque, cycling and disassembly issues to plan for",
    "meta_title": "Pressure Seal vs Bolted Bonnet Valves Compared",
    "meta_description": "Pressure seal vs bolted bonnet valves: how each joint seals, gaskets by class, MSS SP 144 scope, weight, hot torquing and low pressure leaks.",
    "summary": "How pressure seal and bolted bonnet joints seal, gasket types by class, where each fits, and the hot torque, cycling and maintenance points to plan for.",
    "card_title": "Pressure Seal vs Bolted Bonnet Valves",
    "author": "SWME Technical Staff",
    "published": "2026-12-26",
    "status": "published",
    "sort_order": 24,
    "thumbnail": "thumbnail.webp",
}

_C = "#e67700"
_TX = "#a35400"
_ST = "#868e96"   # steel
_LT = "#dee2e6"   # light steel
_GK = "#212529"   # gasket


def _up(x, y1, y2):
    return f'<line x1="{x}" y1="{y1}" x2="{x}" y2="{y2}" stroke="#1971c2" stroke-width="2.5" marker-end="url(#ah)"/>'


_SVG = (
    '<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto">'
    '<path d="M0,0 L10,5 L0,10 z" fill="#1971c2"/></marker></defs>'
    # ---------------- left panel: bolted bonnet
    + '<rect x="10" y="10" width="385" height="370" rx="12" fill="#f8f9fa" stroke="#dee2e6"/>'
    + f'<text x="200" y="36" text-anchor="middle" font-size="16" font-weight="700" fill="{_TX}">Bolted bonnet</text>'
    + '<line x1="170" y1="52" x2="170" y2="300" stroke="#495057" stroke-width="4"/>'
    + f'<rect x="125" y="70" width="90" height="90" fill="{_LT}" stroke="{_ST}" stroke-width="2"/>'
    + f'<rect x="50" y="160" width="240" height="30" fill="{_LT}" stroke="{_ST}" stroke-width="2"/>'
    + f'<rect x="85" y="190" width="170" height="6" fill="{_GK}"/>'
    + f'<rect x="50" y="196" width="240" height="30" fill="{_LT}" stroke="{_ST}" stroke-width="2"/>'
    + f'<path d="M75,226 L75,330 L265,330 L265,226" fill="#ffffff" stroke="{_ST}" stroke-width="10"/>'
    + "".join(f'<line x1="{x}" y1="146" x2="{x}" y2="240" stroke="#495057" stroke-width="5"/>'
              f'<rect x="{x - 9}" y="148" width="18" height="12" fill="#495057"/>'
              f'<rect x="{x - 9}" y="226" width="18" height="12" fill="#495057"/>' for x in (65, 275))
    + _up(130, 315, 245) + _up(170, 315, 245) + _up(210, 315, 245)
    + '<text x="170" y="352" text-anchor="middle" font-size="12" fill="#1971c2">Line pressure tries to lift the bonnet,</text>'
    + '<text x="170" y="368" text-anchor="middle" font-size="12" fill="#1971c2">working against the bolt load</text>'
    + '<text x="225" y="100" font-size="12" fill="#212529">Bonnet</text>'
    + '<text x="300" y="150" font-size="12" fill="#212529">Studs</text>'
    + '<text x="300" y="166" font-size="12" fill="#212529">and nuts</text>'
    + '<text x="300" y="198" font-size="12" font-weight="700" fill="#212529">Gasket</text>'
    + '<text x="300" y="262" font-size="12" fill="#212529">Body</text>'
    # ---------------- right panel: pressure seal
    + '<rect x="405" y="10" width="385" height="370" rx="12" fill="#f8f9fa" stroke="#dee2e6"/>'
    + f'<text x="597" y="36" text-anchor="middle" font-size="16" font-weight="700" fill="{_TX}">Pressure seal bonnet</text>'
    + '<line x1="580" y1="52" x2="580" y2="300" stroke="#495057" stroke-width="4"/>'
    # body walls with groove for thrust ring
    + f'<path d="M490,110 L510,110 L510,166 L500,166 L500,186 L510,186 L510,300 L490,300 Z" fill="{_LT}" stroke="{_ST}" stroke-width="2"/>'
    + f'<path d="M670,110 L650,110 L650,166 L660,166 L660,186 L650,186 L650,300 L670,300 Z" fill="{_LT}" stroke="{_ST}" stroke-width="2"/>'
    + f'<path d="M490,300 L490,335 L670,335 L670,300" fill="none" stroke="{_ST}" stroke-width="10"/>'
    # thrust ring segments in groove
    + f'<rect x="500" y="166" width="30" height="20" fill="{_C}" stroke="{_TX}" stroke-width="1.5"/>'
    + f'<rect x="630" y="166" width="30" height="20" fill="{_C}" stroke="{_TX}" stroke-width="1.5"/>'
    # gasket (seal ring) below thrust ring
    + f'<polygon points="510,186 532,186 532,196 516,212 510,212" fill="{_GK}"/>'
    + f'<polygon points="650,186 628,186 628,196 644,212 650,212" fill="{_GK}"/>'
    # bonnet head with tapered shoulder
    + f'<polygon points="512,216 518,212 532,198 628,198 642,212 648,216 648,262 512,262" fill="{_LT}" stroke="{_ST}" stroke-width="2"/>'
    + f'<rect x="555" y="96" width="50" height="102" fill="{_LT}" stroke="{_ST}" stroke-width="2"/>'
    # retainer plate and pull up bolts
    + '<rect x="480" y="98" width="200" height="12" fill="#adb5bd" stroke="#495057" stroke-width="1.5"/>'
    + "".join(f'<line x1="{x}" y1="86" x2="{x}" y2="200" stroke="#495057" stroke-width="4"/>'
              f'<rect x="{x - 8}" y="86" width="16" height="12" fill="#495057"/>' for x in (540, 620))
    + _up(545, 318, 270) + _up(580, 318, 270) + _up(615, 318, 270)
    + '<text x="580" y="352" text-anchor="middle" font-size="12" fill="#1971c2">Line pressure pushes the bonnet up,</text>'
    + '<text x="580" y="368" text-anchor="middle" font-size="12" fill="#1971c2">squeezing the seal ring harder</text>'
    + '<text x="686" y="96" font-size="12" fill="#212529">Pull up</text>'
    + '<text x="686" y="112" font-size="12" fill="#212529">bolts</text>'
    + '<text x="676" y="172" font-size="12" fill="#212529">Thrust</text>'
    + '<text x="676" y="188" font-size="12" fill="#212529">ring</text>'
    + '<text x="676" y="210" font-size="12" font-weight="700" fill="#212529">Seal ring</text>'
    + '<text x="676" y="246" font-size="12" fill="#212529">Bonnet</text>'
    + '<text x="676" y="290" font-size="12" fill="#212529">Body</text>'
)

BODY = [
    takeaways([
        "A bolted bonnet holds the gasket with studs and nuts, so rising line pressure works against the joint.",
        "A pressure seal bonnet uses line pressure to load its seal ring, so the joint gets tighter as pressure rises.",
        "Pressure seal designs usually start at Class 600; MSS SP 144 covers NPS 2 to NPS 50 in Classes 600 to 4500.",
        "Plan for hot torquing of pull up bolts, low pressure leaks and harder disassembly before choosing a pressure seal valve.",
    ]),
    p("The body to bonnet joint is the largest static seal on a gate, globe or check valve. Most " + link("/industrial-valves", "industrial valves") + " use one of two designs: a bolted bonnet with a gasket between flanges, or a <strong>pressure seal bonnet</strong> held inside the body neck. They behave very differently as line pressure rises and falls."),

    h2("how", "How Does Each Joint Seal?"),
    svg(_SVG, "Simplified sections. Left: bolted bonnet with gasket between bonnet and body flanges, held by studs. Right: pressure seal bonnet, where line pressure lifts the bonnet so its tapered shoulder squeezes the seal ring against a segmented thrust ring and the body bore.", 390),
    h3("Bolted bonnet"),
    p("Studs and nuts are tightened to a set torque and compress the gasket. As the piping reference site " + ext("https://www.wermac.org/valves/valves_pressure_seal.html", "Wermac explains") + ", the leak risk at this joint grows as system pressure rises, because pressure tries to lift the bonnet."),
    h3("Pressure seal"),
    p("The bonnet sits inside the body. Pull up bolts draw it up to seat the seal ring, and a segmented thrust ring in a body groove takes the load. Once the line is pressurised, the higher the pressure, the tighter the seal."),

    h2("gaskets", "Which Gaskets Do They Use?"),
    p("An article in " + ext("https://valvemagazine.com/articles/gaskets-are-not-created-equal/", "Valve Magazine on valve gaskets") + " sets out the usual choices by class for bolted bonnets."),
    table(["Joint", "Gasket", "Where it is used"], [
        ["Bolted, Class 150 gate", "Wavy soft carbon steel sheathed in graphite", "Rectangular bonnets"],
        ["Bolted, Class 300 and up to 1500 in refinery valves", "Fully contained spiral wound or Kammprofile", "Round bonnets to API 600 and related standards"],
        ["Bolted, above Class 300", "Ring type joint, softer than its grooves", "Often used, as is pressure seal"],
        ["Pressure seal", "Silver plated soft iron, or die formed graphite with metal caps", "Class 600 and above"],
    ]),
    p("Plain crush gaskets of PTFE, rubber or soft corrugated metal suit about 300 psi or less. A spiral wound gasket must be contained on both edges, and Valve Magazine warns it can fail catastrophically if the inner ring is missing."),

    h2("where", "Where Does Each Design Fit?"),
    rows([
        ("Bolted bonnet range", "Velan builds " + ext("https://www.velan.com/en/products/16/32?id=41", "API 600 bolted bonnet gate valves") + " in NPS 2 to 64, Class 150 to 1500, and bolted globe valves in NPS 2 1/2 to 14 up to Class 1500."),
        ("Pressure seal range", "Bonney Forge offers " + ext("https://bonneyforge.com/products/valves/pressure-seal-valves.php", "pressure seal valves") + " in NPS 1/2 to 24, Class 600 to 2500, designed to ASME B16.34 and MSS SP 144."),
        ("The standard", "MSS SP 144, first approved in 2012 and revised in 2020, covers pressure seal gate, globe and check valves in NPS 2 to 50 and Classes 600, 900, 1500, 2500 and 4500."),
        ("Typical service", "Main steam, feedwater and turbine bypass in power plants, plus refineries, chemical plants and pulp and paper."),
    ]),
    p("A pressure seal joint has no body to bonnet flanges or bolting that carry pressure. That saves weight and makes it easier to insulate a hot valve. Our " + link("/valve-pressure-classes-explained", "valve pressure classes guide") + " explains what each class number allows."),

    h2("force", "How Much Force Does the Pressure Add?"),
    p("The seal load is line pressure multiplied by the bonnet area. " + ext("https://pumpsandsystems.com/history-advantages-applications-pressure-seals", "Pumps and Systems") + " gives an example: 2,000 psi acting on a 10 inch bore produces about 157,000 lb of force on the gasket."),
    p("Check it yourself: a 10 inch circle has an area of about 78.5 square inches, and 78.5 × 2,000 is 157,000 lb. A bolted joint would need studs to hold that load. In a pressure seal valve the body and thrust ring carry it, which is why the design suits high pressure classes."),
    p("That reliance on line pressure is also the weak point. Bonney Forge notes that pressure seal valves rely on system pressure, so they are best applied in high pressure systems. Pumps and Systems puts the minimum operating pressure at more than 500 psi."),

    h2("history", "Where Did the Design Come From?"),
    p("Valve Magazine traces pressure assisted seals to Germany in the 1920s, with valve use from the mid 1940s. Pumps and Systems says use grew sharply in the late 1940s and early 1950s, when the aim was to take weight off large steam powered ships."),
    p("Wermac says many pressure seal designs weighed significantly less than bolted equivalents. None of the sources gives a like for like figure, but Bonney Forge's catalogue shows the scale: a 3 inch Class 600 pressure seal gate valve weighs 80 kg, and a 24 inch one 9,000 kg, or 9,250 kg in Class 900."),

    h2("problems", "What Can Go Wrong With a Pressure Seal Bonnet?"),
    checklist([
        ("Hot torquing", "Wermac notes that the seal ring takes a set after hydrotest, so many makers still ask for the pull up bolts to be retorqued once pressure and temperature settle."),
        ("Pressure drops", "Valve Magazine warns that the joint can leak if working pressure falls a lot and the bolts were not retorqued. Peaking plants that swing pressure are hard on the joint."),
        ("Thermal cycling", "Metal seal rings expand a lot with temperature. With combined thermal and pressure cycling they can weld themselves into the body, and the bore may need machining."),
        ("Cavity overpressure", "Bonney Forge warns that pressure can build in the body cavity of a closed valve whose bonnet stays hot, and offers equalising options."),
    ]),
    p("Graphite seal rings help on disassembly; Pumps and Systems says they rebound after every cycle and come out as easily as they go in. Test both designs to " + link("/api-598-valve-testing-explained", "API 598") + ", and see our " + link("/gate-valve-vs-globe-valve", "gate vs globe valve guide") + " or " + link("/gate-valves", "gate valve range") + " for the valve type itself."),

    h2("faq", "Frequently Asked Questions"),
    faq([
        ("Can a pressure seal valve be used in Class 150 or 300 service?", "The design is normally offered from Class 600 up. Because the seal depends on line pressure, low pressure service is better served by a bolted bonnet."),
        ("Do bolted bonnet studs need retorquing?", "Valve Magazine notes that shops now use hydraulic controlled torque wrenches instead of impact wrenches, partly because of fugitive emission concerns. Follow the maker's torque values for the gasket type."),
        ("Are there bonnets with no gasket at all?", "Yes. Valve Magazine mentions threaded and welded bonnets. See our " + link("/fugitive-emission-valve-packing-and-iso-15848", "fugitive emission guide") + " for stem sealing, which matters on every bonnet type."),
    ]),
]
