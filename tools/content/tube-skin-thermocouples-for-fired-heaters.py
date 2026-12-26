META = {
    "category": "temperature-measurement-guides",
    "title": "Tube Skin Thermocouples for Fired Heaters",
    "keyword": "tube skin thermocouple",
    "subtitle": "Why tube metal temperature matters, weld pad, V pad and heat shield designs, sheath and thermocouple type, routing and expansion loops, and how they compare with pyrometers",
    "meta_title": "Tube Skin Thermocouples for Fired Heaters Guide",
    "meta_description": "How a tube skin thermocouple measures fired heater tube metal temperature: weld pad, V pad and heat shield designs, type K vs N, sheath limits, expansion loops.",
    "summary": "Tube skin thermocouples for fired heaters: why tube metal temperature matters, attachment designs, sheath and type choice, routing and pyrometer comparison.",
    "card_title": "Tube Skin Thermocouples for Fired Heaters",
    "author": "SWME Technical Staff",
    "published": "2026-12-26",
    "status": "published",
    "sort_order": 25,
    "thumbnail": "thumbnail.webp",
}

_C = "#d9480f"
_TX = "#a33608"

_SVG = (
    # firebox background
    '<rect x="10" y="10" width="560" height="360" rx="10" fill="#fff4e6" stroke="#ffd8a8"/>'
    + f'<text x="30" y="36" font-size="14" font-weight="700" fill="{_TX}">Radiant section</text>'
    # furnace wall (refractory)
    + '<rect x="570" y="10" width="50" height="360" fill="#ced4da" stroke="#868e96" stroke-width="2"/>'
    + '<text x="595" y="390" text-anchor="middle" font-size="12" fill="#495057">Furnace wall</text>'
    # vertical tube
    + '<rect x="150" y="10" width="70" height="360" fill="#adb5bd" stroke="#495057" stroke-width="2"/>'
    + '<text x="185" y="390" text-anchor="middle" font-size="12" fill="#495057">Process tube</text>'
    # weld pad at measuring point
    + f'<rect x="220" y="80" width="12" height="40" fill="{_C}" stroke="{_TX}" stroke-width="1.5"/>'
    # heat shield over pad
    + '<path d="M222,70 L250,70 L250,140 L222,140" fill="none" stroke="#495057" stroke-width="4"/>'
    # MI cable down the tube with clips
    + f'<path d="M232,100 L240,100 L240,250" fill="none" stroke="{_TX}" stroke-width="3"/>'
    + "".join(f'<rect x="218" y="{y}" width="28" height="6" fill="#495057"/>' for y in (170, 215))
    # expansion loop: single coil
    + f'<path d="M240,250 C240,300 320,300 320,270 C320,240 270,240 280,280 C290,320 360,320 380,300 L560,300" fill="none" stroke="{_TX}" stroke-width="3"/>'
    # through wall to terminal head
    + f'<line x1="560" y1="300" x2="650" y2="300" stroke="{_TX}" stroke-width="3"/>'
    + '<rect x="650" y="282" width="56" height="36" rx="6" fill="#ffffff" stroke="#495057" stroke-width="2"/>'
    + '<text x="678" y="304" text-anchor="middle" font-size="11" fill="#212529">Head</text>'
    + '<line x1="706" y1="300" x2="760" y2="300" stroke="#495057" stroke-width="2" stroke-dasharray="5,4"/>'
    + '<text x="733" y="290" text-anchor="middle" font-size="11" fill="#495057">to DCS</text>'
    # labels
    + '<line x1="256" y1="96" x2="330" y2="70" stroke="#495057"/>'
    + '<text x="335" y="66" font-size="12" fill="#212529">Weld pad with junction</text>'
    + '<text x="335" y="82" font-size="12" fill="#212529">under a heat shield</text>'
    + '<line x1="244" y1="192" x2="330" y2="180" stroke="#495057"/>'
    + '<text x="335" y="184" font-size="12" fill="#212529">MI cable held by tube clips</text>'
    + '<text x="335" y="246" font-size="12" fill="#212529">Expansion loop takes up</text>'
    + '<text x="335" y="262" font-size="12" fill="#212529">tube growth</text>'
    + '<text x="440" y="326" font-size="12" fill="#212529">Fixed exit through the wall</text>'
    + '<text x="240" y="352" font-size="12" fill="#495057">Radiant heat from burners and flue gas</text>'
)

BODY = [
    takeaways([
        "A tube skin thermocouple measures the metal temperature of fired heater tubes continuously, to protect tube life and catch coking early.",
        "WIKA ties creep above the design limit to tube life falling from a typical 10 years to half that, and to a few days near 1,090 °C.",
        "Weld pads suit trending; V pads and heat shielded pads are for accuracy, high heat flux and flame impingement.",
        "Type N stays stable to about 1,204 °C, where type K starts to drift; Inconel 600 sheaths are good to about 1,150 °C without sulphur.",
    ]),
    p("A heater tube can look fine through the peephole while coke builds up inside it. A <strong>tube skin thermocouple</strong> welded to the tube shows the metal temperature all the time, not just during a survey. Below are the pad designs, sheath choices and routing details we check when quoting " + link("/rtd-thermocouples", "thermocouple assemblies") + " for fired heaters and reformers."),

    h2("why", "Why Measure the Tube Metal?"),
    p("WIKA's " + ext("https://www.wika.com/en-ca/lp_tubeskin_temperature_measurement_solutions.WIKA", "tubeskin measurement overview") + " lists three jobs: estimating tube life, trending, and acting as a safeguard. Done well, it says, the measurement can extend tube life and raise production."),
    h3("Coking"),
    p("In a WIKA coker heater case study, excess temperature was a major cause of coking. Coke insulates the tube wall, so operators fire harder to hold outlet temperature, which wastes fuel."),
    h3("Creep"),
    p("In WIKA's article on reformers, metal running above its design limit suffers irreversible creep, cutting a typical 10 year tube life in half. Near 1,090 °C the life can drop to a few days."),
    h3("Startup"),
    p("The same article describes a reformer startup: hot nitrogen above the dew point, then saturated steam up to catalyst reduction temperature, then the burners. Light too many burners and tube life can fall to days, hours or even minutes."),

    h2("pads", "Pad Designs Compared"),
    table(["Design", "How it is built", "Best for"], [
        ["Weld pad", "Thin pad welded to the tube, grounded or ungrounded junction", "Lower temperature trending where accuracy is not crucial and flames do not touch the tube"],
        ["V pad", "Machined V block welded to the MI cable; junction welded into the pad base", "Accuracy and fast response; compacted insulation shields the junction from radiant heat"],
        ["Shielded pad", "Weld pad under a moulded insulating heat shield", "High heat flux and flame impingement; the cable leaves the radiant zone quickly"],
        ["Removable sensor", "Weld pad on a guide channel with heat shield; sensor slides in", "Replacing the sensor at turnaround without welding on the tube"],
    ]),
    p("The rows summarise WIKA's " + ext("https://www.wika.com/en-tr/tubeskin_thermocouples.WIKA", "tubeskin thermocouple range") + ". Its removable TC59 X design covers 0 to 1,260 °C. In the coker study, a shielded pad needed one weld pass and one penetrant test instead of two or three passes and two tests."),

    h2("sheath", "Type and Sheath Choice for a Tube Skin Thermocouple"),
    p("Béla Lipták's " + ext("https://www.controlglobal.com/articles/2007/040", "answer on failing tube skin thermocouples") + " in Control Global is a good reference here. Type K is the most linear thermocouple and suits oxidising atmospheres, while type N stays stable to about 1,204 °C, where type K starts to become unstable."),
    table(["Sheath", "Maximum temperature", "Conditions"], [
        ["304 stainless steel", "Below 900 °C", "Process not highly corrosive"],
        ["Inconel 600", "Up to 1,150 °C", "Oxidising atmosphere, no sulphur"],
        ["Platinum rhodium", "Up to 1,650 °C", "Oxidising, no silica or halogens"],
    ]),
    p("Lipták assumes grounded junctions touching the sheath tip, which respond a few seconds faster than ungrounded ones. Insulation in an MI cable eventually breaks down and creates ground loops, so he recommends a fully isolated input. Our " + link("/mineral-insulated-thermocouple-cable-explained", "MI cable guide") + " and " + link("/thermocouple-types-explained", "thermocouple types guide") + " go deeper."),

    h2("install", "Placement, Routing and Expansion"),
    svg(_SVG, "Simplified radiant section view: the junction sits in a weld pad under a heat shield on the process tube, the MI cable runs down the tube in clips, then through an expansion loop to a fixed exit in the furnace wall and a terminal head outside.", 400),
    rows([
        ("Spacing", "WIKA gives radiant tube spacing of 300 to 450 mm and convection spacing of 150 to 230 mm. In the convection section, sensors usually go only on the bottom row of shock tubes."),
        ("Radiation", "Lipták's sketch carries one firm rule: the thermocouple must always be shielded from furnace radiation."),
        ("Expansion loops", "If the cable is anchored at a fixed exit and the tube moves, you need a loop: S loop, single coil, multiple coil or spiral."),
    ]),
    p("The " + ext("https://zentacalculator.com/engineering/thermal-expansion/", "thermal expansion calculator") + " works out how far a tube grows between cold and running temperature, which tells you how much slack the loop must take."),

    h2("example", "A Steam Reformer Retrofit"),
    p("WIKA published a case study on a steam methane reformer where the owner wanted to cut fuel use and raise output. The numbers give a feel for the scale of a typical job."),
    rows([
        ("Tubes", "96 tubes of 24/35 Cr/Ni alloy with Nb and Ti, 6 inch outside diameter and 13.3 m long, close to the end of their life."),
        ("Temperature", "Tube walls ran at 750 to 820 °C."),
        ("Sensors", "Removable sensors under heat shields, so elements can be changed without welding on the tubes."),
        ("Exit", "Cables left through a piston style exit at the furnace floor, routed so the transition never passed its temperature limit."),
        ("Result", "Every element still worked at the first turnaround, and WIKA reports minimum risk of overheating and creep failure."),
    ]),

    h2("pyrometers", "Thermocouples or Pyrometers?"),
    p("Optical and laser pyrometers and gold cup contact probes are manual spot checks, and none gives continuous monitoring. The gold cup loses heat through the open port. WIKA notes that the hotter furnace around the tube complicates the emissivity correction, and some tubes cannot be seen at all."),
    p("Our " + link("/infrared-temperature-measurement-basics", "infrared measurement guide") + " explains the emissivity problem. WIKA concludes that surface thermocouples are the most effective way to watch tube wall temperature continuously; we see pyrometer surveys as a useful cross check."),
    dyk("In the case Lipták answered, 7 of 16 tube skin thermocouples on one heater failed within three months. They had 446 stainless steel sheaths, 3/8 inch in diameter."),
    checklist([
        ("Name the duty", "Trending only, or alarms and tube life tracking? That decides weld pad or shielded pad."),
        ("Pick type and sheath", "Type K or N, and a sheath rated above the highest skin temperature, checked against sulphur."),
        ("Plan the route", "Clip spacing, loop type and wall exit, with the transition outside the hot zone."),
        ("Plan the spares", "A removable sensor or attachment block lets you swap elements at turnaround; see our " + link("/thermocouple-tolerance-classes-explained", "tolerance classes guide") + " for the accuracy to order."),
    ]),

    h2("faq", "Frequently Asked Questions"),
    faq([
        ("How long should a tube skin thermocouple last?", "WIKA sets the minimum as one turnaround cycle, along with accuracy, easy installation and early warning of overheating from coke."),
        ("What tube temperatures are typical in a steam reformer?", "WIKA gives about 850 °C at the top of a top fired reformer and up to 900 °C in side fired designs. One case study ran tube walls at 750 to 820 °C."),
        ("Can I connect these to a standard temperature transmitter?", "Yes, through a " + link("/temperature-transmitters", "temperature transmitter") + " with an isolated input, as Lipták advises. These " + ext("https://www.instrumentationblog.in/category/process-instrumentation/temperature-measurements/", "temperature measurement notes") + " cover the wiring side."),
    ]),
]
