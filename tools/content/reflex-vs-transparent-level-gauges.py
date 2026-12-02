META = {
    "category": "level-measurement-guides",
    "title": "Reflex vs Transparent Level Gauges: How They Work and When to Use Each",
    "keyword": "reflex vs transparent level gauges",
    "subtitle": "Prism glass and total reflection, through vision with an illuminator, steam service and mica shields, pressure ratings, ball check gauge cocks, glass replacement and torque",
    "meta_title": "Reflex vs Transparent Level Gauges Compared",
    "meta_description": "Reflex vs transparent level gauges: how prism and through vision glass work, which fluids suit each, steam and mica shields, ratings, valves and maintenance.",
    "summary": "How reflex and transparent glass level gauges show the liquid level, which one suits clean liquids, interfaces, corrosive fluids and boiler steam, and how to keep the glass safe.",
    "card_title": "Reflex vs Transparent Level Gauges",
    "author": "SWME Technical Staff",
    "published": "2026-12-02",
    "status": "published",
    "sort_order": 12,
    "thumbnail": "thumbnail.webp",
    "infographic": {
        "layout": "compare",
        "title": "Reflex or Transparent?",
        "alt": "Infographic comparing reflex and transparent glass level gauges: how each shows the level, which fluids suit it and their pressure limits",
        "columns": [
            ["Reflex", [
                "One prism glass per section",
                "Liquid dark, vapour silver",
                "Clean, colourless liquids",
                "No interface reading",
                "Never fitted with shields",
            ]],
            ["Transparent", [
                "Two flat glasses, light from behind",
                "Shows colour and interface",
                "Dirty, viscous, corrosive fluids",
                "Mica shields for boiler steam",
                "Illuminator for dark areas",
            ]],
        ],
    },
}

_C = "#0c8599"
_T = "#0a5f6d"


def _t(x, y, s, size=13, w="700", fill=_T, anchor="middle"):
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{size}" font-weight="{w}" fill="{fill}">{s}</text>'


def _prisms(x, y0, y1, step=20, depth=10):
    pts = [f"{x},{y0}"]
    y = y0
    while y < y1:
        pts.append(f"{x + depth},{y + step / 2:.0f}")
        pts.append(f"{x},{y + step}")
        y += step
    return " ".join(pts)


_LS = 200  # liquid surface y

_diag = (
    '<defs><marker id="rt" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto">'
    '<path d="M0,0 L10,5 L0,10 z" fill="#f08c00"/></marker></defs>'
    # ---------- reflex panel
    + _t(200, 30, "Reflex gauge (section)", 15, "700", _T)
    + '<rect x="250" y="60" width="40" height="260" fill="#adb5bd"/>'  # metal back of body
    + f'<rect x="166" y="60" width="84" height="{_LS - 60}" fill="#f8f9fa"/>'
    + f'<rect x="166" y="{_LS}" width="84" height="{320 - _LS}" fill="#99e9f2"/>'
    + f'<line x1="166" y1="{_LS}" x2="250" y2="{_LS}" stroke="#0c8599" stroke-width="2"/>'
    # glass: vapour part silver, liquid part dark
    + f'<polygon points="140,60 {_prisms(156, 60, _LS)} 140,{_LS}" fill="#e9ecef" stroke="#495057" stroke-width="1.5"/>'
    + f'<polygon points="140,{_LS} {_prisms(156, _LS, 320)} 140,320" fill="#343a40" stroke="#495057" stroke-width="1.5"/>'
    + _t(208, 130, "Vapour", 12, "700", "#495057")
    + _t(208, 300, "Liquid", 12, "700", _T)
    # rays: vapour reflected back, liquid passes into liquid
    + '<line x1="60" y1="120" x2="152" y2="120" stroke="#f08c00" stroke-width="2.5" marker-end="url(#rt)"/>'
    + '<line x1="152" y1="132" x2="60" y2="132" stroke="#f08c00" stroke-width="2.5" marker-end="url(#rt)"/>'
    + '<line x1="60" y1="260" x2="230" y2="260" stroke="#f08c00" stroke-width="2.5" marker-end="url(#rt)"/>'
    + _t(20, 82, "Totally reflected:", 12, "700", "#a35400", "start")
    + _t(20, 98, "glass looks silver", 12, "400", "#555", "start")
    + _t(20, 290, "Light enters", 12, "700", "#a35400", "start")
    + _t(20, 306, "the liquid: glass", 12, "400", "#555", "start") + _t(20, 322, "looks dark", 12, "400", "#555", "start")
    + _t(200, 345, "Prism grooves face the liquid", 12, "400", "#555")
    # ---------- transparent panel
    + _t(600, 30, "Transparent gauge (section)", 15, "700", _T)
    + '<rect x="540" y="60" width="22" height="260" fill="#e3fafc" stroke="#495057" stroke-width="1.5"/>'
    + '<rect x="658" y="60" width="22" height="260" fill="#e3fafc" stroke="#495057" stroke-width="1.5"/>'
    + f'<rect x="562" y="60" width="96" height="{_LS - 60}" fill="#f8f9fa"/>'
    + f'<rect x="562" y="{_LS}" width="96" height="{320 - _LS}" fill="#ffe8a1"/>'
    + f'<line x1="562" y1="{_LS}" x2="658" y2="{_LS}" stroke="#e67700" stroke-width="2"/>'
    + _t(610, 130, "Vapour", 12, "700", "#495057")
    + _t(610, 270, "Liquid", 12, "700", "#a35400")
    + '<rect x="720" y="80" width="30" height="220" rx="6" fill="#fff3bf" stroke="#f08c00" stroke-width="2"/>'
    + _t(735, 335, "Illuminator", 12, "700", "#a35400")
    + '<line x1="716" y1="150" x2="470" y2="150" stroke="#f08c00" stroke-width="2.5" marker-end="url(#rt)"/>'
    + '<line x1="716" y1="250" x2="470" y2="250" stroke="#f08c00" stroke-width="2.5" marker-end="url(#rt)"/>'
    + _t(415, 92, "Light passes", 12, "700", "#a35400", "start")
    + _t(415, 108, "through both glasses", 12, "400", "#555", "start")
    + _t(610, 345, "Colour and interface visible", 12, "400", "#555")
    + '<line x1="400" y1="50" x2="400" y2="340" stroke="#dee2e6" stroke-width="1.5"/>'
)

BODY = [
    takeaways([
        "A reflex gauge uses prism grooves on one glass: vapour reflects light back and looks silver, liquid lets light through and looks dark.",
        "A transparent gauge has a glass on each side and is lit from behind, so you see the liquid itself, its colour and any interface.",
        "Reflex suits clean, colourless liquids. Transparent suits interfaces, dirty, viscous, coloured or corrosive liquids and high pressure steam.",
        "Steam boiler water attacks glass: WIKA calls for transparent gauges with mica shields above 35 bar, and shields must never go in a reflex gauge.",
    ]),
    p("The choice of <strong>reflex vs transparent level gauges</strong> comes down to the liquid: how clean it is, whether you need to see an interface, and whether it will attack the glass. SWME supplies both types alongside magnetic " + link("/level-gauges", "level gauges") + " for oil and gas, power and water plants in the UAE."),
    toc([("reflex", "How a reflex gauge works"), ("transparent", "How a transparent gauge works"), ("choose", "Reflex vs transparent level gauges: which to use"),
         ("steam", "Steam service and shields"), ("glass", "Glass, sizes and ratings"), ("valves", "Valves and multi section gauges"),
         ("maint", "Installation and maintenance"), ("mlg", "Glass or magnetic?"), ("mistakes", "Common mistakes"), ("faq", "FAQ")]),
    h2("reflex", "How a Reflex Level Gauge Works"),
    p("A reflex gauge has a single glass in each section, flat on the outside and cut with prism grooves on the side facing the liquid. Wermac's page on " + ext("https://wermac.org/specials/levelgauge.html", "reflex, transparent and magnetic level gauges") + " explains that the grooves have a 90° section, so light from the observer meets the glass at about 45°. Where liquid fills the grooves, the critical angle is always above 45°, so the light passes into the liquid and that part of the glass looks nearly black. Where there is vapour, the light exceeds the critical angle and is totally reflected back to the observer, so the glass looks bright silver."),
    p("Control Engineering's article on " + ext("https://www.controleng.com/how-reflex-level-gauges-work", "how reflex level gauges work") + " describes the same effect as the different refractive indices of vapour and liquid. Daylight is enough; at night you need artificial light."),
    h2("transparent", "How a Transparent Level Gauge Works"),
    p("A transparent gauge holds the liquid between two flat glasses, one facing the observer and one at the back. Emerson's " + ext("https://d1-live.emerson.com/documents/automation/data-sheets-models-rl-tl-direct-reading-liquid-level-gages-penberthy-en-en-5198114.pdf", "Penberthy RL and TL data sheet") + " explains that light enters from the side opposite the observer, so you see both the level and the character of the liquid. Illuminators are offered for dark locations; Penberthy LED illuminators come up to 1880 mm long and can be chained."),
    svg(_diag, "Section through a reflex gauge, where prism grooves reflect light in the vapour zone and pass it into the liquid, and a transparent gauge, where light from an illuminator passes through two glasses", 360),
    INFOGRAPHIC,
    h2("choose", "Reflex vs Transparent Level Gauges: Which to Use"),
    p("A guide to " + ext("https://instrumentationtools.com/level-gauge-design", "level gauge design") + " puts reflex on clean, colourless liquids such as water and hydrocarbons, but not on interfaces. It puts transparent on acids, caustics, dirty or viscous liquids, coloured liquids and interfaces. Wermac adds that reflex is not suitable when you need to see the liquid colour or read an interface, or for high pressure steam and corrosive fluids such as hot alkaline solutions or hydrofluoric acid, which need shields. For interface work in general, see our " + link("/interface-level-measurement-basics", "interface level measurement guide") + "."),
    table(["Item", "Reflex", "Transparent"], [
        ["Glass", "One prism glass per section", "Two flat glasses per section"],
        ["What you see", "Dark liquid, silver vapour", "The liquid itself, its colour and interface"],
        ["Lighting", "Daylight; lamp at night", "Light from behind; illuminator in dark areas"],
        ["Interface", "No", "Yes"],
        ["Shields", "Never", "Mica or PCTFE for corrosive service and steam"],
        ["KLINGER Italy range", "Up to 32 bar", "Up to 120 bar in steam"],
        ["Penberthy RL and TL (non steam)", "165 barg at size 1, 124 barg at size 9", "138 barg at size 1, 34 barg at size 9"],
    ]),
    p("Ratings are from the KLINGER Italy " + ext("https://cdn.shopify.com/s/files/1/0018/5152/3185/files/EN_Klinger-Italy_LLG-Reflex-2015.pdf", "reflex level gauge catalogue") + " and the Penberthy data sheet above, where the RL and TL range covers temperatures of minus 29 to 316 °C outside steam service. Note how the transparent rating falls far more as the glass gets longer."),
    h2("steam", "Steam Service and Mica Shields"),
    p("Boiler water corrodes glass. WIKA's page on " + ext("https://www.wika.com/redesign/en-sg/glass_level_gauges.WIKA", "glass level gauges") + " says transparent gauges are the most suitable for steam above 35 bar, and that mica shields have to be used there to protect the glass from corrosion by the boiler water. The MAXOS glass data agrees: with saturated steam or hot water directly on the glass the limit is 35 bar at 243 °C, and with mica protection it rises to 103 bar at 320 °C."),
    p("Penberthy offers mica and PCTFE shields for transparent gauges only and states that shields must never be used in reflex gauges. Its RL and TL models are not recommended for steam and water at all; for boilers it offers armoured transparent models with mica shields, the " + ext("https://www.emerson.com/documents/automation/data-sheets-penberthy-series-tsl-tsm-liquid-level-gauges-penberthy-en-en-8045478.pdf", "TSL and TSM steam gauges") + ", rated 45 bar at 258 °C and 103 bar at 313 °C. KLINGER Italy's " + ext("https://cdn.shopify.com/s/files/1/0018/5152/3185/files/EN_Klinger-Italy_LLG-Transparent-2015_2.pdf", "transparent gauge range") + " lists steam ratings from 15 bar at 202 °C up to 120 bar at 323 °C."),
    dyk("Penberthy notes that an opaque liquid in a reflex gauge shows as a solid white column, because the light can no longer pass into the liquid."),
    h2("glass", "Glass, Sizes and Ratings"),
    p("Gauge glass is tempered borosilicate. MAXOS supplies reflex and transparent glasses to DIN 7080 and DIN 7081 in SUPRAX 8488 borosilicate, rated to 300 °C on the glass, or 320 °C with mica, with a thermal shock resistance of 265 K. Outside steam, the same data gives 280 bar at 38 °C for non corrosive service. KLINGER uses extra hard borosilicate to DIN 7081 in standard sizes I to IX. MAXOS lists gauge glass sizes 0 to 11, from 95 to 400 mm long."),
    h2("valves", "Valves and Multi Section Gauges"),
    p("The level gauge design guide calls for forged offset gauge cocks with an integral ball check and a back seating stem, with vent and drain valves fitted with nipples and caps. If the glass breaks, the pressure drop seats the ball checks and stops the loss of vessel contents, as Emerson's " + ext("https://emerson.com/documents/automation/product-data-sheet-tubular-glass-gauges-gagecocks-penberthy-regulators-en-en-5403428.pdf", "gauge cock data sheet") + " explains. Offset cocks also let you push a brush through the vent and drain to clean the glass."),
    p("The same design guide limits a single gauge to 1500 mm visible length. Where one gauge cannot cover the range, use several gauges with overlapping visible ranges. Penberthy builds single gauges of 1 to 10 sections, from 95 to 3550 mm visible length."),
    h2("maint", "Installation and Maintenance"),
    p("Emerson's " + ext("https://www.emerson.com/documents/automation/manual-flat-glass-gages-series-u-penberthy-en-en-5198106.pdf", "Penberthy Series U manual") + " gives the essentials:"),
    checklist([
        ("Bring it into service slowly", "Rapid pressurisation or sudden temperature changes may break the glass."),
        ("Support the piping", "The gauge must not carry pipe weight, or it may leak or break."),
        ("Torque in steps", "Use a torque wrench in 7 Nm steps in a Z pattern, up to 81 to 88 Nm for the listed gaskets. On multi section gauges start at the centre and work outward."),
        ("Inspect the glass", "Look for clouding, etching or scratches with light at about 45°. Etching can mean the fluid is not compatible with the glass."),
        ("Replace, never reuse", "Never reuse glass, cushions or gaskets. Use a replacement kit and clean with glass cleaner and a soft cloth."),
    ]),
    h2("mlg", "Glass or Magnetic?"),
    p("Emerson's " + ext("https://emerson.com/documents/automation/flyer-rosemount-magnetic-level-indicators-en-9205330.pdf", "Rosemount magnetic level indicator flyer") + " points out that glass is not ideal as a pressure retaining material, that a leak exposes people and the environment to the process, and that sight glasses cloud over time and can only be read from close by. One engineering specification quoted in the design guide prefers magnetic gauges over gauge glasses, especially for toxic, sour or viscous liquids. Our guide to " + link("/how-a-magnetic-level-gauge-works", "how a magnetic level gauge works") + " covers that option, and these " + ext("https://www.instrumentationblog.in/category/process-instrumentation/level-measurement/", "level measurement articles") + " cover the wider field."),
    twocol([
        ("Choose reflex for", "bi-droplet", ["Clean, colourless liquids", "Water and light hydrocarbons", "Higher pressure on long glasses outside steam", "Sites where daylight reading is enough"]),
        ("Choose transparent for", "bi-eye", ["Interfaces and coloured liquids", "Dirty or viscous liquids", "Acids and caustics, with shields", "Boiler steam above 35 bar, with mica"]),
    ]),
    h2("mistakes", "Common Mistakes to Avoid"),
    mistakes([
        ("Using a reflex gauge on an interface.", "It shows only dark or silver, so the interface is invisible."),
        ("Fitting a shield in a reflex gauge.", "Penberthy says shields must never be used in reflex gauges."),
        ("Running boiler steam on bare glass.", "Above 35 bar, WIKA calls for transparent gauges with mica shields."),
        ("Leaving out ball checks on hazardous service.", "They are what stops the vessel emptying if the glass breaks."),
        ("Reusing gaskets after a glass change.", "Always fit a new kit and torque it in steps."),
    ]),
    h2("faq", "Frequently Asked Questions"),
    faq([
        ("Which is better, reflex or transparent?", "Neither in general. Reflex gives a clear dark and silver reading on clean liquids; transparent is needed for interfaces, coloured, dirty or corrosive liquids and high pressure steam."),
        ("Why does the liquid look black in a reflex gauge?", "In the liquid zone the light passes through the prisms into the liquid instead of being reflected, so little light returns to your eye."),
        ("Can I fit an illuminator to a reflex gauge?", "Reflex gauges work with front light: daylight, or a lamp at night. Illuminators that shine from behind are offered for transparent gauges."),
    ]),
]
