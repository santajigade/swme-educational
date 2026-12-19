META = {
    "category": "level-measurement-guides",
    "title": "Tank Overfill Prevention and API 2350",
    "keyword": "API 2350",
    "subtitle": "Which tanks API 2350 covers, how levels of concern are set, what the tank categories and minimum response times mean, and how to place a high high alarm from the fill rate",
    "meta_title": "Tank Overfill Prevention and API 2350 Explained",
    "meta_description": "API 2350 explained: scope, levels of concern, tank categories 0 to 3, minimum response times, AOPS, annual proof testing and a worked high high setpoint.",
    "summary": "How API 2350 sets overfill prevention for bulk storage tanks: scope, levels of concern, tank categories, response times, AOPS, proof testing and a worked setpoint example.",
    "card_title": "Tank Overfill Prevention and API 2350",
    "author": "SWME Technical Staff",
    "published": "2026-12-19",
    "status": "published",
    "sort_order": 23,
    "thumbnail": "thumbnail.webp",
}

_C = "#0c8599"
_TX = "#0a5f6d"

_SVG = (
    arrow_defs(_C)
    # tank shell
    + '<rect x="140" y="60" width="260" height="290" fill="#f8f9fa" stroke="#495057" stroke-width="3"/>'
    # liquid
    + '<rect x="142" y="212" width="256" height="136" fill="#d3f0f4"/>'
    + '<text x="270" y="290" text-anchor="middle" font-size="13" fill="#0a5f6d">Product</text>'
    # LOC lines
    + '<line x1="140" y1="92" x2="560" y2="92" stroke="#c92a2a" stroke-width="2" stroke-dasharray="6 4"/>'
    + '<line x1="140" y1="150" x2="560" y2="150" stroke="#e67700" stroke-width="2" stroke-dasharray="6 4"/>'
    + '<line x1="140" y1="200" x2="560" y2="200" stroke="#2b8a3e" stroke-width="2" stroke-dasharray="6 4"/>'
    + '<text x="568" y="88" font-size="13" font-weight="700" fill="#c92a2a">Critical High (CH)</text>'
    + '<text x="568" y="104" font-size="12" fill="#212529">Overflow or damage can occur</text>'
    + '<text x="568" y="146" font-size="13" font-weight="700" fill="#e67700">High High (HH)</text>'
    + '<text x="568" y="162" font-size="12" fill="#212529">Required alarm; AOPS at or above</text>'
    + '<text x="568" y="204" font-size="13" font-weight="700" fill="#2b8a3e">Maximum Working (MW)</text>'
    + '<text x="568" y="220" font-size="12" fill="#212529">Normal full tank target</text>'
    # response gap arrow
    + f'<line x1="470" y1="146" x2="470" y2="98" stroke="{_C}" stroke-width="2.5" marker-end="url(#ah)"/>'
    + f'<text x="462" y="118" text-anchor="end" font-size="12" font-weight="600" fill="{_TX}">Rise rate x</text>'
    + f'<text x="462" y="134" text-anchor="end" font-size="12" font-weight="600" fill="{_TX}">response time</text>'
    # inlet line and valve
    + '<line x1="30" y1="300" x2="140" y2="300" stroke="#495057" stroke-width="6"/>'
    + '<polygon points="70,288 70,312 94,300" fill="#868e96"/><polygon points="118,288 118,312 94,300" fill="#868e96"/>'
    + '<line x1="94" y1="300" x2="94" y2="276" stroke="#495057" stroke-width="2"/>'
    + '<rect x="82" y="262" width="24" height="14" fill="#adb5bd" stroke="#495057"/>'
    + '<text x="30" y="332" font-size="12" fill="#212529">Receipt line and</text>'
    + '<text x="30" y="348" font-size="12" fill="#212529">shutoff valve</text>'
    # ATG and independent switch on roof
    + '<rect x="180" y="36" width="34" height="24" rx="4" fill="#e9ecef" stroke="#495057"/>'
    + '<text x="197" y="28" text-anchor="middle" font-size="12" fill="#212529">ATG</text>'
    + '<rect x="320" y="36" width="34" height="24" rx="4" fill="#ffe8cc" stroke="#e67700"/>'
    + '<line x1="337" y1="60" x2="337" y2="150" stroke="#e67700" stroke-width="2"/>'
    + '<circle cx="337" cy="150" r="5" fill="#e67700"/>'
    + '<text x="337" y="28" text-anchor="middle" font-size="12" fill="#212529">Independent HH</text>'
    + '<text x="270" y="374" text-anchor="middle" font-size="12" fill="#495057">Levels are not to scale</text>'
)

BODY = [
    takeaways([
        "API 2350 sets out an overfill prevention process for large above ground tanks storing petroleum liquids, covering people, procedures and equipment.",
        "Every tank gets levels of concern: Critical High, High High and Maximum Working. High High is the only level where the standard requires an alarm.",
        "Default minimum response times are 45 minutes for Category 1 tanks, 30 minutes for Category 2 and 15 minutes for Category 3.",
        "The gap between High High and Critical High follows from the rate the level rises and the response time allowed.",
        "The fifth edition requires every component that stops a receipt to be proof tested at least once a year unless a calculation justifies otherwise.",
    ]),
    p("<strong>API 2350</strong> is the standard storage terminals use to prevent tank overfills. It covers people and procedures as well as the " + link("/level-transmitters", "level transmitters") + " and " + link("/level-switches", "level switches") + " on the tank."),
    h2("scope", "Where API 2350 Applies"),
    p("API first published the document in March 1987. It became a standard with the fourth edition in 2011 and is now in its fifth edition, which an " + ext("https://emerson.com/documents/automation/article-api-2350-reducing-risk-of-overfills-en-8330454.pdf", "industry review of the fifth edition") + " describes in detail."),
    rows([
        ("Covered", "Above ground tanks larger than 5,000 litres (1,320 gallons) holding class I, II or III petroleum liquids and receiving product from mainline pipelines or marine vessels."),
        ("Excluded", "Underground tanks, smaller tanks, tanks that are part of a process, tanks filled only from road vehicles, LPG and LNG storage, and service station tanks."),
        ("Beyond scope", "Owners in the chemical industry also borrow its principles for their own tanks."),
    ]),
    p("Scope wording varies between summaries. A " + ext("https://d1-live.emerson.com/documents/automation/article-api-2350-standard-for-overfill-prevention-en-7863566.pdf", "guide to the standard's structure") + " describes it as covering API 650 atmospheric tanks with NFPA Class I or II liquids, so check the current text for your site."),
    p("The core idea is the overfill prevention process: a management system, a risk assessment for each tank, defined operating parameters, and written procedures for operating and testing the equipment."),
    h2("levels", "Levels of Concern in a Tank"),
    svg(_SVG, "Levels of concern on a storage tank: Critical High at the top, High High below it with an independent switch, Maximum Working below that, and the response time zone between High High and Critical High.", 390),
    rows([
        ("Critical High", "The level at which an overflow or damage can occur. No alarm is required here, because it would be too late to act."),
        ("High High", "The only level where the standard requires an alarm. An automated overfill prevention system is set at or above it."),
        ("Maximum Working", "The highest level a tank is normally filled to. An operator may add an optional alert here."),
    ]),
    p("Levels of concern have to be reviewed periodically, and any change goes through management of change. The " + link("/tank-strapping-tables-explained", "tank strapping table") + " converts each of these heights into volume for the operators planning a receipt."),
    h2("categories", "Tank Categories and Minimum Response Times"),
    p("The risk assessment puts each tank into a category based on how it is gauged and how alarms reach people. The category sets the default minimum response time, defined as the time for the level to rise from High High to Critical High."),
    table(["Category", "Equipment", "Default minimum response time"], [
        ["0", "Manual hand gauging only (new in the fifth edition)", "Not given in the sources we read"],
        ["1", "All operations manual by a local operator; no transmitted alarms", "45 minutes"],
        ["2", "Sensors transmit level and annunciate alarms; a local or remote operator intervenes", "30 minutes"],
        ["3", "As Category 2, plus an automatic tank gauge and an independent High High alarm", "15 minutes"],
        ["AOPS", "Closed loop of sensors and logic that stops flow automatically; added on top of another category", "Set by the owner's assessment"],
    ]),
    p("The category and response time figures come from a " + ext("https://apgsensors.com/response-time-to-tank-level-alarms", "summary of API 2350 response times") + ". Owners may set their own response times, but this needs extensive documentation."),
    p("Where an automated system is chosen, Annex A becomes prescriptive. A manual system closes the valve by hand or by a manually operated actuator."),
    h2("setpoint", "Working Out the High High Setpoint"),
    p("Because the response time is a rise from High High to Critical High, the gap between them is the rise rate multiplied by that time. A shorter response time lets High High sit higher, which is why better instrumented tanks gain working capacity."),
    p("Our own example: a vertical tank of 40 m diameter receives 1,500 m³/h. Its cross section is 1,256.6 m², so the level rises 1.194 m per hour, or about 19.9 mm per minute."),
    table(["Category", "Response time", "Minimum gap below Critical High"], [
        ["1", "45 min", "about 895 mm"],
        ["2", "30 min", "about 597 mm"],
        ["3", "15 min", "about 298 mm"],
    ]),
    p("The " + ext("https://zentacalculator.com/engineering/vertical-tank-volume/", "vertical tank volume calculator") + " turns that gap into the volume you give up at each category. Use the standard's Annex D method for the final numbers, and set the rate from the highest receipt rate the tank can see."),
    h2("buncefield", "Lessons From Buncefield for API 2350 Users"),
    p("On 11 December 2005 a petrol tank at the Buncefield depot in England overfilled into its bund. The " + ext("https://www.icheme.org/media/14090/buncefield-incident-summary-11-dec-05.pdf", "incident summary") + " records multiple explosions and a fire that engulfed 20 large tanks, burned for 5 days, injured 43 people and cost £894 million."),
    mistakes([
        ("Gauge stuck, nobody noticed:", "The servo level sensor of the automatic tank gauge stuck, so the displayed level stopped rising while the tank filled."),
        ("Backup switch left in test:", "The independent high level switch failed to operate because its test arm had not been locked in the operate position. A " + ext("https://www.hse.gov.uk/safetybulletins/comah-large-tanks.htm", "safety alert on these switches") + " warns they can look normal when tested yet stay inoperative."),
        ("Inventory not watched:", "Inadequate monitoring of tank inventories is listed among the root causes."),
    ]),
    p("This is why the fifth edition requires annual proof tests of the whole loop, from sensor through logic solver to the valve. Compare " + link("/point-level-vs-continuous-level-measurement", "point and continuous level measurement") + " when choosing the independent High High device."),
    h2("faq", "Frequently Asked Questions"),
    faq([
        ("Does API 2350 require a SIL rated system?", "Not as such. It was written to complement IEC 61511 rather than compete with it, and the risk assessment decides the safety integrity level when an automated system is used."),
        ("Can wireless level devices be used for overfill alarms?", "The fifth edition accepts modern digital wireless networks that follow IEC and ISA network standards."),
        ("Can I proof test less often than once a year?", "Only with a technical justification, such as a probability of failure on demand calculation. The " + ext("https://zentacalculator.com/engineering/pfd-avg/", "PFDavg calculator") + " shows how the test interval changes that figure."),
        ("Which level switch suits an independent High High point?", "One that can be tested without being left disabled. Our guide to the " + link("/vibrating-fork-level-switch-working-principle", "vibrating fork level switch") + " covers a common choice, and these " + ext("https://www.instrumentationblog.in/category/process-instrumentation/level-measurement/", "level measurement tutorials") + " cover other types."),
    ]),
]
