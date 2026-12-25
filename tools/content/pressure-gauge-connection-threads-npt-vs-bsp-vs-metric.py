META = {
    "category": "pressure-measurement-guides",
    "title": "Pressure Gauge Connection Threads: NPT vs BSP vs Metric",
    "keyword": "pressure gauge connection",
    "subtitle": "How NPT, BSPT, BSPP (G) and M20 x 1.5 threads differ in angle, taper, pitch and sealing, where each is used, why mixed threads leak, and how to identify one on site",
    "meta_title": "Pressure Gauge Threads: NPT vs BSP vs Metric",
    "meta_description": "Pressure gauge connection threads compared: NPT, BSPT, BSPP (G) and M20 x 1.5. Thread angle, taper, TPI, sealing method, adapters and how to identify them.",
    "summary": "NPT, BSPT, BSPP and metric gauge threads compared: thread angle, taper, pitch, how each one seals, where each is used, why mixed threads leak and how to identify them.",
    "card_title": "Gauge Threads: NPT vs BSP vs Metric",
    "author": "SWME Technical Staff",
    "published": "2026-12-25",
    "status": "published",
    "sort_order": 24,
    "thumbnail": "thumbnail.webp",
}

_C = "#5f3dc4"
_TX = "#3b2a8c"


def _teeth(x0, y_top, y_bot, n, pitch, half_w, taper=0.0, flat=False):
    pts = []
    for i in range(n):
        x = x0 + i * pitch
        yt = y_top + i * taper
        if flat:
            pts += [f"{x:.0f},{y_bot:.0f}", f"{x + pitch/2 - 3:.0f},{yt:.0f}", f"{x + pitch/2 + 3:.0f},{yt:.0f}"]
        else:
            pts += [f"{x:.0f},{y_bot:.0f}", f"{x + pitch/2:.0f},{yt:.0f}"]
    pts.append(f"{x0 + n * pitch:.0f},{y_bot:.0f}")
    return " ".join(pts)


_SVG = (
    # left panel: NPT
    '<rect x="20" y="20" width="370" height="330" rx="12" fill="#f8f9fa" stroke="#dee2e6"/>'
    + f'<text x="205" y="50" text-anchor="middle" font-size="17" font-weight="700" fill="{_TX}">NPT (also BSPT)</text>'
    + '<text x="205" y="72" text-anchor="middle" font-size="13" fill="#495057">tapered thread, seals on the flanks</text>'
    # tapered male thread body
    + '<polygon points="60,200 340,186 340,260 60,260" fill="#e5dbff" stroke="#495057" stroke-width="1.5"/>'
    + f'<polyline points="{_teeth(60, 170, 200, 8, 35, 0, taper=-1.8, flat=True)}" fill="none" stroke="#212529" stroke-width="2"/>'
    + '<line x1="60" y1="166" x2="340" y2="152" stroke="#e03131" stroke-width="1.5" stroke-dasharray="6 4"/>'
    + '<text x="70" y="148" font-size="12" fill="#c92a2a">taper 1 in 16 on diameter</text>'
    + '<text x="70" y="290" font-size="13" fill="#212529">Thread angle 60° (BSPT 55°)</text>'
    + '<text x="70" y="310" font-size="13" fill="#212529">Seal: PTFE tape or compound</text>'
    + '<text x="70" y="330" font-size="13" fill="#212529">Sealing happens in the first few turns</text>'
    # right panel: BSPP
    + '<rect x="410" y="20" width="370" height="330" rx="12" fill="#f8f9fa" stroke="#dee2e6"/>'
    + f'<text x="595" y="50" text-anchor="middle" font-size="17" font-weight="700" fill="{_TX}">BSPP (G thread)</text>'
    + '<text x="595" y="72" text-anchor="middle" font-size="13" fill="#495057">parallel thread, seals on a washer</text>'
    + '<polygon points="450,200 690,200 690,260 450,260" fill="#e5dbff" stroke="#495057" stroke-width="1.5"/>'
    + '<path d="M450,200 ' + " ".join(f"L{450 + i*30 + 9},{180} Q{450 + i*30 + 15},{162} {450 + i*30 + 21},{180} L{450 + (i+1)*30},200" for i in range(8)) + '" fill="none" stroke="#212529" stroke-width="2"/>'
    # shoulder (gauge socket) and sealing washer
    + '<rect x="690" y="150" width="60" height="110" fill="#ced4da" stroke="#495057" stroke-width="1.5"/>'
    + '<rect x="680" y="150" width="10" height="50" fill="#ffa94d" stroke="#d9480f" stroke-width="1.5"/>'
    + f'<line x1="685" y1="146" x2="640" y2="112" stroke="{_C}" stroke-width="1.5"/>'
    + '<text x="560" y="106" font-size="12" fill="#212529">sealing ring on the face</text>'
    + '<line x1="450" y1="170" x2="690" y2="170" stroke="#e03131" stroke-width="1.5" stroke-dasharray="6 4"/>'
    + '<text x="460" y="160" font-size="12" fill="#c92a2a">no taper</text>'
    + '<text x="460" y="290" font-size="13" fill="#212529">Thread angle 55°, rounded crests</text>'
    + '<text x="460" y="310" font-size="13" fill="#212529">Threads alone do not seal</text>'
    + '<text x="460" y="330" font-size="13" fill="#212529">Seal: washer, bonded ring or O ring</text>'
)

BODY = [
    takeaways([
        "NPT and BSPT are tapered threads that seal on the threads with PTFE tape or compound. BSPP (G) is parallel and seals on a washer or O ring.",
        "NPT uses a 60° thread angle. All BSP threads use the 55° Whitworth form.",
        "At 1/4 inch NPT has 18 threads per inch and BSP has 19, so the two will start to engage and then leak.",
        "M20 x 1.5 is listed as a test connection thread with caps to DIN 16271, DIN 16272 and DIN 16263.",
    ]),
    p("A gauge that screws in two turns and stops, or one that weeps at the joint after a pressure test, is usually a thread mismatch. Every gauge in our " + link("/pressure-gauges", "pressure gauge range") + " is ordered with a named <strong>pressure gauge connection</strong>, and getting that line right on the data sheet saves a return trip to site."),

    h2("families", "Three Thread Families on One Gauge Shelf"),
    twocol([
        ("Tapered threads", "bi-arrows-collapse", [
            "NPT to ASME B1.20.1, 60° thread angle, taper of 1/16 inch per inch of length.",
            "BSPT to ISO 7/1, 55° angle and the same 1 in 16 taper. Male is marked R, female Rc.",
            "The male wedges into the female, and tape or compound fills the gaps.",
        ]),
        ("Parallel threads", "bi-distribute-horizontal", [
            "BSPP, also called the G thread, to ISO 228. EN 837 lists it for gauges, for example G 1/2.",
            "Metric M20 x 1.5 as a male test connection.",
            "The thread only holds the parts together. A washer, gasket or O ring makes the seal.",
        ]),
    ]),
    p("The Whitworth form behind every BSP thread dates from 1841 and has rounded roots and crests, according to a " + ext("https://www.cpcworldwide.com/Portals/0/Downloadable-Content/COR/Literature/White-Papers/CPC-Pipe-Thread-Types-and-Designations-White-Paper.pdf", "white paper on pipe thread types and designations") + ". The 60° Sellers thread became NPT in 1864."),
    p("Size names refer to the nominal pipe bore, not the thread diameter. A 1/2 inch NPT male thread actually measures 0.850 inch across, which is why people misjudge thread size by eye."),

    h2("pitch", "Thread Pitch and Size Side by Side"),
    p("Counting threads per inch (TPI) is the quickest field check on a pressure gauge connection, but it only separates NPT from BSP at some sizes. The figures below are from the same white paper."),
    table(["Nominal size", "NPT TPI", "BSP TPI", "NPT male OD (inch)"], [
        ["1/8", "27", "28", "0.407"],
        ["1/4", "18", "19", "0.546"],
        ["3/8", "18", "19", "0.681"],
        ["1/2", "14", "14", "0.850"],
        ["3/4", "14", "14", "1.060"],
    ]),
    p("At 1/2 and 3/4 inch both families have 14 TPI, so counting tells you nothing. You then have to check the thread angle (60° or 55°) and whether the thread tapers."),

    h2("sealing", "How Each Pressure Gauge Connection Seals"),
    svg(_SVG, "Tapered NPT or BSPT male thread sealing on its flanks compared with a parallel BSPP (G) thread that needs a sealing ring against the face of the socket.", 370),
    h3("Tapered: seal on the threads"),
    p("NPT seals by interference between the flanks plus PTFE tape or jointing compound. Sealing occurs in the first few turns of the internal thread, and a hose fittings guide says only 2 turns of thread sealant are needed."),
    h3("Parallel: seal on a face"),
    p("A straight thread on its own does not form a pressure tight seal. The seal comes from a sealing washer, a bonded ring squeezed between the male shoulder and the female face, a copper crush washer, or an O ring. No thread sealant is needed."),
    p("A practical guide to " + ext("https://blog.ashcroft.com/how-to-choose-the-right-process-connection", "choosing a process connection") + " notes that BSPP and G threads dominate where O ring sealing is preferred."),

    h2("regions", "Where Each Thread Turns Up"),
    rows([
        ("NPT", "A common process connection in the USA and in the oil and petroleum industries, according to a " + ext("https://www.brannan.co.uk/knowledge_base/pressure-gauges-connections-threads/", "UK gauge maker's thread guide") + ". Oil, gas and petrochemical plants often use NPT and BSPT."),
        ("BSPP", "The same guide calls it the common process connection in the rest of the world. A hose fittings guide lists it as most common in the UK, Europe, Asia, Australia, New Zealand and South Africa."),
        ("BSPT", "Not common on gauges, per the gauge maker. The hose guide says it is common in China and Japan and rare in North America."),
        ("Metric", "A connections overview lists M 20 x 1.5 male with caps to DIN 16271, DIN 16272 and DIN 16263 as a test connection."),
    ]),

    h2("mixing", "Mixed Threads, Adapters and Identification"),
    h3("Mixing NPT and BSP"),
    p("The white paper says pitch and thread angle differences allow spiral leakage, and that the 1/8, 1/4 and 3/8 sizes have a different pitch. It adds that 1/2 and 3/4 sizes might be used together with a suitable sealant. Another thread standards guide says the two should never be used together, and we follow that stricter line on pressure service."),
    h3("Adapters"),
    p("Reducers such as G 1/2 male to M20 x 1.5 female exist in brass and stainless steel, rated 250 or 400 bar depending on model and 15 to 46 mm long. They still need a seal. Our " + link("/gauge-accessories", "gauge accessories") + " and " + link("/instrument-fittings", "instrument fittings") + " cover the common combinations."),
    h3("Identifying a thread"),
    p("Plug gauges check female threads and ring gauges check male threads. With no gauge set, check taper or parallel, then 55° or 60°, then pitch."),
    h2("fitting", "Fitting Mistakes and Final Checks"),
    p("Three errors at a pressure gauge connection follow directly from the differences above."),
    mistakes([
        ("Taping a G thread.", "A parallel thread seals on its washer or O ring, not on tape."),
        ("Forcing NPT into BSP.", "The threads may engage, but the different angle and pitch leave a spiral leak path."),
        ("Ordering by size only.", "A pressure gauge connection written as \"1/2 inch\" without NPT, G or R leaves the choice to the supplier."),
    ]),
    p("Before a new gauge line goes into service, the " + ext("https://zentacalculator.com/engineering/hydrostatic-test-pressure/", "hydrostatic test pressure calculator") + " gives the test pressure, so you can check it against the adapter rating. A snubber or " + link("/pressure-gauge-snubbers-siphons-and-gauge-valves", "gauge valve") + " in the same line must carry the same pressure gauge connection on both mating ends."),

    h2("faq", "Frequently Asked Questions"),
    faq([
        ("Does the thread affect gauge accuracy?", "No. The thread only decides how the gauge is fixed and sealed. Accuracy depends on the gauge class; see " + link("/pressure-gauge-accuracy-classes-explained", "pressure gauge accuracy classes") + "."),
        ("Which thread should I order for a diaphragm seal?", "Specify the thread at the process side and the gauge side separately, since a " + link("/diaphragm-seals-explained", "diaphragm seal") + " often joins two standards."),
        ("Can I use a back mount gauge with the same thread?", "Yes, the thread designation is the same; only the connection position changes. Our " + link("/how-to-select-a-pressure-gauge", "gauge selection guide") + " covers mounting."),
        ("What other gauge connections are there?", "A connections overview also lists adjusting nuts to DIN 16283, swivel nuts to DIN 16284 and single ferrule tube fittings to EN ISO 8434. These " + ext("https://www.instrumentationblog.in/category/process-instrumentation/pressure-measurement/", "pressure measurement articles") + " cover the instruments behind them."),
    ]),
]
