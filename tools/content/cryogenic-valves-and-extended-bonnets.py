META = {
    "category": "industrial-valve-guides",
    "title": "Cryogenic Valves and Extended Bonnets",
    "keyword": "cryogenic valve",
    "subtitle": "What counts as cryogenic service, how an extended bonnet keeps the packing warm, what MSS SP 134 and BS 6364 cover, which materials and seats survive, and why ball valves are vented",
    "meta_title": "Cryogenic Valves and Extended Bonnets Explained",
    "meta_description": "Cryogenic valves explained: the gas column in an extended bonnet, MSS SP 134 and BS 6364, extension lengths, CF8M and PCTFE, vented balls and installation.",
    "summary": "How cryogenic valves for LNG, nitrogen and oxygen work: the extended bonnet gas column, standards, extension lengths, materials, cavity relief and installation.",
    "card_title": "Cryogenic Valves and Extended Bonnets",
    "author": "SWME Technical Staff",
    "published": "2026-12-20",
    "status": "published",
    "sort_order": 23,
    "thumbnail": "thumbnail.webp",
}

_C = "#e67700"
_TX = "#a35400"

_SVG = (
    # cold insulation box
    '<rect x="60" y="280" width="420" height="110" fill="#e7f5ff" stroke="#74c0fc" stroke-width="2" stroke-dasharray="6 4"/>'
    + '<text x="74" y="380" font-size="12" fill="#1864ab">Cold insulation</text>'
    # pipe
    + '<rect x="60" y="318" width="420" height="40" fill="#a5d8ff" stroke="#495057" stroke-width="2"/>'
    + '<text x="352" y="343" font-size="12" fill="#1864ab">LNG, minus 162 °C</text>'
    # body
    + '<path d="M220,300 L320,300 L340,338 L320,376 L220,376 L200,338 Z" fill="#dee2e6" stroke="#495057" stroke-width="3"/>'
    # bonnet extension tube
    + '<rect x="254" y="110" width="32" height="190" fill="#f1f3f5" stroke="#495057" stroke-width="3"/>'
    # liquid inside lower bonnet, vapour above
    + '<rect x="257" y="250" width="26" height="48" fill="#a5d8ff"/>'
    + '<rect x="257" y="140" width="26" height="110" fill="#fff4e6"/>'
    # stem
    + '<line x1="270" y1="40" x2="270" y2="330" stroke="#212529" stroke-width="4"/>'
    # drip plate
    + '<rect x="200" y="200" width="140" height="8" fill="#868e96" stroke="#495057"/>'
    # packing gland
    + '<rect x="246" y="110" width="48" height="30" fill="#ffd8a8" stroke="#495057" stroke-width="2"/>'
    + '<line x1="254" y1="118" x2="286" y2="118" stroke="#a35400"/><line x1="254" y1="126" x2="286" y2="126" stroke="#a35400"/><line x1="254" y1="134" x2="286" y2="134" stroke="#a35400"/>'
    # yoke and handwheel
    + '<path d="M246,110 L230,60 L310,60 L294,110" fill="none" stroke="#495057" stroke-width="3"/>'
    + '<ellipse cx="270" cy="40" rx="60" ry="10" fill="none" stroke="#495057" stroke-width="4"/>'
    # labels
    + f'<line x1="332" y1="40" x2="520" y2="44" stroke="{_C}" stroke-width="1.5"/>'
    + f'<text x="528" y="40" font-size="14" font-weight="700" fill="{_TX}">Handwheel</text>'
    + '<text x="528" y="58" font-size="12" fill="#212529">well away from the cold zone</text>'
    + f'<line x1="296" y1="125" x2="520" y2="110" stroke="{_C}" stroke-width="1.5"/>'
    + f'<text x="528" y="106" font-size="14" font-weight="700" fill="{_TX}">Packing</text>'
    + '<text x="528" y="124" font-size="12" fill="#212529">kept above 0 °C, ideally above 8 °C</text>'
    + f'<line x1="342" y1="204" x2="520" y2="180" stroke="{_C}" stroke-width="1.5"/>'
    + f'<text x="528" y="176" font-size="14" font-weight="700" fill="{_TX}">Drip plate</text>'
    + '<text x="528" y="194" font-size="12" fill="#212529">sheds condensation off bolts and insulation</text>'
    + f'<line x1="286" y1="190" x2="520" y2="246" stroke="{_C}" stroke-width="1.5"/>'
    + f'<text x="528" y="242" font-size="14" font-weight="700" fill="{_TX}">Gas column</text>'
    + '<text x="528" y="260" font-size="12" fill="#212529">boiled off vapour insulates the stem</text>'
    + f'<line x1="286" y1="275" x2="520" y2="306" stroke="{_C}" stroke-width="1.5"/>'
    + f'<text x="528" y="302" font-size="14" font-weight="700" fill="{_TX}">Liquid in the lower bonnet</text>'
    + '<text x="528" y="320" font-size="12" fill="#212529">stem upright keeps it down here</text>'
)

BODY = [
    takeaways([
        "MSS SP 134 defines the cryogenic temperature range as minus 73 °C down to minus 254 °C.",
        "An extended bonnet lets liquid boil into a column of vapour, which insulates the stem so the packing and handwheel stay warm.",
        "Cold box valves need longer extensions than valves that are individually insulated.",
        "Liquid trapped in a closed cavity can expand more than 600 times as it warms, so cryogenic ball valves get a relief hole on the upstream side.",
    ]),
    p("One engineering guide describes a valve installed with its stem horizontal in LNG service. Liquid flooded the bonnet and the packing froze. A <strong>cryogenic valve</strong> from our " + link("/industrial-valves", "industrial valve range") + " is designed to prevent it."),
    h2("range", "What Counts as Cryogenic Service"),
    p("The " + ext("https://webstore.ansi.org/standards/mss/ansimsssp1342012", "MSS SP 134 standard") + " defines a cryogenic fluid as a gas that can be liquefied by cooling to minus 73 °C or lower. Its cryogenic temperature range runs from minus 73 °C to minus 254 °C."),
    p("Valve makers draw the line differently: one starts at minus 46 °C, another at minus 40 °C. Check the definition in your project specification, not a catalogue."),
    table(["Liquid", "Service temperature quoted"], [
        ["Propane (LPG storage)", "minus 42 °C"],
        ["Ethylene", "down to minus 104 °C"],
        ["LNG", "minus 162 °C"],
        ["Liquid oxygen", "minus 183 °C"],
        ["Liquid argon", "minus 186 °C"],
        ["Liquid nitrogen", "minus 196 °C"],
        ["Liquid helium", "minus 269 °C"],
    ]),
    p("Temperatures as listed in a " + ext("https://blog.projectmaterials.com/quick-answers/valves/what-is-cryogenic-valve/", "cryogenic valve overview") + ". Propane sits above the MSS range."),
    h2("bonnet", "How the Extended Bonnet of a Cryogenic Valve Works"),
    svg(_SVG, "Cryogenic gate valve with an extended bonnet: liquid stays in the lower bonnet, boiled off vapour forms an insulating gas column, and the packing, drip plate and handwheel sit above the cold insulation.", 400),
    p("MSS SP 134 calls the gas column the part of the extension that lets an insulating column of vapour form. Liquid that rises into the bonnet boils off, and the vapour above it insulates the stem, so the packing stays warm."),
    rows([
        ("Packing", "A maker's guide asks for the packing chamber to stay above 0 °C, ideally above 8 °C. Fluid escaping at a frozen stem can freeze and wear the packing."),
        ("Operator", "The extension moves the handwheel or actuator away from the cold zone, and the gland sits fully outside the insulation."),
        ("Drip plate", "A plate wider than the body bonnet flange, outside the insulation, keeps condensation off the bolts and the insulation."),
    ]),
    p("In a cold box the bonnet passes through the box wall, so the internals can be serviced from outside without hot work. Gate valves for this duty may use flexible or split wedges, and globe valves often use plug type discs."),
    p("Our guide to " + link("/fugitive-emission-valve-packing-and-iso-15848", "fugitive emission packing") + " covers how stem seals are tested for leaks."),
    h2("standards", "Standards and Extension Lengths"),
    h3("MSS SP 134"),
    p("It covers stainless steel and other alloy valves with body and bonnet extensions: gate, globe, ball, butterfly and check valves built to ASME B16.34, API 600, 602, 603, 608, 609 or API 6D. It sets extension lengths and a low temperature test in its own tables."),
    p("It separates cold box extensions, which must be longer, from non cold box extensions for valves insulated on their own."),
    h3("BS 6364 and Shell SPE 77/200"),
    p("A " + ext("https://www.cnmfrs.com/news/kosenvalve/media-hub/why-extended-bonnet-designs-used-in-cryogenic-valves.html", "valve maker's note on extended bonnets") + " says BS 6364 covers DN 15 to DN 500 and asks for at least 250 mm of extension outside a cold box. The same note says MSS non cold box extensions are generally longer, and its cold box ones shorter."),
    p("Shell SPE 77/200 covers DN 15 to DN 1200 across several temperature ranges. BS 6364 prototype tests cool the valve with liquid nitrogen or helium and measure seat and stem leakage while it cycles."),
    h2("materials", "Body, Trim and Seat Materials"),
    p("Austenitic stainless steel is the base. CF8M castings are used down to minus 196 °C, while LCB and LCC carbon steel castings stop at minus 46 °C. Our " + link("/valve-body-materials-wcb-lcc-cf8m-compared", "valve body materials guide") + " compares the grades."),
    p("Stems are chrome plated, nickel phosphorus plated or nitrided, and closure faces get cobalt chromium tungsten hard facing. One engineering guide names XM 19 (Nitronic 50) bar for stems."),
    p("Packing is PTFE or flexible graphite, and either one must stay above 0 °C. The same guide lists die formed graphite rated from minus 196 °C to 200 °C, with PTFE wiper rings."),
    p("Soft seats need care. Standard PTFE is suitable only to about minus 70 °C, so LNG service at minus 162 °C calls for modified materials such as PCTFE. See " + link("/ball-valve-seat-materials-explained", "ball valve seat materials") + " for the wider list."),
    h2("relief", "Trapped Liquid, Vented Balls and Installation"),
    p("Liquid locked in a closed cavity warms and boils. One maker puts the expansion of LNG at more than 600 times its liquid volume, so cryogenic valves need automatic cavity relief."),
    p("On a " + link("/ball-valves", "ball valve") + " this is usually a small hole drilled into the upstream side of the ball, so the valve has a flow direction and must go in the right way round."),
    checklist([
        ("Stem upright", "Fit the valve with the stem vertical or as close to it as the maker allows, so the gas column can form."),
        ("Relief side", "Point the cavity relief toward the upstream side."),
        ("Leak test", "Ask for the helium leak test at cryogenic temperature before the valve is insulated."),
        ("Drip plate", "Check it sits below the gland and is secure."),
    ]),
    h2("faq", "Frequently Asked Questions"),
    faq([
        ("Do check valves need an extended bonnet?", "Not always. MSS SP 134 notes that check valves may not require body or bonnet extensions; " + link("/check-valve-types-explained", "check valve types") + " explains the designs."),
        ("Is an API 598 test enough for a cryogenic valve?", "API 598 tests are usually run at ambient temperature with water or air. Cryogenic tests are extra; see " + link("/api-598-valve-testing-explained", "API 598 valve testing") + "."),
        ("Why test with helium?", "Helium is chosen for its small molecular size."),
        ("Which valve type should I use?", "In one supplier's summary, " + link("/globe-valves", "globe valves") + " suit throttling, ball valves quick isolation and " + link("/butterfly-valves", "butterfly valves") + " large bores. Our " + link("/blog/how-to-select-the-right-industrial-valve", "valve selection guide") + " covers the trade offs."),
    ]),
]
