META = {
    "category": "gas-detection-guides",
    "title": "TWA and STEL Exposure Limits Explained for Gas Detectors",
    "keyword": "twa and stel",
    "subtitle": "What TWA, STEL, ceiling, peak and IDLH mean, the H2S limits set by OSHA, NIOSH and ACGIH, how a detector calculates its running averages, and where to set the alarms",
    "meta_title": "TWA and STEL Exposure Limits for Gas Detectors",
    "meta_description": "TWA and STEL explained for gas detectors: definitions, H2S limits from OSHA, NIOSH and ACGIH, how detectors calculate averages, and alarm settings.",
    "summary": "What each exposure limit measures, the H2S values from OSHA, NIOSH and ACGIH, how a detector works out its TWA and STEL, and the alarm settings that follow the 1 ppm TLV.",
    "card_title": "TWA and STEL Limits",
    "author": "SWME Technical Staff",
    "published": "2026-12-12",
    "status": "published",
    "sort_order": 18,
    "thumbnail": "thumbnail.webp",
}

_C = "#2b8a3e"
_T = "#1f6a2f"


def _x(t):
    return 80 + t * 640 / 120


def _y(c):
    return 320 - c * 26


def _chart():
    conc = [8 if 40 <= t < 50 else 0 for t in range(121)]
    stel = [sum(conc[max(0, t - 14):t + 1]) / 15 for t in range(121)]
    o = []
    for c in range(0, 11, 2):
        o.append(f'<line x1="80" y1="{_y(c)}" x2="720" y2="{_y(c)}" stroke="#f1f3f5"/>')
        o.append(f'<text x="72" y="{_y(c) + 4}" text-anchor="end" font-size="12" fill="#495057">{c}</text>')
    for t in range(0, 121, 20):
        o.append(f'<text x="{_x(t):.0f}" y="338" text-anchor="middle" font-size="12" fill="#495057">{t}</text>')
    o.append('<line x1="80" y1="320" x2="720" y2="320" stroke="#495057" stroke-width="2"/>')
    o.append('<line x1="80" y1="50" x2="80" y2="320" stroke="#495057" stroke-width="2"/>')
    o.append('<text x="400" y="358" text-anchor="middle" font-size="12" fill="#343a40">Minutes</text>')
    o.append('<text x="30" y="185" text-anchor="middle" font-size="12" fill="#343a40" transform="rotate(-90 30 185)">H2S, ppm</text>')
    # alarm lines
    for c, lab, col in ((3, "Low alarm 3 ppm", "#f08c00"), (5, "High and STEL alarm 5 ppm", "#e03131"), (1, "TWA alarm 1 ppm (8 h average)", "#5f3dc4")):
        o.append(f'<line x1="80" y1="{_y(c)}" x2="720" y2="{_y(c)}" stroke="{col}" stroke-width="1.5" stroke-dasharray="6 4"/>')
        o.append(f'<text x="716" y="{_y(c) - 5}" text-anchor="end" font-size="12" fill="{col}">{lab}</text>')
    inst = " ".join(f"{_x(t):.1f},{_y(conc[t]):.1f}" for t in range(121))
    o.append(f'<polyline points="{inst}" fill="none" stroke="#1971c2" stroke-width="2.5"/>')
    st = " ".join(f"{_x(t):.1f},{_y(stel[t]):.1f}" for t in range(121))
    o.append(f'<polyline points="{st}" fill="none" stroke="{_C}" stroke-width="3"/>')
    o.append(f'<text x="{_x(51):.0f}" y="{_y(8) + 4}" font-size="12" font-weight="700" fill="#1971c2">Instant reading: 8 ppm for 10 min</text>')
    o.append(f'<text x="{_x(62):.0f}" y="{_y(5.33) + 30:.0f}" font-size="12" font-weight="700" fill="{_T}">15 min STEL average peaks at 5.33 ppm</text>')
    o.append(f'<text x="{_x(62):.0f}" y="{_y(5.33) + 46:.0f}" font-size="12" fill="{_T}">8 h TWA from this event: 0.17 ppm</text>')
    return "".join(o)


BODY = [
    takeaways([
        "A TWA averages exposure over a full shift; a STEL averages it over 15 minutes; a ceiling should not be exceeded at any time.",
        "For H2S, ACGIH set a TLV of 1 ppm TWA and 5 ppm STEL; OSHA's general industry PEL is still a 20 ppm ceiling with a 50 ppm peak; the NIOSH REL is a 10 ppm ceiling over 10 minutes.",
        "Detectors compute TWA and STEL from their own readings: the STEL is a rolling 15 minute average and the TWA counts unmeasured time as zero.",
        "Alarm settings that follow the 2010 TLV are Low 3 ppm, High 5 ppm, STEL 5 ppm and TWA 1 ppm, which needs a sensor with about ±0.2 ppm resolution.",
    ]),
    p("Exposure limits and alarm setpoints are different things, and the standards do not tell you where to set the alarms. "
      "They fix the averaging periods your detector must track, so get <strong>TWA and STEL</strong> clear before you configure our "
      + link("/gas-detectors", "gas detectors") + " to warn early without nuisance alarms."),
    h2("limits", "Five Limits, Five Clocks"),
    p("The " + ext("https://www.cdc.gov/niosh/npg/pgintrod.html", "NIOSH Pocket Guide introduction") + " defines each limit by the time it averages over."),
    rows([
        ("TWA", "OSHA PELs apply over any 8 hour shift of a 40 hour week; NIOSH RELs over up to a 10 hour day in a 40 hour week."),
        ("STEL", "A 15 minute time weighted average that should not be exceeded at any time during a workday."),
        ("Ceiling (C)", "Should not be exceeded at any time. Where instant monitoring is not feasible, OSHA assesses it as a 15 minute average."),
        ("Peak", "An allowed excursion above a ceiling for a set time, such as the 50 ppm, 10 minute peak in the OSHA H2S limit."),
        ("IDLH", "The level from which a worker could escape if a respirator failed; NIOSH bases it on a 30 minute exposure."),
    ]),
    h2("h2s", "H2S Limits by Agency"),
    table(["Agency", "Type", "H2S value"],
          [["ACGIH TLV", "TWA and STEL", "1 ppm TWA, 5 ppm STEL"],
           ["NIOSH REL", "Ceiling", "10 ppm, 10 minutes"],
           ["OSHA PEL, general industry", "Ceiling and peak", "20 ppm ceiling; 50 ppm peak for one 10 minute period if no other measurable exposure"],
           ["OSHA, construction and shipyards", "TWA", "10 ppm, 8 hours"],
           ["NIOSH", "IDLH", "100 ppm"]]),
    p("The values are from OSHA's " + ext("https://www.osha.gov/hydrogen-sulfide/standards", "hydrogen sulfide standards page") + " and the "
      + ext("https://www.cdc.gov/niosh/npg/npgd0337.html", "NIOSH Pocket Guide entry for H2S") + ". Before the ACGIH change, the TLV and the common alarm defaults were 10 ppm TWA and 15 ppm STEL."),
    p("Our " + link("/h2s-gas-detection-basics", "H2S gas detection basics") + " guide covers sensor types and where H2S collects."),
    h2("calc", "How a Detector Works Out TWA and STEL"),
    p("Robert Henderson of GfG explains the arithmetic in " + ext("https://www.ishn.com/articles/95851-lower-limits-lead-to-conservative-sensor-settings", "his article on lower limits and sensor settings") + ". Low and High alarms act on the instant reading."),
    p("The STEL alarm compares the average of the most recent 15 minutes with its setting, so it is a rolling window. "
      "The TWA alarm projects exposure over a full 8 hours, and in most jurisdictions unmeasured time counts as zero."),
    svg(_chart(), "Calculated example: H2S at 8 ppm for 10 minutes. The instant reading passes the Low and High alarms, the rolling 15 minute STEL rises to 5.33 ppm and trips the 5 ppm STEL alarm, while the 8 hour TWA stays at 0.17 ppm.", 370,
        "Chart of a 10 minute H2S exposure at 8 ppm with the rolling 15 minute STEL average and the Low, High, STEL and TWA alarm levels"),
    rows([
        ("Henderson's example", "100 ppm for 4 hours gives a TWA of 50 ppm at that point; 8 hours at 100 ppm gives 100 ppm."),
        ("Short spike", "8 ppm for 10 minutes gives a STEL of 8 × 10 / 15 = 5.33 ppm but a TWA of only 8 × 10 / 480 = 0.17 ppm."),
        ("Low, steady exposure", "2 ppm for 4 hours never reaches a 3 ppm Low or 5 ppm STEL alarm, yet 2 × 240 / 480 = 1.0 ppm reaches the TWA setting."),
    ], "Worked examples"),
    h2("alarms", "Setting Alarms for TWA and STEL"),
    table(["Alarm", "Before 2010 (typical)", "To follow the 2010 TLV"],
          [["Low (instant)", "10 ppm", "3 ppm"],
           ["High (instant)", "15 ppm", "5 ppm"],
           ["STEL (15 min)", "15 ppm", "5 ppm"],
           ["TWA (8 h)", "10 ppm", "1 ppm"]]),
    p("These are Henderson's figures in " + ext("https://ishn.com/articles/100827-strategies-for-toxic-gas-detection", "strategies for toxic gas detection") + ". He notes a 1 ppm TWA seldom causes false alarms, because brief spikes average out over 8 hours."),
    p("If instant alarms that low are impractical, his " + ext("https://www.ishn.com/articles/91070-new-tlv-exposure-limit-measuring-hydrogen-sulfide", "earlier article on the new TLV") + " suggests TWA 1 ppm and STEL 5 ppm with Low and High left at 10 and 15 ppm."),
    h3("ACGIH excursion guidance"),
    p("Henderson summarises it this way: exposures above the TWA and up to the STEL should last under 15 minutes, happen no more than four times a day and be at least an hour apart."),
    h2("resolution", "Sensor Resolution at 1 ppm"),
    p("Henderson says an alarm at 1.0 ppm needs at least ±0.2 ppm resolution. Some H2S sensors reach ±0.1 or ±0.2 ppm, while others are limited to ±1.0 ppm."),
    dyk("Dual channel CO and H2S sensors give a smaller H2S signal, and Henderson notes some cannot be set to alarm at 1.0 ppm. Older firmware may also refuse the setting, which can mean an update or a new instrument."),
    p("Low settings make " + link("/bump-test-vs-calibration-gas-detectors", "bump tests and calibration") + " more important. If you are choosing between "
      + link("/portable-vs-fixed-gas-detectors", "portable and fixed detectors") + ", remember that only a personal monitor tracks one worker's TWA and STEL. The "
      + ext("https://www.instrumentationblog.in/category/process-instrumentation/analytical-measurements/", "analytical measurement articles") + " cover sensor technology in more depth."),
    h2("faq", "Frequently Asked Questions"),
    faq([
        ("Which limit applies in the UAE?", "This guide covers the OSHA, NIOSH and ACGIH values. Check which limits your authority and client specifications adopt; the governing document decides."),
        ("Does a fixed detector calculate a worker's TWA?", "It averages the gas at its own location, not what a person breathed while moving around. Use personal monitors for exposure records, as in " + link("/gas-detection-in-confined-spaces", "confined space entry") + "."),
        ("Is a STEL alarm the same as a High alarm at the same setting?", "No. The High alarm acts on the instant reading and the STEL alarm on the 15 minute average. A short spike above 5 ppm trips the High alarm but may never lift the STEL average to 5 ppm."),
    ]),
]
