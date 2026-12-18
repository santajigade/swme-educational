META = {
    "category": "gas-detection-guides",
    "title": "Calibration Gas Cylinders, Regulators and Shelf Life",
    "keyword": "calibration gas",
    "subtitle": "How long each calibration gas mixture lasts, why reactive gases expire first, which cylinder sizes and regulators to buy, and how to store and dispose of cylinders",
    "meta_title": "Calibration Gas Cylinders, Regulators and Shelf Life",
    "meta_description": "Calibration gas shelf life by gas, why H2S, Cl2 and NO2 expire sooner, cylinder sizes and materials, fixed flow and demand regulators, storage and disposal.",
    "summary": "Calibration gas shelf life from 4 to 28 months by gas, why reactive mixtures expire first, cylinder sizes, regulator types, storage, expiry and disposal of empty cylinders.",
    "card_title": "Calibration Gas Cylinders and Shelf Life",
    "author": "SWME Technical Staff",
    "published": "2026-12-18",
    "status": "published",
    "sort_order": 22,
    "thumbnail": "thumbnail.webp",
}

_C = "#2b8a3e"
_TX = "#1f6a2f"

_DATA = [
    ("LEL, O2, CO, CO2", 28), ("H2S", 19), ("SO2", 19), ("NH3", 14), ("NO", 14),
    ("HCN", 14), ("PH3", 14), ("HCl", 9), ("Cl2", 7), ("NO2", 4),
]


def _chart():
    x0, y0, bh, gap, scale = 190, 60, 22, 8, 18  # 18 px per month
    out = f'<text x="400" y="28" text-anchor="middle" font-size="15" font-weight="700" fill="{_TX}">Guaranteed shelf life by calibration gas (months)</text>'
    for m in range(0, 31, 6):
        x = x0 + m * scale
        out += f'<line x1="{x}" y1="{y0 - 6}" x2="{x}" y2="{y0 + len(_DATA) * (bh + gap)}" stroke="#e9ecef"/>'
        out += f'<text x="{x}" y="{y0 + len(_DATA) * (bh + gap) + 18}" text-anchor="middle" font-size="12" fill="#495057">{m}</text>'
    for i, (name, months) in enumerate(_DATA):
        y = y0 + i * (bh + gap)
        col = _C if i == 0 else ("#e67700" if name in ("PH3", "HCl", "Cl2", "NO2") else "#74b816")
        out += f'<text x="{x0 - 10}" y="{y + 16}" text-anchor="end" font-size="13" fill="#212529">{name}</text>'
        out += f'<rect x="{x0}" y="{y}" width="{months * scale}" height="{bh}" rx="4" fill="{col}"/>'
        out += f'<text x="{x0 + months * scale + 6}" y="{y + 16}" font-size="12" fill="#212529">{months}</text>'
    ly = y0 + len(_DATA) * (bh + gap) + 40
    out += f'<rect x="190" y="{ly - 11}" width="12" height="12" fill="{_C}"/><text x="208" y="{ly}" font-size="12" fill="#212529">Group I</text>'
    out += f'<rect x="290" y="{ly - 11}" width="12" height="12" fill="#74b816"/><text x="308" y="{ly}" font-size="12" fill="#212529">Group II</text>'
    out += f'<rect x="400" y="{ly - 11}" width="12" height="12" fill="#e67700"/><text x="418" y="{ly}" font-size="12" fill="#212529">Group III</text>'
    return out


BODY = [
    takeaways([
        "Stable mixtures such as methane, oxygen and CO carry a shelf life of about 28 months from one maker; NO2 carries only 4.",
        "Reactive gases slowly react with moisture, oxygen and the cylinder wall, so their concentration falls until the cylinder expires.",
        "A mixed cylinder expires with its shortest lived component.",
        "Never calibrate with an expired cylinder, and keep cylinders in a cool, dry place out of vehicles.",
    ]),
    p("A gas detector is only as accurate as the gas used to calibrate it. Every detector in our " + link("/gas-detectors", "gas detectors") + " range relies on a certified <strong>calibration gas</strong> mixture, delivered through the right regulator, at a concentration that is still within date."),
    p("How often to bump test and calibrate is covered in our guide to " + link("/bump-test-vs-calibration-gas-detectors", "bump testing versus calibration") + "."),
    h2("shelf", "Calibration Gas Shelf Life by Gas"),
    svg(_chart(), "Bar chart of guaranteed shelf life by calibration gas: 28 months for LEL, oxygen, CO and CO2; 19 for H2S and SO2; 14 for NH3, NO, HCN and PH3; 9 for HCl; 7 for chlorine; 4 for NO2.", 420),
    p("The chart uses one maker's guaranteed figures from " + ext("https://www.indsci.com/en/blog/what-you-need-to-know-about-calibration-gas-shelf-life", "this calibration gas shelf life guide") + ". It notes that actual life may be longer depending on transit time, and that nothing a user or maker does will extend it."),
    h3("How one maker groups the gases"),
    rows([
        ("Group I, 28 months", "LEL gases such as methane, pentane and hydrogen, plus oxygen, CO and CO2."),
        ("Group II, 14 to 19 months", "H2S and SO2 at 19 months; NH3, NO and HCN at 14."),
        ("Group III, 4 to 14 months", "Chlorine 7, HCl 9, NO2 4 and phosphine 14 months."),
        ("Group IV, 9 months", "Four gas bump cylinders and CO bump cylinders."),
    ]),
    p("Group I gases can share a cylinder with H2S, NO2 or SO2, which is how common four gas mixes are made."),
    h3("Other suppliers"),
    table(["Supplier figure", "Reactive gases", "Stable gases"], [
        ["Detector accessories retailer", "8 to 12 months (H2S, Cl2, SO2, NH3, HCl)", "Up to 3 years"],
        ["Cylinder supplier FAQ", "12 to 18 months in aluminium; NO2 as short as 6 months", "36 to 48 months in steel"],
        ["Gas producer", "H2S mixtures extended to 24 months", "Not stated"],
    ]),
    p("The spread is real: cylinder preparation differs between suppliers. Plan around the date printed on your own cylinder, not a typical figure."),
    h2("why", "Why Reactive Mixtures Expire First"),
    p("Gases such as H2S, chlorine, SO2, ammonia and HCl react with moisture, oxygen and other materials, including traces on the cylinder wall. Each reaction removes a little of the target gas, so the concentration drifts down over time."),
    p("Suppliers passivate, or treat, cylinders for these gases. A " + ext("https://pksafety.com/blogs/pk-safety-blog/whats-the-shelf-life-of-common-calibration-gases", "shelf life explainer") + " says rough internal walls can hold contaminants, while smoother walls mean fewer reactions and a longer life."),
    dyk("When several gases share one cylinder, the expiry date defaults to the gas that will expire first. A four gas mix with H2S expires with the H2S, not the methane."),
    p("A low calibration gas concentration makes the detector read high after calibration, because it is spanned to a value that is not really there. Our " + link("/h2s-gas-detection-basics", "H2S detection guide") + " explains why that matters at low alarm levels."),
    h2("cylinders", "Cylinder Sizes, Materials and Valves"),
    rows([
        ("Material", "Reactive mixtures usually go in aluminium cylinders and stable gases in steel."),
        ("Sizes", "One maker lists 5.8 L bump cylinders, an 11 L aerosol, and cylinders of 34, 58, 103, 116 and 552 L, with larger sizes beyond."),
        ("Valves", "Small disposable cylinders commonly use a CGA C10 connection; larger cylinders use other CGA outlets, so the regulator must match."),
        ("Certificates", "Each cylinder, or each batch, comes with a certificate of analysis. One supplier traces its primary standards to 1% NIST traceable gas."),
    ]),
    p("Sizes, outlets and regulators above are from a " + ext("https://www.indsci.com/en/explore/calibration-gas-and-reference-chart", "calibration gas reference chart") + ". One producer blends gravimetrically and issues certificates to ISO 6141, according to its " + ext("https://microsites.airproducts.com/uk/oneuse/reliability.htm", "page on disposable cylinder reliability") + "."),
    h2("regulators", "Fixed Flow and Demand Regulators"),
    p("The regulator sets how gas leaves the cylinder. The reference chart lists fixed flow regulators at 0.5 L/min and demand regulators rated 0 to 3 L/min, all with CGA C10 connections for small cylinders."),
    h3("Matching the instrument"),
    p("Use the regulator and flow rate the detector maker specifies for your model, and the calibration cup or adapter that goes with it."),
    p("Check the regulator for leaks and damage before each use, and work out your calibration error afterwards with the " + ext("https://zentacalculator.com/engineering/calibration-error/", "calibration error calculator") + "."),
    h2("storage", "Storage, Expiry and Disposal"),
    rows([
        ("Storage", "Keep cylinders in a cool, dry place away from sunlight and heat sources. Storage in vehicles likely shortens shelf life through repeated hot and cold cycles."),
        ("Expiry", "Once a cylinder passes its date, stop using it. The date is part of the supplier's warranty on the concentration."),
        ("Disposal", "Disposable cylinders cannot be refilled. Empty them and make them incapable of refilling before recycling, as the " + ext("https://news.thomasnet.com/fullstory/here-are-the-most-commonly-asked-questions-about-calibration-gas-20049141", "calibration gas FAQ") + " explains."),
        ("Returns", "One supplier sells a valve disabling tool, for use only by people who know how, and takes empty cylinders back for recycling as non hazardous freight."),
    ]),
    p("For the bigger picture on test equipment, see our " + link("/test-calibration", "test and calibration") + " products. These " + ext("https://www.instrumentationblog.in/category/process-instrumentation/calibration/", "calibration tutorials") + " and " + ext("https://www.instrumentationblog.in/category/process-instrumentation/analytical-measurements/", "analytical measurement articles") + " cover the wider practice."),
    h2("faq", "Frequently Asked Questions"),
    faq([
        ("Can I calibrate an LEL sensor with methane if the plant hazard is another gas?", "Often yes, using the correction factor the detector maker gives. Our " + link("/combustible-gas-detector-response-factors", "response factor guide") + " explains how to apply it."),
        ("Is it worth buying the largest cylinder to save money?", "Only if you will use it before it expires. A large cylinder of a reactive gas can outlive its shelf life half full."),
        ("Can refillable cylinders be used for detector gas?", "Some suppliers offer refillable cylinders for all blends, but standard detector cylinders are disposable and must not be refilled."),
        ("Does a certificate of analysis mean the gas is still good?", "It certifies the concentration when the cylinder was filled. The expiry date tells you how long the supplier stands behind that value."),
    ]),
]
