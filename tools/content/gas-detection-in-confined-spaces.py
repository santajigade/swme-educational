META = {
    "category": "gas-detection-guides",
    "title": "Gas Detection in Confined Spaces: Testing Order, Limits and Sampling",
    "keyword": "confined space gas detection",
    "subtitle": "What counts as a confined space, the atmosphere limits in OSHA 1910.146, why oxygen is tested first, alarm set points, remote sampling times and continuous monitoring",
    "meta_title": "Confined Space Gas Detection: Testing and Limits",
    "meta_description": "Confined space gas detection: OSHA 1910.146 limits, testing order, 4 gas alarm set points, remote sampling times, tubing choice and bump testing.",
    "summary": "How to test and monitor the air in tanks, vessels, pits and sewers before and during entry, with the limits, test order and sampling rules.",
    "card_title": "Gas Detection in Confined Spaces",
    "author": "SWME Technical Staff",
    "published": "2026-11-30",
    "status": "published",
    "sort_order": 10,
    "thumbnail": "thumbnail.webp",
    "infographic": {
        "layout": "flow",
        "title": "Confined Space Atmospheric Testing Order",
        "alt": "Infographic of the OSHA testing order for confined spaces: oxygen first, then flammable gases, then toxic gases, then continuous monitoring during entry",
        "steps": [
            ["Oxygen", "Test first. Below 19.5% or above 23.5% is hazardous."],
            ["Flammables", "Then combustible gases. Over 10% LFL is hazardous."],
            ["Toxics", "Then toxic gases against their exposure limits."],
            ["Monitor", "Keep monitoring where entrants work, for the whole entry."],
        ],
    },
}

_C = "#2b8a3e"
_T = "#1f6a2f"


def _t(x, y, s, size=13, w="700", fill=_T, anchor="middle"):
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{size}" font-weight="{w}" fill="{fill}">{s}</text>'


_diag = (
    # vessel
    '<rect x="250" y="90" width="260" height="290" rx="30" fill="#f8f9fa" stroke="#495057" stroke-width="4"/>'
    # manway
    + '<rect x="300" y="64" width="70" height="30" fill="#dee2e6" stroke="#495057" stroke-width="3"/>'
    + _t(380, 84, "Manway", 12, "700", "#495057", "start")
    # tube from monitor outside into vessel
    + '<rect x="70" y="40" width="80" height="110" rx="10" fill="#ecf8ee" stroke="#2b8a3e" stroke-width="3"/>'
    + '<rect x="84" y="56" width="52" height="34" fill="#fff" stroke="#2b8a3e" stroke-width="2"/>'
    + _t(110, 79, "4 gas", 12, "700", _T)
    + _t(110, 118, "Pump", 12, "700", _T) + _t(110, 134, "monitor", 12, "700", _T)
    + '<path d="M150,80 C220,80 250,40 320,40 L335,40 L335,350" fill="none" stroke="#2b8a3e" stroke-width="3"/>'
    # sample points
    + '<circle cx="335" cy="130" r="8" fill="#2b8a3e"/>'
    + '<circle cx="335" cy="235" r="8" fill="#2b8a3e"/>'
    + '<circle cx="335" cy="350" r="8" fill="#2b8a3e"/>'
    + '<line x1="345" y1="130" x2="530" y2="130" stroke="#868e96" stroke-dasharray="4,4"/>'
    + '<line x1="345" y1="235" x2="530" y2="235" stroke="#868e96" stroke-dasharray="4,4"/>'
    + '<line x1="345" y1="350" x2="530" y2="350" stroke="#868e96" stroke-dasharray="4,4"/>'
    + _t(540, 126, "Near the top", 13, "700", _T, "start") + _t(540, 144, "lighter gases can collect here", 12, "400", "#555", "start")
    + _t(540, 231, "Middle", 13, "700", _T, "start") + _t(540, 249, "atmosphere can differ by height", 12, "400", "#555", "start")
    + _t(540, 346, "Near the bottom", 13, "700", _T, "start") + _t(540, 364, "heavier gases can collect here", 12, "400", "#555", "start")
    + _t(110, 200, "Tube length", 12, "700", "#495057") + _t(110, 216, "sets the wait", 12, "700", "#495057")
    + _t(110, 240, "2 s per foot", 12, "400", "#555") + _t(110, 256, "plus 2 min", 12, "400", "#555")
    + _t(110, 272, "at each point", 12, "400", "#555")
    + _t(380, 405, "Test at several levels before entry: a stratified atmosphere can be safe at one height and not at another", 12, "400", "#555")
)

BODY = [
    takeaways([
        "OSHA 1910.146 calls an atmosphere hazardous at over 10% LFL, oxygen below 19.5% or above 23.5%, or a toxic gas above its exposure limit.",
        "Test oxygen first, then flammable gases, then toxic gases. Most combustible gas sensors do not read reliably without enough oxygen.",
        "With a pump and tube, allow 2 seconds per foot of tubing plus 2 minutes at each sampling point, and test at several heights.",
        "Bump test the monitor before each day's use and keep it running where entrants are working for the whole entry.",
    ]),
    p("<strong>Confined space gas detection</strong> means testing the air inside a tank, vessel, pit or sewer before anyone enters, then monitoring it while they work. SWME supplies portable and fixed " + link("/gas-detectors", "gas detectors") + " for oil and gas, water and utility sites across the UAE, and our guide to " + link("/portable-vs-fixed-gas-detectors", "portable vs fixed gas detectors") + " explains which suits which job."),
    toc([("define", "What a confined space is"), ("limits", "Hazardous atmosphere limits"), ("order", "Testing order"),
         ("alarms", "Alarm set points"), ("sampling", "Remote sampling"), ("example", "Worked example"),
         ("monitor", "Continuous confined space gas detection"), ("mistakes", "Common mistakes"), ("faq", "FAQ")]),
    h2("define", "What a Confined Space Is"),
    p("Under " + ext("https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.146", "OSHA 1910.146 for permit required confined spaces") + ", a confined space is large enough for a worker to enter and work, has limited or restricted means of entry or exit, and is not designed for continuous occupancy. OSHA's examples are tanks, vessels, silos, storage bins, hoppers, vaults and pits. A permit space also has at least one serious hazard, such as a hazardous atmosphere, material that could engulf the entrant, or walls that converge inward and could trap them."),
    p("UK HSE's " + ext("https://www.hse.gov.uk/confinedspace/", "confined spaces guidance") + " defines it as a space that is enclosed or largely enclosed and has a reasonably foreseeable risk of fire, explosion, loss of consciousness, asphyxiation or drowning. Its leaflet " + ext("https://www.hse.gov.uk/pubns/indg258.pdf", "INDG258 on safe work in confined spaces") + " lists storage tanks, silos, reaction vessels, enclosed drains and sewers, and less obvious places such as open topped chambers, vats, ductwork and poorly ventilated rooms. It says testing should be done by a competent person with a suitable, correctly calibrated gas detector."),
    dyk("A NIOSH Alert on preventing deaths in confined spaces found that more than 60% of confined space fatalities occur among would be rescuers."),
    h2("limits", "Hazardous Atmosphere Limits"),
    p("OSHA 1910.146 lists five conditions that make an atmosphere hazardous:"),
    rows([
        ("Flammable gas", "Flammable gas, vapour or mist over 10% of its lower flammable limit (LFL)."),
        ("Combustible dust", "Airborne combustible dust at or above its LFL."),
        ("Oxygen", "Below 19.5% or above 23.5% by volume."),
        ("Toxic substances", "Any substance that could cause exposure above its OSHA dose or permissible exposure limit."),
        ("IDLH", "Any other atmosphere that is immediately dangerous to life or health."),
    ], "OSHA 1910.146 hazardous atmosphere"),
    p("Our guides on " + link("/lel-and-uel-explained", "LEL and UEL") + " and " + link("/oxygen-deficiency-monitoring", "oxygen deficiency monitoring") + " explain the first and third limits in more depth."),
    h2("order", "Testing Order"),
    p("1910.146 requires testing for oxygen, then flammable gases and vapours, then toxic contaminants, in that order. " + ext("https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.146AppB", "OSHA Appendix B on atmospheric testing") + " gives the reasons. Oxygen comes first because most combustible gas meters depend on oxygen and will not read reliably in an oxygen deficient atmosphere. Combustibles come next because fire or explosion is, in most cases, more immediate and more life threatening than toxic exposure."),
    INFOGRAPHIC,
    p("Appendix B also covers stratified atmospheres. The entrant tests about 4 feet (1.22 m) ahead in the direction of travel and to each side, moving slowly enough to match the sampling speed and detector response. Each reading should last at least the minimum response time the manufacturer gives."),
    svg(_diag, "Remote sampling into a vessel with a pump monitor and tube, testing near the top, in the middle and near the bottom before entry", 420),
    h2("alarms", "Alarm Set Points"),
    p("Factory alarm settings differ by maker, and both makers below say to set them to your national or company rules. Industrial Scientific publishes its " + ext("https://www.indsci.com/hubfs/Tip%20Sheets/default-instrument-alarm-settings.pdf", "default instrument alarm settings") + ", and MSA lists the factory thresholds for the ALTAIR 4XR."),
    table(["Gas", "Industrial Scientific low / high", "Industrial Scientific STEL / TWA", "MSA low / high", "MSA STEL / TWA"], [
        ["Oxygen", "19.5% / 23.5%", "Not applicable", "19.5% / 23.0%", "Not applicable"],
        ["Flammable (LEL)", "10% / 20%", "Not applicable", "10% / 20%", "Not applicable"],
        ["Carbon monoxide", "35 / 70 ppm", "200 / 35 ppm", "25 / 100 ppm", "100 / 25 ppm"],
        ["Hydrogen sulphide", "10 / 20 ppm", "15 / 10 ppm", "10 / 15 ppm", "15 / 10 ppm"],
    ]),
    p("For reference, the NIOSH Pocket Guide gives " + ext("https://www.cdc.gov/niosh/npg/npgd0337.html", "hydrogen sulphide") + " a recommended ceiling of 10 ppm for 10 minutes, an OSHA ceiling of 20 ppm with a 50 ppm peak, and an IDLH of 100 ppm. For " + ext("https://www.cdc.gov/niosh/npg/npgd0105.html", "carbon monoxide") + " it gives a NIOSH limit of 35 ppm as a time weighted average with a 200 ppm ceiling, an OSHA limit of 50 ppm, and an IDLH of 1,200 ppm. Our guide to " + link("/h2s-gas-detection-basics", "H2S gas detection") + " covers sulphide hazards in oil and gas."),
    h2("sampling", "Remote Sampling with a Pump and Tube"),
    p("Testing from outside before entry needs a pumped monitor and a sample tube. Industrial Scientific's " + ext("https://www.indsci.com/en/blog/a-guide-to-remote-sampling-basics", "guide to remote sampling") + " gives a two by two rule: allow two seconds for every foot of tubing, plus two minutes at each location. Its example is 10 ft of tubing, about 20 s of travel, and a sample time of about 2 minutes 20 seconds."),
    p("The tube itself matters. Industrial Scientific's note on " + ext("https://www.indsci.com/en/blog/does-the-type-of-sample-tubing-i-use-make-a-difference", "choosing sample tubing") + " says never to use silicone tubing with a catalytic bead LEL sensor, because it can poison the sensor. PVC type tubing may suit oxygen, CO, H2S and LEL but reacts with VOCs, chlorine and ammonia. PTFE or PTFE lined tubing is the best choice for reactive gases. An HSE safety bulletin describes flammable vapour adsorbed on the inside of a sample tube, adds that H2S and NOx can behave the same way, and says tubes should be as short as possible, with the detector function checked with the tube fitted. Our guide on " + link("/catalytic-bead-sensor-poisoning", "catalytic bead sensor poisoning") + " explains the silicone problem."),
    twocol([
        ("Suitable tubing", "bi-check-circle", ["PTFE or PTFE lined for reactive gases", "PVC type for O2, CO, H2S and LEL only", "As short as the job allows"]),
        ("Avoid", "bi-x-circle", ["Silicone tubing with a catalytic bead LEL sensor", "PVC type with VOCs, chlorine or ammonia", "Skipping the function check with the tube fitted"]),
    ]),
    h2("example", "Worked Example"),
    p("A vessel needs testing from the manway with 25 ft (about 7.6 m) of tubing at three heights. By the two by two rule, the gas takes 25 x 2 = 50 s to reach the monitor, plus 2 minutes at the point, so each reading takes about 2 minutes 50 seconds. Three heights take about 8 minutes 30 seconds in total. In metric terms the rule works out to about 6.6 s per metre of tube. Cutting the tube to 10 ft would bring each point back to about 2 minutes 20 seconds."),
    h2("monitor", "Continuous Confined Space Gas Detection"),
    p("1910.146 requires the atmosphere to be continuously monitored where entrants are working, and periodic testing to confirm that ventilation is doing its job. Forced air ventilation must be directed at the areas where people will be, nobody may enter until it has removed any hazardous atmosphere, and it must continue until everyone has left. To work out how often a fan replaces the air in a space, use the " + ext("https://zentacalculator.com/engineering/air-changes-per-hour/", "air changes per hour calculator") + "."),
    p("The " + ext("https://www.osha.gov/publications/shib093013", "OSHA bulletin on calibrating and testing portable gas monitors") + " says a bump test or calibration check should be done before each day's use, following the manufacturer's instructions, with a full calibration if the result is out of range. Our guide to " + link("/bump-test-vs-calibration-gas-detectors", "bump test vs calibration") + " shows how to do both. More on analysers is in this " + ext("https://www.instrumentationblog.in/category/process-instrumentation/analytical-measurements/", "collection of analytical measurement articles") + "."),
    h2("mistakes", "Common Mistakes to Avoid"),
    mistakes([
        ("Testing for flammables before oxygen.", "Most combustible gas meters depend on oxygen and read unreliably when it is low."),
        ("Taking one reading at the manway.", "A stratified atmosphere needs testing at several heights."),
        ("Reading before the sample arrives.", "Allow 2 seconds per foot of tube plus 2 minutes at each point."),
        ("Switching off once entry starts.", "1910.146 requires continuous monitoring where entrants work."),
    ]),
    h2("faq", "Frequently Asked Questions"),
    faq([
        ("Why is oxygen tested first?", "OSHA Appendix B says most combustible gas meters depend on oxygen and will not read reliably in an oxygen deficient atmosphere."),
        ("What alarm level should the LEL sensor have?", "Both Industrial Scientific and MSA default to 10% LEL low and 20% high, matching the 10% LFL limit in 1910.146."),
        ("How long should I wait with a sample tube?", "Industrial Scientific's rule is 2 seconds per foot of tubing plus 2 minutes at each location."),
    ]),
]
