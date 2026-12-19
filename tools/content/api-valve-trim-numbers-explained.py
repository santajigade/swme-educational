META = {
    "category": "industrial-valve-guides",
    "title": "API Valve Trim Numbers Explained",
    "keyword": "trim number",
    "subtitle": "What counts as trim in a gate, globe or check valve, what each common API trim number means for stem, disc and seat materials, and how to pick between trim 1, 5, 8, 12 and 16",
    "meta_title": "API Valve Trim Numbers Explained: Trim 1 to 18",
    "meta_description": "API valve trim numbers explained: which parts are trim, stem, disc and seat materials for trims 1 to 18, hardness, temperature limits and how to choose.",
    "summary": "What an API valve trim number tells you: the parts that count as trim, stem, disc and seat materials for the common trims, hardness, service limits and selection.",
    "card_title": "API Valve Trim Numbers",
    "author": "SWME Technical Staff",
    "published": "2026-12-19",
    "status": "published",
    "sort_order": 22,
    "thumbnail": "thumbnail.webp",
}

_C = "#e67700"
_TX = "#a35400"

_SVG = (
    # handwheel and yoke
    '<ellipse cx="400" cy="40" rx="70" ry="10" fill="none" stroke="#495057" stroke-width="4"/>'
    + '<line x1="345" y1="56" x2="345" y2="120" stroke="#495057" stroke-width="5"/>'
    + '<line x1="455" y1="56" x2="455" y2="120" stroke="#495057" stroke-width="5"/>'
    + '<line x1="345" y1="56" x2="455" y2="56" stroke="#495057" stroke-width="5"/>'
    # bonnet
    + '<path d="M350,120 L450,120 L450,175 L470,175 L470,190 L330,190 L330,175 L350,175 Z" fill="#dee2e6" stroke="#495057" stroke-width="2"/>'
    # packing
    + '<rect x="380" y="126" width="12" height="30" fill="#868e96"/><rect x="408" y="126" width="12" height="30" fill="#868e96"/>'
    # backseat bushing
    + f'<rect x="384" y="162" width="32" height="12" fill="{_C}"/>'
    # body
    + '<path d="M300,190 L500,190 L520,240 L700,240 L700,320 L520,320 L500,370 L300,370 L280,320 L100,320 L100,240 L280,240 Z" fill="#e9ecef" stroke="#495057" stroke-width="3"/>'
    # flow bore
    + '<rect x="100" y="250" width="600" height="60" fill="#fff"/>'
    # seat rings
    + f'<rect x="366" y="244" width="10" height="72" fill="{_C}"/>'
    + f'<rect x="424" y="244" width="10" height="72" fill="{_C}"/>'
    # wedge
    + '<polygon points="378,200 422,200 418,320 382,320" fill="#ced4da" stroke="#495057" stroke-width="2"/>'
    + f'<line x1="380" y1="230" x2="382" y2="318" stroke="{_C}" stroke-width="4"/>'
    + f'<line x1="420" y1="230" x2="418" y2="318" stroke="{_C}" stroke-width="4"/>'
    # stem
    + f'<rect x="395" y="30" width="10" height="172" fill="{_C}"/>'
    # labels
    + '<text x="560" y="70" font-size="13" font-weight="700" fill="#a35400">Stem (trim)</text>'
    + '<line x1="556" y1="66" x2="408" y2="90" stroke="#a35400"/>'
    + '<text x="560" y="150" font-size="13" font-weight="700" fill="#a35400">Backseat (trim)</text>'
    + '<line x1="556" y1="146" x2="418" y2="168" stroke="#a35400"/>'
    + '<text x="30" y="200" font-size="13" font-weight="700" fill="#a35400">Wedge faces (trim)</text>'
    + '<line x1="150" y1="206" x2="380" y2="260" stroke="#a35400"/>'
    + '<text x="560" y="390" font-size="13" font-weight="700" fill="#a35400">Seat rings (trim)</text>'
    + '<line x1="590" y1="378" x2="432" y2="312" stroke="#a35400"/>'
    + '<text x="30" y="110" font-size="13" fill="#495057">Packing and bonnet:</text>'
    + '<text x="30" y="126" font-size="13" fill="#495057">not trim</text>'
    + '<text x="140" y="390" font-size="13" fill="#495057">Body: not trim</text>'
)

BODY = [
    takeaways([
        "A trim number is a code for the materials of the replaceable internal parts that touch the flow: stem, seat surfaces, disc or wedge faces, and the backseat.",
        "Body, bonnet and packing also touch the fluid but are not part of the trim.",
        "Trim 8 is described as the universal general service trim and the standard trim for gate valves; trim 5 is the upgrade with hardfacing on both seat and disc.",
        "Suffix A trims, such as 5A and 8A, swap the cobalt hardfacing for a nickel chromium alloy where cobalt is not allowed.",
    ]),
    p("The <strong>trim number</strong> on a valve datasheet fixes what the stem, wedge and seats of our " + link("/gate-valves", "gate valves") + ", " + link("/globe-valves", "globe valves") + " and " + link("/check-valves", "check valves") + " are made of."),
    h2("chart", "The Common API Trim Number Chart"),
    p("The table below condenses a " + ext("https://www.wermac.org/valves/valves_general_trim.html", "reference on valve trim") + " and a " + ext("https://macombgroup.com/ASSETS/DOCUMENTS/CMS/EN/document/Macomb%20Trim%20Chart_062917.pdf", "supplier trim chart") + ". Both say they are for information only and point to the current API publications."),
    table(["Trim", "Stem", "Disc or wedge", "Seat", "Typical service"], [
        ["1", "410 (13Cr)", "F6, 200 HB", "410, 250 HB min", "Oil, vapour and general service"],
        ["2", "304", "304", "304", "Moderate pressure, corrosive"],
        ["5", "410", "Stellite 6, 350 HB min", "Stellite 6, 350 HB min", "High pressure, slightly erosive, to 650 °C"],
        ["5A", "410", "NiCr hardfacing", "NiCr hardfacing", "As trim 5 where cobalt is not allowed"],
        ["8", "410", "410, 250 HB min", "Stellite 6, 350 HB min", "Universal general service"],
        ["8A", "410", "F6, 250 HB min", "NiCr hardfacing", "As 8 where cobalt is not allowed"],
        ["9", "Monel", "Monel", "Monel", "Acids, alkalies, salt solutions"],
        ["10", "316", "316", "316", "Corrosion resistance; low temperature 316 valves"],
        ["12", "316", "316", "316 + Stellite 6", "As 10, medium pressure"],
        ["16", "316", "316 + Stellite 6", "316 + Stellite 6", "As 10, more erosive, higher pressure"],
    ]),
    p("HB is Brinell hardness. In most of these trims the seat is the harder face, and hardfacing is added as pressure and erosion rise."),
    h2("parts", "Which Parts Count as Trim"),
    svg(_SVG, "Cross section of a gate valve with the trim parts highlighted: stem, backseat bushing, wedge faces and seat rings. Body, bonnet and packing are not trim.", 400),
    p("Trim means the removable, replaceable internals that contact the medium: seats, disc, glands, spacers, guides, bushings and internal springs. Bushings and glands see different conditions from the seating faces, so they may use a different material."),
    p("How well a valve seals comes down to the interface between disc and seat. In a gate or globe valve the disc lifts off the seat and forms an annular opening; in rotary designs the disc slides past it. Our " + link("/gate-valve-vs-globe-valve", "gate valve vs globe valve") + " guide shows how each one closes."),
    h2("eight", "Trim 8 and Trim 5 in Gate Valves"),
    rows([
        ("Trim 8", "A 13Cr wedge against a Stellite hardfaced seat. Sources call it the standard trim for gate valves, for steam, gas and general service; the reference gives limits of 540 °C and 593 °C in different lines."),
        ("Trim 5", "Hardfacing on both the seat and the wedge, 350 HB minimum. Rated to 650 °C and described as excellent for high pressure water and steam."),
        ("Trim 1", "Plain 13Cr on every face, for oil, oil vapour and very low erosion service."),
        ("Trim 7", "A 13Cr wedge against a very hard 750 HB 13Cr seat, for higher pressure and more erosive service."),
    ]),
    p("The supplier chart describes trim 5 as the upgrade from trim 8 and trim 8 as suited to moderate pressure. The " + link("/industrial-valves", "industrial valve range") + " page lists the valve types offered in each trim."),
    h2("alloys", "Stainless, Monel and Alloy 20 Trims"),
    p("Trims 2, 3, 9, 10 and 13 use one alloy for every face: 304, 310, Monel, 316 and Alloy 20 respectively. Each has a hardfaced sibling for higher pressure or erosion."),
    rows([
        ("Monel family", "Trim 9 is plain Monel 400, resisting sea water, chlorine and alkylation service. Trim 11 adds a Stellite seat."),
        ("316 family", "Trim 10 is plain 316, the standard for low temperature 316 valves. Trim 12 hardfaces the seat, and trim 16 hardfaces seat and disc."),
        ("Alloy 20 family", "Trim 13 handles very corrosive service at moderate pressure from minus 45 to 320 °C. Trim 14 adds a Stellite seat."),
        ("High temperature", "Trim 17, in 347 with hardfacing, combines corrosion resistance with heat resistance up to 800 °C."),
    ]),
    p("The trim has to suit the body. Our comparison of " + link("/valve-body-materials-wcb-lcc-cf8m-compared", "WCB, LCC and CF8M valve bodies") + " covers that side of the selection."),
    h2("reading", "Reading a Trim Number on a Datasheet"),
    p("Worked case one: a carbon steel gate valve for a refinery steam header is offered as trim 8. That gives a 410 stem, a 13Cr wedge and Stellite seats, which fits general steam service; trim 5 is the upgrade if the line is high pressure or erosive."),
    p("Worked case two: a project bans cobalt in the process. Trim 5A or 8A keeps the same layout with nickel chromium hardfacing in place of Stellite."),
    p("Worked case three: a 316 valve on a corrosive, slightly erosive service at medium pressure. Trim 12 keeps 316 everywhere and adds a hardfaced seat."),
    dyk("Sour service is not just a trim number. The reference lists a separate NACE trim of specially treated 316 or 410 combined with B7M bolts and 2HM nuts. Makers may also use their own numbering, so confirm the materials behind the number on each quotation."),
    p("Seat leakage is checked after assembly whatever the trim; see our guide to " + link("/api-598-valve-testing-explained", "API 598 valve testing") + ", and the " + link("/blog/how-to-select-the-right-industrial-valve", "industrial valve selection guide") + " for the wider choice."),
    h2("faq", "Frequently Asked Questions"),
    faq([
        ("Does a higher trim number mean a better valve?", "No. The number is a code, not a grade. Trim 10 is plain 316 and is not an upgrade on trim 5; each suits a different fluid and pressure."),
        ("What is full Stellite trim?", "A fully hardfaced trim for abrasive and severe services up to 650 °C, listed in the reference as a special trim outside the numbered range."),
        ("Is trim 12 suitable for sour service?", "Not by its number alone. The reference treats NACE trim as a separate specification, so state the sour service requirement on the enquiry and ask the maker to confirm it."),
        ("Can I change the trim of an installed valve?", "Trim parts are replaceable by design, so a valve shop can fit new seats and a new wedge. The body still has to suit the new service, so check its material and rating too."),
    ]),
]
