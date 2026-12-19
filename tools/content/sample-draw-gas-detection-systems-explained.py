META = {
    "category": "gas-detection-guides",
    "title": "Sample Draw Gas Detection Systems Explained",
    "keyword": "sample draw",
    "subtitle": "How pumped and aspirated sample draw gas detectors work, where they fit, how tubing size and length set the transport delay, which tubing suits which gas, and how to calibrate them",
    "meta_title": "Sample Draw Gas Detection Systems Explained",
    "meta_description": "Sample draw gas detection explained: pumped and aspirated designs, transport delay by tubing size, tubing for reactive gases, flow alarms and calibration.",
    "summary": "How sample draw gas detectors pull air from a remote point to the sensor: pumps and aspirators, transport delay, tubing choice, condensation, flow alarms and calibration.",
    "card_title": "Sample Draw Gas Detection Systems",
    "author": "SWME Technical Staff",
    "published": "2026-12-19",
    "status": "published",
    "sort_order": 23,
    "thumbnail": "thumbnail.webp",
}

_C = "#2b8a3e"
_TX = "#1f6a2f"


def _box(x, y, w, label1, label2=""):
    out = f'<rect x="{x}" y="{y}" width="{w}" height="60" rx="10" fill="#ecf8ee" stroke="{_C}" stroke-width="2"/>'
    if label2:
        out += f'<text x="{x + w / 2}" y="{y + 26}" text-anchor="middle" font-size="13" font-weight="600" fill="{_TX}">{label1}</text>'
        out += f'<text x="{x + w / 2}" y="{y + 44}" text-anchor="middle" font-size="13" font-weight="600" fill="{_TX}">{label2}</text>'
    else:
        out += f'<text x="{x + w / 2}" y="{y + 35}" text-anchor="middle" font-size="13" font-weight="600" fill="{_TX}">{label1}</text>'
    return out


def _arrow(x1, y1, x2, y2):
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{_C}" stroke-width="2.5" marker-end="url(#ah)"/>'


_SVG = (
    arrow_defs(_C)
    # remote point: duct
    + '<rect x="20" y="40" width="130" height="80" fill="#f1f3f5" stroke="#495057" stroke-width="2"/>'
    + '<text x="85" y="72" text-anchor="middle" font-size="13" fill="#212529">Remote point</text>'
    + '<text x="85" y="90" text-anchor="middle" font-size="12" fill="#495057">crankcase, tunnel</text>'
    + '<circle cx="140" cy="100" r="7" fill="#868e96"/>'
    + '<text x="85" y="140" text-anchor="middle" font-size="12" fill="#212529">Dust filter on</text>'
    + '<text x="85" y="156" text-anchor="middle" font-size="12" fill="#212529">the tubing end</text>'
    # long tubing
    + '<path d="M147,100 C220,100 220,40 290,40 S360,100 400,100" fill="none" stroke="#495057" stroke-width="4"/>'
    + '<text x="290" y="28" text-anchor="middle" font-size="12" fill="#212529">Sample tubing: volume sets the delay</text>'
    + _arrow(400, 100, 418, 100)
    # components
    + _box(420, 70, 140, "Coalescing or", "hydrophobic filter")
    + _arrow(560, 100, 598, 100)
    + _box(600, 70, 170, "Pump or", "air aspirator")
    + _arrow(685, 130, 685, 188)
    + _box(600, 190, 170, "Flow switch", "fault below set flow")
    + _arrow(600, 220, 562, 220)
    + _box(420, 190, 140, "Sensor chamber", "and transmitter")
    + _arrow(420, 220, 342, 220)
    + _box(200, 190, 140, "Exhaust vented", "to a safe area")
    # cal gas
    + '<rect x="372" y="300" width="36" height="70" rx="8" fill="#fff3bf" stroke="#f59f00" stroke-width="2"/>'
    + '<text x="390" y="392" text-anchor="middle" font-size="12" fill="#212529">Cal gas</text>'
    + '<line x1="390" y1="300" x2="390" y2="106" stroke="#f59f00" stroke-width="2" stroke-dasharray="5 4"/>'
    + '<text x="420" y="320" font-size="12" fill="#212529">Two way valve or cal inlet sends gas</text>'
    + '<text x="420" y="336" font-size="12" fill="#212529">through the same path as the sample</text>'
)

BODY = [
    takeaways([
        "A sample draw detector pulls air from the point of interest through tubing to a sensor elsewhere, using a pump or a compressed air aspirator.",
        "Transport delay is roughly the tubing volume divided by the sample flow, so bore size matters as much as length.",
        "Reactive gases such as Cl2, HCl, HF, NO2 and SO2 are absorbed by tubing and moisture; some makers rule them out of sample draw entirely.",
        "A flow switch raises a fault when flow drops, and calibration gas should go in through the same path the sample takes.",
    ]),
    p("A <strong>sample draw</strong> system draws gas from the detection point to a detector somewhere else, usually with a pump. The sensors are the usual electrochemical, catalytic bead, infrared and PID types found across our " + link("/gas-detectors", "gas detectors") + "."),
    h2("fit", "Where Sample Draw Fits and Where It Struggles"),
    twocol([
        ("Good fits", "bi-check-circle", [
            "Pumping stations, large laboratories and gas hoods",
            "LNG ship engine crankcases, monitored for LEL with an aspirator",
            "Belt dryers where solvent vapour is watched by infrared",
            "Tunnels and piping runs, where sequential sampling cuts the number of detectors",
        ]),
        ("Watch out for", "bi-exclamation-triangle", [
            "Reactive gases that cling to tubing walls and moisture",
            "Sample lines below freezing without heat tracing",
            "Condensation when sampling from a warm area to a cooler one",
            "Delay from long, wide bore tubing",
        ]),
    ]),
    p("The applications come from a " + ext("https://www.draeger.com/en-us_us/Safety/Gas-Sampling-Systems", "gas sampling systems overview") + " and a " + ext("https://sensidyne.com/wp-content/uploads/2024/03/Sensidyne_Sample-Draw-Datasheet_031114rD.pdf", "pumped sample draw datasheet") + ". For tanks and pits see our guide to " + link("/gas-detection-in-confined-spaces", "gas detection in confined spaces") + "."),
    h2("inside", "Inside a Sample Draw System"),
    svg(_SVG, "Sample draw gas detection flow path: remote sample point with dust filter, tubing, coalescing or hydrophobic filter, pump or aspirator, flow switch, sensor chamber and exhaust to a safe area, with a calibration gas inlet joining the same path.", 400),
    rows([
        ("Pump", "One datasheet rates its diaphragm pump at 1.0 L/min against 40 inches of water column."),
        ("Aspirator", "An air aspirator needs clean, dry air at 30 to 40 psig, 40 psi being the maximum, and gives about 1 L/min."),
        ("Flow switch", "In the aspirated version the flow fault trips at 300 cc/min, plus or minus 100 cc/min, and a fault for up to 20 seconds at start up is normal."),
        ("Exhaust", "The sample must be vented to a safe outdoor area."),
    ]),
    p("Pump and aspirator figures are from the datasheet and an " + ext("https://sensidyne.com/wp-content/uploads/2024/03/Sample-Draw-Aspirated_360-0155-02rE.pdf", "aspirated sample draw manual") + ". The aspirated unit accepts sample at 0 to 50 °C, non condensing."),
    h2("delay", "Transport Delay in the Sample Draw Line"),
    p("A " + ext("https://automation.honeywell.com/content/dam/his-sandbox/products/gas-and-flame-detection/documents/Technical-Note-140_The-Effect-of-Extension-Tubing-Volume-and-Vacuum-on-Sample-Flow-for-R.pdf", "technical note on extension tubing") + " lists delays at 300 cc/min. Wider tubing holds far more gas per metre, so delay climbs with bore."),
    table(["Tubing (OD, ID)", "10 ft", "30 ft", "100 ft"], [
        ["4 mm OD, 2.8 mm ID PTFE", "4 s", "11 s", "38 s"],
        ["3/16 in OD, 0.127 in ID", "5 s", "15 s", "50 s"],
        ["1/4 in OD, 0.190 in ID", "11 s", "33 s", "112 s"],
        ["3/8 in OD, 0.311 in ID", "30 s", "90 s", "299 s"],
        ["1/2 in OD, 0.436 in ID", "59 s", "176 s", "587 s"],
    ]),
    h3("Worked example"),
    p("Our own check: 30 m of 2.8 mm ID tubing holds about 6.2 cc per metre, or 186 cc. At 300 cc/min the gas takes about 37 s to arrive; at 1 L/min it takes about 11 s."),
    p("The same 30 m in 0.190 in ID tubing holds about 549 cc, which is roughly 110 s at 300 cc/min. Add the sensor's own response, which one maker quotes as 90% in 30 seconds."),
    p("The note also recommends keeping vacuum below about 40 inches of water, and using very small bore tubing only for runs of a few metres."),
    h2("flow", "Pressure Drop and Sample Flow"),
    p("A pump is needed when the pressure difference between the sample point and the sensor is not enough to move the gas. Aspirators driven by compressed air are an alternative that needs less maintenance."),
    p("In the technical note, 10 ft of 1/16 in ID tubing on a 500 cc/min instrument creates 13 inches of water, and flow falls from 540 to 450 cc/min."),
    p("By contrast, 100 ft of 2.8 mm ID tubing on a 650 cc/min unit adds only about 10 inches of water, and flow stays near 550 cc/min. The note recommends wider bore tubing for longer distances."),
    p("Flow also has to suit the sensor. One combustible sample draw unit pulls 3.0 SCFH, sends 1.0 SCFH to the sensor and raises a fault below 0.6 SCFH."),
    h2("tubing", "Tubing Material and Reactive Gases"),
    p("A " + ext("https://www.hse.gov.uk/Research/rrhtm/rr635.htm", "study on tubing type and response time") + " found PTFE and FEP gave similar results for H2S, NO and NO2. Tygon matched them at T10 but was considerably slower at T90 for H2S and NO, and toluene through Tygon took over an hour to reach T90."),
    rows([
        ("Non reactive gases", "Tygon tubing is sufficient, says the aspirated manual."),
        ("Reactive gases", "HCl, Cl2, HF, SO2, ClO2, NO2 and ETO need Teflon tubing. The same maker still says not to use the system for Cl2, ClO2, ETO, HCl, HCN, HF, NO2, O3, COCl2 and SO2."),
        ("VOCs", "Never use Tygon or rubber for VOCs. Teflon or metal absorbs the least, and stiff polyurethane is a good second choice."),
    ]),
    p("Our guide to " + link("/photoionization-detectors-for-voc-detection", "photoionization detectors") + " covers the sensors most often used for VOCs."),
    h2("cal", "Calibration, Filters and Flow Alarms"),
    p("One manual for a combustible sample draw detector connects the demand flow regulator to the inlet fitting, so the gas follows the sample path. It recommends calibration every 3 months, a monthly response test and daily visual checks."),
    p("Its hydrophobic filter keeps water and particles out of the flow and sensor; replace it when it looks dirty, discoloured or clogged. Coalescing filters on other units should be changed often enough to keep pressure drop low."),
    dyk("Condensation in the line can be predicted. The " + ext("https://zentacalculator.com/engineering/dew-point/", "dew point calculator") + " shows the temperature at which moisture in the sample will condense, so you can tell whether the tubing route needs heat tracing."),
    h2("faq", "Frequently Asked Questions"),
    faq([
        ("How long can a sample line be?", "It depends on the unit. One combustible detector manual allows 100 feet of inlet line with 1/8 in ID tubing, or 100 feet each of inlet and exhaust with 0.170 in ID tubing."),
        ("Can the detector sit in a hazardous area?", "One pumped unit is rated for Class I Division 2 locations and samples from Class I Division 1. Our guide to " + link("/hazardous-area-zones-and-gas-detector-selection", "hazardous area zones") + " explains how zones and divisions compare."),
        ("How should I bump test a sample draw detector?", "Apply gas at the sample inlet so the test proves tubing, filters and pump as well as the sensor. Our " + link("/bump-test-vs-calibration-gas-detectors", "bump test vs calibration") + " guide covers the difference, and " + link("/calibration-gas-cylinders-regulators-and-shelf-life", "calibration gas cylinders") + " covers the gas."),
    ]),
]
