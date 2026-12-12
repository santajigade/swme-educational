META = {
    "category": "temperature-measurement-guides",
    "title": "Pt100 vs Pt1000 RTD Sensors: Which One to Specify",
    "keyword": "Pt100 vs Pt1000 RTD",
    "subtitle": "Resistance and sensitivity, lead wire error, self heating with worked numbers, IEC 60751 tolerance classes for thin film and wire wound elements, and when each sensor fits",
    "meta_title": "Pt100 vs Pt1000 RTD Sensors Compared",
    "meta_description": "Pt100 vs Pt1000 RTD: resistance and sensitivity, lead wire error, self heating worked examples, IEC 60751 tolerance classes and when to choose each.",
    "summary": "How a Pt1000 differs from a Pt100 in signal, lead error, self heating and tolerance class, and which one suits process, HVAC and battery powered use.",
    "card_title": "Pt100 vs Pt1000 RTD",
    "author": "SWME Technical Staff",
    "published": "2026-12-10",
    "status": "published",
    "sort_order": 17,
    "thumbnail": "thumbnail.webp",
}

_C = "#d9480f"
_T = "#a33608"

# IEC 60751 tolerance = +/- (a + b|t|); validity ranges (wire wound, thin film) as listed by instrumentationblog.in
_CLASSES = [("AA", 0.1, 0.0017, (-50, 250), (0, 150), "#2b8a3e"),
            ("A", 0.15, 0.002, (-100, 450), (-30, 300), "#1971c2"),
            ("B", 0.3, 0.005, (-196, 600), (-50, 500), "#e67700"),
            ("C", 0.6, 0.01, (-196, 600), (-50, 600), "#c92a2a")]


def _x(t):
    return 90 + (t + 200) * 0.8375


def _y(v):
    return 330 - v * 40


def _line(a, b, rng, col, width, dash=""):
    t0, t1 = rng
    pts = [t0] + ([0] if t0 < 0 < t1 else []) + [t1]
    d = " ".join(f"{_x(t):.1f},{_y(a + b * abs(t)):.1f}" for t in pts)
    da = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<polyline points="{d}" fill="none" stroke="{col}" stroke-width="{width}"{da}/>'


def _chart():
    o = []
    for v in range(0, 8):
        o.append(f'<line x1="90" y1="{_y(v)}" x2="760" y2="{_y(v)}" stroke="#f1f3f5" stroke-width="1"/>')
        o.append(f'<text x="80" y="{_y(v) + 4}" text-anchor="end" font-size="12" fill="#495057">±{v}</text>')
    for t in range(-200, 601, 100):
        o.append(f'<text x="{_x(t):.0f}" y="350" text-anchor="middle" font-size="12" fill="#495057">{t}</text>')
    o.append(f'<line x1="90" y1="{_y(0)}" x2="760" y2="{_y(0)}" stroke="#495057" stroke-width="1.5"/>')
    o.append(f'<line x1="90" y1="30" x2="90" y2="{_y(0)}" stroke="#495057" stroke-width="1.5"/>')
    o.append('<text x="425" y="374" text-anchor="middle" font-size="13" font-weight="700" fill="#343a40">Temperature (°C)</text>')
    o.append('<text x="28" y="180" text-anchor="middle" font-size="13" font-weight="700" fill="#343a40" transform="rotate(270 28 180)">Tolerance (°C)</text>')
    for name, a, b, ww, tf, col in _CLASSES:
        o.append(_line(a, b, ww, col, 2, "6 5"))
        o.append(_line(a, b, tf, col, 4))
    # labels placed at the right end of each thin film line
    o.append(f'<text x="{_x(150) + 8:.0f}" y="{_y(0.1 + 0.0017 * 150) + 18:.0f}" font-size="13" font-weight="700" fill="#2b8a3e">AA</text>')
    o.append(f'<text x="{_x(300) + 8:.0f}" y="{_y(0.15 + 0.002 * 300) + 4:.0f}" font-size="13" font-weight="700" fill="#1971c2">A</text>')
    o.append(f'<text x="{_x(500) + 8:.0f}" y="{_y(0.3 + 0.005 * 500) + 14:.0f}" font-size="13" font-weight="700" fill="#e67700">B</text>')
    o.append(f'<text x="{_x(600) - 14:.0f}" y="{_y(6.6) - 6:.0f}" font-size="13" font-weight="700" fill="#c92a2a">C</text>')
    # legend
    o.append('<line x1="130" y1="40" x2="170" y2="40" stroke="#495057" stroke-width="4"/>')
    o.append('<text x="178" y="44" font-size="12" fill="#343a40">Thin film validity range (Pt100 and Pt1000)</text>')
    o.append('<line x1="130" y1="62" x2="170" y2="62" stroke="#495057" stroke-width="2" stroke-dasharray="6 5"/>')
    o.append('<text x="178" y="66" font-size="12" fill="#343a40">Wire wound only (mostly Pt100)</text>')
    return "".join(o)


BODY = [
    p("The choice between a Pt100 and a Pt1000 comes up on almost every temperature specification. Both use platinum to IEC 60751, so the "
      "<strong>Pt100 vs Pt1000 RTD</strong> question is really about resistance level: what ten times more ohms does to the signal, the cable, the heating of the element "
      "and the tolerance class you can buy. Our " + link("/rtd-thermocouples", "RTD and thermocouple sensors") + " page lists the elements we supply, and our guide on "
      + link("/how-an-rtd-works", "how an RTD works") + " covers the basics."),
    h2("difference", "What Actually Differs Between a Pt100 and a Pt1000?"),
    p("A Pt100 has 100 Ω at 0 °C and a Pt1000 has 1,000 Ω. WIKA's article on "
      + ext("https://blog.wika.com/us/knowhow/pt100-and-pt1000-sensors-important-facts-and-differences/", "Pt100 and Pt1000 differences")
      + " says the Pt1000 reads ten times higher, while linearity, operating range, response time and temperature coefficient are the same. Under IEC 60751 that coefficient is 0.00385 Ω/Ω/°C, "
      "so the slope is about 0.385 Ω per °C for a Pt100 and 3.85 Ω per °C for a Pt1000. WIKA adds that the older US standard of 0.00392 gives 139.2 Ω at 100 °C instead of 138.5 Ω, so check the alpha before you swap one sensor for another."),
    table(["Temperature", "Pt100 (Ω)", "Pt1000 (Ω)"],
          [["−50 °C", "80.31", "803.1"], ["0 °C", "100.00", "1,000.0"], ["50 °C", "119.40", "1,194.0"],
           ["100 °C", "138.51", "1,385.1"], ["200 °C", "175.86", "1,758.6"], ["Change per °C (approx.)", "0.385", "3.85"]]),
    p("The Pt100 column comes from this " + ext("https://www.instrumentationblog.in/how-to-test-an-rtd-pt100/", "Pt100 resistance table") + " for alpha 0.00385; the Pt1000 column is ten times higher, as WIKA states. "
      "To get the value at your own setpoint, for example when testing a switch or transmitter with a resistance simulator, use the calculator below."),
    '<div class="my-4"><iframe src="https://zentacalculator.com/embed/engineering/pt100-resistance/" title="Pt100 / Pt1000 Resistance Calculator" width="100%" height="640" loading="lazy" style="border:1px solid #e2e5ee;border-radius:12px;max-width:720px;"></iframe>'
    '<p>' + ext_nf("https://zentacalculator.com/engineering/pt100-resistance/", "Pt100 / Pt1000 Resistance Calculator") + ' by ' + ext_nf("https://zentacalculator.com/", "Zenta Calculator") + '</p></div>',
    p("Construction differs too. WIKA says a Pt100 comes in both wire wound and thin film forms, while a Pt1000 is almost always thin film. Price is not a deciding factor: WIKA describes the two as similarly priced."),
    h2("leads", "How Much Does Cable Resistance Matter?"),
    p("Lead resistance adds to the element in a 2 wire circuit, and because a Pt1000 changes ten times as much per degree, the same cable causes a tenth of the error. "
      "WIKA's example puts it at +1.0 °C for a Pt100 against +0.1 °C for a Pt1000 in the same 2 wire design. "
      "In a 3 wire or 4 wire circuit the leads are compensated, which is why WIKA lists the Pt100 for those designs. Our guide to "
      + link("/rtd-2-wire-vs-3-wire-vs-4-wire-connections", "RTD 2, 3 and 4 wire connections") + " has worked examples per metre of cable, and the "
      + ext("https://zentacalculator.com/engineering/rtd-lead-wire-error/", "RTD lead wire error calculator") + " shows the error for your own cable length and core size."),
    h2("heating", "How Much Self Heating Should You Expect?"),
    p("The measuring current heats the element. This " + ext("https://www.instrumentationblog.in/rtd-self-heating-error/", "RTD self heating guide")
      + " gives P (mW) = I² (mA²) × R (Ω) ÷ 1000 and ΔT = P ÷ self heating coefficient (mW/°C). It quotes coefficients from 2.5 mW/°C for a small thin film element up to 65 mW/°C for a large wire wound one, "
      "and recommends 1 mA or less for a Pt100 and 0.1 to 0.5 mA for a Pt1000. It also warns that at the same current a Pt1000 makes ten times the heat."),
    p("Worked through at 0 °C with a 2.5 mW/°C thin film element: a Pt100 at 1 mA dissipates 1² × 100 ÷ 1000 = 0.1 mW, an error of 0.04 °C. A Pt1000 on the same 1 mA dissipates 1 mW, an error of 0.4 °C, "
      "which is larger than the whole Class A tolerance of ±0.15 °C at 0 °C. Dropped to 0.3 mA, the Pt1000 dissipates 0.09 mW and the error falls to 0.036 °C. "
      "So a Pt1000 only shows its low power advantage when the input uses a low excitation current. WIKA recommends it for battery operated devices because it uses less power."),
    h2("tolerance", "Pt100 vs Pt1000 RTD Tolerance Classes"),
    p("IEC 60751 sets tolerance as ± (a + b × |t|): Class AA ±(0.1 + 0.0017|t|), A ±(0.15 + 0.002|t|), B ±(0.3 + 0.005|t|) and C ±(0.6 + 0.01|t|). "
      "Each class is valid only over a set range, and the thin film ranges are narrower than the wire wound ones, according to this summary of "
      + ext("https://www.instrumentationblog.in/rtd-tolerance-class-iec-60751/", "RTD tolerance classes under IEC 60751") + ". "
      "At 100 °C the four classes work out to ±0.27, ±0.35, ±0.80 and ±1.60 °C. The same source notes that the 2008 edition added W and F markings for wire wound and thin film, so the class on a datasheet should say which range it means. "
      "This is where the Pt100 vs Pt1000 RTD choice touches accuracy, because a Pt1000 is nearly always thin film."),
    svg(_chart(), "IEC 60751 tolerance bands by class. Solid lines show the thin film validity range, dashed lines the extra range available only with wire wound elements.", 390,
        "Line chart of RTD tolerance against temperature for classes AA, A, B and C, showing thin film validity ranges as solid lines and the wider wire wound ranges as dashed lines"),
    p("Reading the chart: Class AA on a thin film element is valid only from 0 to 150 °C, against −50 to 250 °C for wire wound, and Class A thin film stops at 300 °C rather than 450 °C. "
      "If you need Class A accuracy above 300 °C, that points to a wire wound Pt100. WIKA gives about 600 °C as the upper limit for both types."),
    h2("choose", "Which One Should You Specify?"),
    twocol([
        ("Choose a Pt100", "bi-gear", [
            "3 or 4 wire process installations where power use is not a concern",
            "Widest compatibility with existing instruments, as WIKA notes",
            "Wire wound elements or Class A above 300 °C",
        ]),
        ("Choose a Pt1000", "bi-battery-half", [
            "2 wire circuits and long cable runs",
            "Battery powered and wireless devices with low excitation current",
            "Refrigeration, HVAC and machine building, where WIKA says it is typical",
        ]),
    ]),
    p("Whichever you pick, check that the input of your " + link("/temperature-transmitters", "temperature transmitter") + " or PLC card is set for that element. This guide to "
      + ext("https://www.instrumentationblog.in/temperature-transmitter-wiring/", "temperature transmitter wiring terminals") + " shows where each lead lands. "
      "Our blog on " + link("/blog/inor-apaq-c130-rtd-suppliers-in-uae-middle-east", "INOR APAQ C130 RTD products") + " covers one range we supply."),
]
