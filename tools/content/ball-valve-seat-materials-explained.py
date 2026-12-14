META = {
    "category": "industrial-valve-guides",
    "title": "Ball Valve Seat Materials: PTFE, RPTFE, PEEK and Metal Seated",
    "keyword": "ball valve seat",
    "subtitle": "Temperature and pressure limits for PTFE, filled PTFE, TFM, PEEK, acetal, Devlon, UHMWPE and metal seats from maker charts, the chemicals each one cannot take, steam limits, torque and what changes when you go metal seated",
    "meta_title": "Ball Valve Seat Materials: PTFE, RPTFE, PEEK, Metal",
    "meta_description": "Ball valve seat materials compared: PTFE, RPTFE, TFM, PEEK, acetal, UHMWPE and metal seats, with temperature limits, chemical limits, steam and torque.",
    "summary": "How PTFE, RPTFE, TFM, PEEK, acetal, Devlon, UHMWPE and metal seats compare on temperature, pressure, chemicals, steam and torque, with figures from Habonim, AT Controls, Valmet and Emerson.",
    "card_title": "Ball Valve Seat Materials Compared",
    "author": "SWME Technical Staff",
    "published": "2026-12-14",
    "status": "published",
    "sort_order": 19,
    "thumbnail": "thumbnail.webp",
}


def _chart():
    rows = [("Virgin PTFE", -60, 230), ("TFM (modified PTFE)", -200, 230), ("Carbon filled PTFE", -200, 230),
            ("PEEK", -40, 260), ("Delrin (acetal)", -40, 80), ("Devlon", -60, 125), ("UHMWPE", -100, 93)]
    X = lambda t: 230 + (t + 200) * 530 / 900
    out = []
    for t in range(-200, 701, 100):
        x = X(t)
        out.append(f'<line x1="{x:.0f}" y1="40" x2="{x:.0f}" y2="330" stroke="#e9ecef" stroke-width="1"/>')
        out.append(f'<text x="{x:.0f}" y="350" text-anchor="middle" font-size="12" fill="#495057">{t}</text>')
    out.append(f'<line x1="{X(0):.0f}" y1="40" x2="{X(0):.0f}" y2="330" stroke="#adb5bd" stroke-width="1.5"/>')
    for i, (n, a, b) in enumerate(rows):
        y = 50 + i * 34
        out.append(f'<text x="220" y="{y + 16}" text-anchor="end" font-size="13" font-weight="600" fill="#212529">{n}</text>')
        out.append(f'<rect x="{X(a):.0f}" y="{y}" width="{X(b) - X(a):.0f}" height="22" rx="4" fill="#e67700" fill-opacity="0.85"/>')
        out.append(f'<text x="{X(b) + 6:.0f}" y="{y + 16}" font-size="12" fill="#495057">{a} to {b}</text>')
    y = 50 + 7 * 34
    out.append(f'<text x="220" y="{y + 16}" text-anchor="end" font-size="13" font-weight="600" fill="#212529">Metal seat</text>')
    out.append(f'<line x1="{X(230):.0f}" y1="{y + 11}" x2="{X(650):.0f}" y2="{y + 11}" stroke="#a35400" stroke-width="3" stroke-dasharray="6 4"/>')
    out.append(f'<circle cx="{X(650):.0f}" cy="{y + 11}" r="6" fill="#a35400"/>')
    out.append(f'<text x="{X(650) - 10:.0f}" y="{y + 30}" text-anchor="end" font-size="12" fill="#495057">upper limit 650</text>')
    out.append('<text x="495" y="378" text-anchor="middle" font-size="13" fill="#212529">Seat temperature range, °C</text>')
    return "".join(out)


BODY = [
    takeaways([
        "Virgin PTFE gives the lowest torque and the widest chemical resistance, but creeps under load and loses pressure rating quickly with temperature.",
        "Glass or carbon filled PTFE (RPTFE) is the common default for floating ball valves; AT Controls rates it to 2,000 psi against 1,000 psi for virgin PTFE.",
        "PEEK takes the highest temperature of the common polymers (260 to 316 °C depending on maker) and handles steam, but not chlorine or sulfuric acid.",
        "Acetal, Devlon and nylon carry very high pressure at low temperature and are mostly trunnion valve seats.",
        "Metal seats go where polymers fail: slurries, scaling fluids and temperatures up to 500 °C or more, at the cost of higher torque and a Class V or VI leakage rating.",
    ]),
    p("The seat decides how tight a " + link("/ball-valves", "ball valve") + " shuts, how hot it can run and which fluids it can see. The figures below for each <strong>ball valve seat</strong> material come from seat charts published by valve makers."),
    h2("table", "Seat Materials Side by Side"),
    p("Temperatures and pressure classes are from Habonim's " + ext("https://habonim.com/wp-content/uploads/2024/11/Seat-Characteristics-v2.pdf", "seat characteristics chart") + " unless another source is named. Limits vary by maker, size and seat design, so always use the chart for the valve you buy."),
    table(["Seat", "Temperature (Habonim)", "Pressure", "Main strengths", "Avoid"],
          [["Virgin PTFE", "-60 to 230 °C", "70 bar", "Low torque, almost universal chemical resistance", "Molten alkali metals, fluorine"],
           ["Glass filled PTFE (RPTFE)", "Up to 450 °F (232 °C) per AT Controls", "2,000 psi (AT Controls)", "Less deformation under load", "Caustic service, steam"],
           ["Carbon filled PTFE", "-200 to 230 °C", "Class 800", "Reduced creep", "Nitric and sulfuric acid, aqua regia"],
           ["TFM (modified PTFE)", "-200 to 230 °C", "Class 800", "Smoother, less porous, low torque", ""],
           ["PEEK", "-40 to 260 °C", "Class 2500", "High temperature, steam", "Chlorine, bromine, sulfuric acid, thermal shock"],
           ["Delrin (acetal)", "-40 to 80 °C", "Class 2500", "High pressure", "Oxygen, acetic acid, ammonia, chlorine"],
           ["Devlon", "-60 to 125 °C", "Trunnion seats only", "High pressure", ""],
           ["UHMWPE", "-100 to 93 °C", "Class 600", "Nuclear and tobacco use", "Aromatic and halogenated hydrocarbons, strong oxidisers"],
           ["Metal (coated)", "Up to 650 °C", "Valve rating", "Slurries, scaling, high temperature", ""]]),
    p("Chemical limits come from Habonim, AT Controls' " + ext("https://www.a-tcontrols.com/userdocs/documents/di00095.pdf", "seat and seal data sheet") + " and Milwaukee Valve's " + ext("https://www.milwaukeevalve.com/wp-content/uploads/technical-service-information/BVSeatSelection.pdf", "ball valve seat selection guide") + "."),
    h2("ptfe", "PTFE and Its Filled Versions"),
    h3("Virgin PTFE"),
    p("Valmet's " + ext("https://www.valmet.com/globalassets/sharepoint/imported/t140-1en.pdf", "Jamesbury seat bulletin") + " rates PTFE from -73 to 204 °C. Milwaukee lists only molten alkali metals, fluorine and a few fluorochemicals as unsuitable, and Swagelok's " + ext("https://www.swagelok.com/downloads/webcatalogs/en/MS-01-146.pdf", "60 Series ball valve catalog") + " specifies virgin PTFE for chlorine service."),
    p("The weakness is creep, or cold flow. A " + ext("https://fluorocarbon.co.uk/resources/blog/what-causes-valve-seat-failure-in-oil-and-gas-applications-common-causes-and-solutions/", "seal maker's note on seat failure") + " explains that sealing force drops as virgin PTFE creeps, until the valve leaks. Fillers reduce this sharply."),
    h3("RPTFE, carbon filled and TFM"),
    p("AT Controls calls 85% PTFE with 15% glass the standard seat for most floating ball valves. Milwaukee calls glass filled RPTFE the industry workhorse but does not recommend it for steam; its carbon graphite grade handles low pressure steam below 250 psi."),
    p("Modified PTFE such as TFM is smoother and less porous, with less creep and better resistance to permeation. Valmet allows filled PTFE to 260 °C in smaller Series 7000 and 9000 valves and 232 °C in larger sizes."),
    h2("chart", "Temperature Ranges at a Glance"),
    svg(_chart(), "Ball valve seat temperature ranges from Habonim's seat chart. Habonim gives only an upper limit for metal seats, so the dashed line marks that limit, not a range.", 390),
    p("The chart shows why PEEK is the step up from filled PTFE: about 30 °C more at the top end and a much higher pressure class. Habonim's " + ext("https://habonim.com/wp-content/uploads/2024/08/Polymer-Characteristics-v1.pdf", "polymer notes") + " say UHMWPE must not exceed 60 °C, against 93 °C in its seat chart, so ask which applies."),
    dyk("A ball valve's pressure rating depends on its seat as well as its body. AT Controls rates virgin PTFE at 1,000 psi at room temperature and PEEK at 6,000 psi, with PEEK needing a 17/4 PH stem."),
    h2("peek", "PEEK, Acetal and the Other High Pressure Seats"),
    p("PEEK limits vary by source: 260 °C from Habonim, 288 °C from Valmet and 316 °C from Sharpe's " + ext("https://www.asc-es.com/resource/EB-2002+Ball+Valve+Seat+and+Seal+Materials", "seat and seal materials bulletin") + ". Valmet rates PEEK seats for saturated steam shutoff up to 475 psi (33 bar)."),
    p("Milwaukee notes PEEK does not suffer hydrolysis, and Swagelok makes carbon filled PEEK the standard seat in its steam valves. Habonim describes its torque as relatively high."),
    h3("Acetal, Devlon, nylon and UHMWPE"),
    p("AT Controls rates acetal at -40 to 180 °F and 6,000 psi, and says nylon is common in low temperature trunnion valves. Milwaukee notes UHMWPE is used in nuclear plants where PTFE is not allowed. See our " + link("/floating-vs-trunnion-ball-valves", "floating vs trunnion guide") + " for where these seats sit."),
    h2("metal", "When the Ball Valve Seat Has to Be Metal"),
    p("Emerson's " + ext("https://emerson.com/documents/automation/data-sheets-metaltite-metal-seated-ball-valves-data-sheet-ktm-en-en-5196424.pdf", "KTM Metaltite data sheet") + " lists dirty, viscous, scaling, corrosive and erosive fluids, slurries and pulp stock. The seats are usually stellited and the ball is coated with hard chrome, tungsten carbide or chrome carbide."),
    p("Ball and seat are lapped together for shutoff, rated to ANSI/FCI 70 2 Class V, with Class VI as an option. Metaltite runs from -29 to 500 °C, or up to 450 °C in oxidising conditions. Bray's " + ext("https://www.bray.com/docs/default-source/technical-bulletin/tb-1010_f15_f30-metal-seated.pdf", "metal seated F15 and F30 bulletin") + " makes its Class VI version unidirectional, with a spring loaded upstream seat."),
    h3("Torque and testing"),
    p("Sharpe's " + ext("https://www.asc-es.com/resource/EB+2001+Sharpe+Valve+Torque+and+Actuator+Torque+Determination+Bulletin", "torque bulletin") + " says softer seats such as PTFE or TFM give lower torque, and applies a factor of 2.00 for slurries and 1.50 for dirty gas. Our " + link("/api-598-valve-testing-explained", "API 598 testing guide") + " covers the shop leak test."),
    h2("choose", "Choosing a Ball Valve Seat"),
    checklist([
        ("Temperature", "Find the maximum process and cleaning temperature, then check the seat curve, not just the material's upper limit."),
        ("Chemistry", "Check every fluid, including cleaning agents, against the exclusions in the table."),
        ("Steam", "Use PEEK or carbon filled grades within the maker's steam rating; avoid glass filled RPTFE."),
        ("Solids", "Slurries and scaling fluids point to metal seats and a larger actuator."),
        ("Fire", "Soft seats burn away in a fire, so specify a " + link("/fire-safe-valves-api-607-vs-api-6fa", "fire safe design") + " where the line needs one."),
    ]),
    p("Our " + link("/blog/how-to-select-the-right-industrial-valve", "valve selection article") + " and the " + ext("https://www.instrumentationblog.in/on-off-valve-types-working/", "on off valve types overview") + " cover the rest of the specification, and our " + link("/industrial-valves", "industrial valves") + " team can match seats to your line list."),
    h2("faq", "Frequently Asked Questions"),
    faq([
        ("What happens to liquid trapped in the body cavity when it heats up?", "It expands and can overpressure the cavity. Valmet notes that ANSI B16.34 makes this the user's responsibility; some seats have a flexible lip that relieves cavity pressure, and vented balls are another answer."),
        ("Can I replace PTFE seats with PEEK in an existing valve?", "Only with the maker's approval. AT Controls requires a stronger 17/4 PH stem with PEEK, and PEEK seats raise operating torque."),
        ("What leakage rate should I expect from a soft seated ball valve?", "An " + ext("https://blog.projectmaterials.com/quick-answers/valves/what-is-iso-5208/", "ISO 5208 summary") + " gives rate A, zero visible leakage, as the usual default for soft seated ball valves. Metal seated valves are often tested to rate B or D."),
    ]),
]
