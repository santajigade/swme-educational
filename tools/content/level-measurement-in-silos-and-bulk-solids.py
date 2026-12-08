META = {
    "category": "level-measurement-guides",
    "title": "Level Measurement in Silos and Bulk Solids",
    "keyword": "silo level measurement",
    "subtitle": "Why bulk solids are harder to measure than liquids, how 80 GHz radar, guided wave radar, ultrasonic, weighing and point level switches compare, where to mount them and what accuracy to expect",
    "meta_title": "Silo Level Measurement for Bulk Solids Explained",
    "meta_description": "Silo level measurement for bulk solids: angle of repose, dust, low dielectric, 80 GHz radar vs guided wave radar vs ultrasonic, load cells, switches, mounting.",
    "summary": "Sloping surfaces, dust, low dielectric constants and heavy pull forces: how to choose and mount level devices in silos holding powders, pellets and grain.",
    "card_title": "Silo Level Measurement",
    "author": "SWME Technical Staff",
    "published": "2026-12-08",
    "status": "published",
    "sort_order": 16,
    "thumbnail": "thumbnail.webp",
    "infographic": {
        "layout": "flow",
        "title": "Choosing a Silo Level Device",
        "alt": "Infographic showing four steps to choose a silo level device: know the material, look at the silo, check dust and condensation, then pick and mount the device",
        "steps": [
            ["Material", "Grain size and dielectric constant. Many solids are below 2."],
            ["Silo", "Height, diameter, fill point and outlet. Tall narrow silos need a narrow beam."],
            ["Conditions", "Dust during filling, condensation on the roof, build up on the sensor."],
            ["Device", "Radar, guided wave radar or switches, mounted away from the fill stream."],
        ],
    },
}

_C = "#0c8599"
_T = "#0a5f6d"


def _t(x, y, s, size=13, w="600", fill="#343a40", anchor="start"):
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{size}" font-weight="{w}" fill="{fill}">{s}</text>'


def _silo():
    o = ['<defs><marker id="ahs" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#495057"/></marker></defs>']
    # material: heaped surface under the fill point at x 330, down into the hopper
    o.append('<polygon points="250,190 330,150 550,240 550,300 420,385 380,385 250,300" fill="#e9d8a6" stroke="none"/>')
    # silo shell
    o.append('<polyline points="250,60 250,300 380,385 380,405" fill="none" stroke="#495057" stroke-width="3"/>')
    o.append('<polyline points="550,60 550,300 420,385 420,405" fill="none" stroke="#495057" stroke-width="3"/>')
    o.append('<line x1="250" y1="60" x2="550" y2="60" stroke="#495057" stroke-width="3"/>')
    # fill pipe
    o.append('<rect x="320" y="20" width="20" height="40" fill="#adb5bd" stroke="#495057" stroke-width="1.5"/>')
    o.append('<line x1="330" y1="66" x2="330" y2="140" stroke="#495057" stroke-width="2" stroke-dasharray="5 4" marker-end="url(#ahs)"/>')
    # radar at half radius on the far side from the fill point, aimed at the outlet
    o.append(f'<rect x="466" y="44" width="18" height="16" fill="{_C}"/>')
    o.append('<polygon points="470,62 480,62 440,207 418,200" fill="#0c8599" fill-opacity="0.22" stroke="#0c8599" stroke-width="1"/>')
    # point level switches
    o.append('<rect x="550" y="98" width="26" height="12" fill="#e67700"/><line x1="550" y1="104" x2="532" y2="104" stroke="#e67700" stroke-width="4"/>')
    o.append('<line x1="502" y1="336" x2="490" y2="318" stroke="#e67700" stroke-width="4"/><rect x="492" y="335" width="26" height="12" fill="#e67700" transform="rotate(-33 505 341)"/>')
    # angle of repose marker
    o.append('<line x1="400" y1="179" x2="470" y2="179" stroke="#495057" stroke-width="1" stroke-dasharray="3 3"/>')
    o.append('<path d="M450,179 A50,50 0 0 1 446,198" fill="none" stroke="#495057" stroke-width="1.5"/>')
    # outlet arrow
    o.append('<line x1="400" y1="392" x2="400" y2="415" stroke="#495057" stroke-width="2" marker-end="url(#ahs)"/>')
    # labels, left
    o.append(_t(240, 30, "Fill point", 13, "700", "#343a40", "end"))
    o.append(_t(240, 46, "makes a cone of material", 12, "400", "#555", "end"))
    o.append(_t(240, 176, "Surface slopes at the", 12, "700", "#343a40", "end"))
    o.append(_t(240, 192, "angle of repose, and the", 12, "400", "#555", "end"))
    o.append(_t(240, 208, "slope changes when the", 12, "400", "#555", "end"))
    o.append(_t(240, 224, "silo is emptied", 12, "400", "#555", "end"))
    o.append(_t(240, 96, "Dust fills the space", 12, "700", "#343a40", "end"))
    o.append(_t(240, 112, "above the surface", 12, "400", "#555", "end"))
    o.append(_t(240, 128, "during filling", 12, "400", "#555", "end"))
    o.append(_t(370, 418, "Outlet", 12, "700", "#343a40", "end"))
    # labels, right
    o.append(_t(560, 30, "80 GHz radar at about half", 12, "700", _T))
    o.append(_t(560, 46, "radius, opposite the fill", 12, "400", "#555"))
    o.append(_t(560, 62, "point, aimed at the outlet", 12, "400", "#555"))
    o.append(_t(586, 108, "High level switch", 12, "700", "#a35400"))
    o.append(_t(586, 124, "out of the fill stream", 12, "400", "#555"))
    o.append(_t(545, 372, "Low level switch", 12, "700", "#a35400"))
    o.append(_t(545, 388, "in the hopper wall", 12, "400", "#555"))
    o.append(_t(480, 176, "Repose", 11, "600", "#495057"))
    return "".join(o)


BODY = [
    takeaways([
        "Solids do not lie flat. The surface slopes at the angle of repose, and the slope is different when the silo fills and when it empties.",
        "Dust, low dielectric constants (often below 2) and condensation on the roof decide which technology works.",
        "80 GHz radar gives a narrow beam of about 3° with a 3 inch antenna. Guided wave radar is strong in heavy dust and condensation but takes large pull forces.",
        "VEGA advises not to expect much better than 5% of span, volume or weight from a single silo level reading.",
    ]),
    p("<strong>Silo level measurement</strong> looks simple until the first fill: a heap forms under the inlet, dust fills the air space and the reading jumps about. Endress+Hauser, Emerson and VEGA all publish guidance on why bulk solids behave so differently from liquids. SWME supplies " + link("/level-transmitters", "level transmitters") + " and " + link("/level-switches", "level switches") + " for silos holding powders, pellets and grain."),
    toc([("why", "Why solids are hard to measure"), ("tech", "Silo level measurement technologies"), ("gwr", "Guided wave radar and pull forces"),
         ("compare", "Technologies compared"), ("mount", "Mounting"), ("switches", "Point level switches"),
         ("mistakes", "Common mistakes"), ("faq", "FAQ")]),
    h2("why", "Why Solids Are Hard to Measure"),
    svg(_silo(), "Silo section showing the fill cone, angle of repose, a radar aimed at the outlet and high and low level switches", 425),
    rows([
        ("Sloping surface", "APG describes the surface as an often sloped and irregular cone, shaped by where the silo is filled. Endress+Hauser notes the angle of repose differs between filling and emptying."),
        ("Dust", "Emerson says there is often a considerable amount of dust during the fill cycle. Ultrasonic and laser devices are significantly affected by it."),
        ("Low dielectric constant", "Emerson says many solids have a dielectric constant below 2. Endress+Hauser puts air at 1.0 and most bulk solids above 1.4, so radar echoes are weak."),
        ("Condensation", "The roof is normally the coldest spot in the vessel, and that is where top mounted devices sit."),
        ("Build up and rat holes", "VEGA notes that build up or rat holes can leave material in the silo while the level device still shows a level."),
    ]),
    h2("tech", "Silo Level Measurement Technologies"),
    p("Endress+Hauser's " + ext("https://www.us.endress.com/_storage/asset/4898436/storage/master/file/47932299/download/WP01074F24EN0118%20-%20Measuring%20the%20level%20of%20bulk%20solids%20stored%20in%20silos.pdf", "white paper on measuring bulk solids in silos") + " groups radar by frequency band. C band instruments mostly run at 6 GHz, K band at 26 GHz and W band at 80 GHz, with frequency modulated units typically sweeping from 78 to 82 GHz. The lower frequency penetrates dust and steam better, and the higher frequency gives a narrower beam."),
    table(["Antenna", "Beam angle", "Source"], [
        ["80 GHz, 3 inch", "About 3°", "Endress+Hauser"],
        ["80 GHz, 3/4 inch", "About 14°", "Endress+Hauser"],
        ["26 GHz, 1.5 inch", "About 23°", "Endress+Hauser"],
        ["6 GHz, 6 inch", "About 23°", "Endress+Hauser"],
    ]),
    p("A narrow beam matters in tall, slim silos where a wide beam hits the walls and the fill stream. Endress+Hauser quotes ±3 mm accuracy for 80 GHz radar in bulk solids, ranges up to 410 ft, and good results on small grains under 0.17 inch."),
    p("Ultrasonic level needs particles larger than about 0.1 inch for a reliable reflection, according to Endress+Hauser, and sound is weakened by temperature and moisture in the air space. VEGA says reading during filling is generally not possible with ultrasound. Our " + link("/radar-vs-ultrasonic-level-measurement", "radar vs ultrasonic level measurement") + " guide covers the two principles side by side."),
    INFOGRAPHIC,
    h2("gwr", "Guided Wave Radar and Pull Forces"),
    p("Guided wave radar sends pulses of about 1.2 GHz down a cable into the material. Emerson's " + ext("https://emerson.com/documents/automation/technical-note-measuring-solids-level-volume-rosemount-en-34680.pdf", "technical note on solids level and volume") + " says it gives the highest signal strength in extreme dust, is not affected by condensation, handles fast filling and emptying, and with probe end projection works down to a dielectric constant of 1.1. Its Rosemount 5300 reaches up to 164 ft (50 m) and suits silos under about 33 ft (10 m) in diameter."),
    p("The catch is mechanical. Flowing solids drag the cable downward, and the roof must take the full load. Emerson gives a minimum tensile strength of 12 kN for a 4 mm cable and 29 kN for a 6 mm cable, and in its examples for a long probe in a large silo, the calculated pull from cement exceeds the probe's limit. Its guidance:"),
    checklist([
        ("Let the probe hang free", "Forces on a tied down probe are two to ten times higher than on one with a ballast weight."),
        ("If it must be anchored, leave slack", "Allow a sag of at least 1 cm per metre, and do not fix probes of 30 m or longer."),
        ("Ground it", "For plastic pellets, Emerson asks for a grounding resistance below 1 Ω to deal with static."),
        ("Pick the heavier cable for sticky products", "The 6 mm probe is recommended where build up is a risk."),
    ]),
    p("For setup and fault finding, see our " + link("/guided-wave-radar-level-measurement", "guided wave radar level measurement") + " guide and these " + ext("https://www.instrumentationblog.in/guided-wave-radar-troubleshooting/", "guided wave radar troubleshooting steps") + "."),
    h2("compare", "Technologies Compared"),
    table(["Method", "Strengths", "Limits"], [
        ["80 GHz radar", "Narrow beam, ±3 mm, long range, no load on the roof", "Weak echoes from low dielectric solids; may need air purge in dust"],
        ["Guided wave radar", "Highest signal in heavy dust, unaffected by condensation", "Pull forces, probe wear, single point reading"],
        ["Ultrasonic", "No contact with the product", "Dust, temperature and moisture in the air space; poor during filling"],
        ["Cable and weight (yo yo)", "Mechanical, widely used in the past", "VEGA lists build up, cable abrasion, roof loading and cable breakage"],
        ["Load cells", "Weighs the contents directly", "Residual weight from build up, tare errors, not suited to concrete or multi compartment silos"],
    ]),
    dyk("Level and weight are not the same thing in silo level measurement. VEGA gives the example of taking 3 tonnes from a 30 tonne silo: a level system can show that to within about a tonne either way, because the surface shape and bulk density keep changing."),
    p("Silo level measurement gives a height, and turning it into volume needs the silo geometry. The " + ext("https://zentacalculator.com/engineering/cone-bottom-tank-volume/", "cone bottom tank volume calculator") + " works out the contents of a cylinder with a conical hopper, and the " + ext("https://zentacalculator.com/engineering/vertical-tank-volume/", "vertical tank volume calculator") + " handles flat bottomed bins. For large silos, Processing magazine describes up to eight radars averaged into one volume figure, and Emerson notes that a single device sees only a small area and may miss the highest point."),
    h2("mount", "Mounting"),
    checklist([
        ("Keep away from the fill stream", "Emerson says a device at the fill point gives an inconclusive reading, and switches in the stream can be damaged."),
        ("Radar at about half radius", "VEGA places it opposite the fill point, pointing toward the outlet. Endress+Hauser uses an adjustable flange to align it with the angle of repose, and says the beam must never reach the wall."),
        ("Guided wave radar at 1/3 to 1/2 of the radius", "Emerson keeps it at least 50 cm from the wall, or 10 cm from smooth metal walls, and as far as possible from filling and emptying ports."),
        ("Keep nozzles short", "For guided wave radar, Emerson limits nozzle height to the nozzle diameter plus 100 mm and advises against nozzles of DN250 or larger."),
    ]),
    h2("switches", "Point Level Switches"),
    p("High and low level switches protect against overfilling and running empty, and Emerson notes they are insensitive to dust, electrical charge and adhesion. Each type has a weak spot:"),
    rows([
        ("Rotating paddle", "Not affected by dust, static or caking, but sensitive to strong mechanical vibration."),
        ("Vibrating fork", "Emerson warns it is prone to bridging in poorly flowing media such as flour."),
        ("Vibrating rod", "Not affected by bridging, but not suited to heavy mechanical loads."),
        ("Capacitance", "Works from a dielectric constant of 1.5 and uses active shielding against build up."),
    ]),
    p("Our " + link("/level-switch-types", "level switch types") + " guide explains each principle, and more " + ext("https://www.instrumentationblog.in/category/process-instrumentation/level-measurement/", "level measurement articles") + " cover other vessels."),
    h2("mistakes", "Common Mistakes"),
    mistakes([
        ("Mounting at the centre or next to the fill pipe.", "Emerson says non contacting radar should not sit in the centre of the silo, and a device at the fill point gives an inconclusive reading."),
        ("Ignoring the roof load.", "Emerson's examples show pull forces of tens of kilonewtons on long probes in cement and wheat. Check the roof and the probe rating first."),
        ("Expecting liquid accuracy.", "VEGA's 5% guide for silo level measurement reflects the sloped surface and changing bulk density, not the instrument alone."),
    ]),
    h2("faq", "Frequently Asked Questions"),
    faq([
        ("What is the best technology for silo level measurement?", "There is no single answer. 80 GHz radar puts no load on the roof and has a narrow beam; guided wave radar gives the strongest signal in heavy dust and condensation. Start from the material, the silo and the conditions."),
        ("Why does my silo level reading jump during filling?", "The fill stream, dust and a growing cone under the inlet all affect the reading. Move the device away from the fill point and aim it at the outlet."),
        ("Can I use load cells instead of a level sensor?", "Yes, where the silo suits it. VEGA warns about residual weight from build up and tare errors, and load cells do not fit concrete or multi compartment silos."),
    ]),
]
