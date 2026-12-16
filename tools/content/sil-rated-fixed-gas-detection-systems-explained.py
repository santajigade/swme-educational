META = {
    "category": "gas-detection-guides",
    "title": "SIL Rated Fixed Gas Detection Systems Explained",
    "keyword": "SIL rated gas detection",
    "subtitle": "What a SIL 2 claim on a gas detector means, how PFDavg is added up across detector, logic solver and final element, real safety data from three detectors, a worked loop and what proof testing involves",
    "meta_title": "SIL Rated Fixed Gas Detection Systems Explained",
    "meta_description": "SIL rated gas detection explained: EN 50402, PFDavg bands, SFF and HFT, real detector safety data, a worked SIL 2 loop calculation and proof test steps.",
    "summary": "What SIL means for a fixed gas detection system, how the loop PFDavg is built from detector, logic and final element, safety data from real detectors, a worked example and proof testing.",
    "card_title": "SIL Rated Gas Detection Explained",
    "author": "SWME Technical Staff",
    "published": "2026-12-16",
    "status": "published",
    "sort_order": 21,
    "thumbnail": "thumbnail.webp",
}

_C = "#2b8a3e"
_TX = "#1f6a2f"

# Worked example values (Draeger brochure data, TP = 8760 h), PFD = 0.5 x lambda_DU x TP
_SE = 0.5 * 3.57e-7 * 8760
_LS = 0.5 * 5.10e-8 * 8760
_FE = 0.5 * 1.20e-6 * 8760
_SUM = _SE + _LS + _FE


def _blk(x, title, sub1, sub2):
    return (f'<rect x="{x}" y="50" width="200" height="96" rx="10" fill="#ecf8ee" stroke="{_C}" stroke-width="2"/>'
            f'<text x="{x + 100}" y="78" text-anchor="middle" font-size="14" font-weight="700" fill="{_TX}">{title}</text>'
            f'<text x="{x + 100}" y="102" text-anchor="middle" font-size="12" fill="#495057">{sub1}</text>'
            f'<text x="{x + 100}" y="124" text-anchor="middle" font-size="12" fill="#495057">{sub2}</text>')


def _bx(v):
    return 60 + v / 0.012 * 680


_SVG = (
    '<defs><marker id="ga" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto">'
    f'<path d="M0,0 L10,5 L0,10 z" fill="{_C}"/></marker></defs>'
    + _blk(30, "Sensing element", "Gas transmitter", f"PFD {_SE:.5f}")
    + _blk(300, "Logic solver", "Input module and logic", f"PFD {_LS:.5f}")
    + _blk(570, "Final element", "Solenoid valve", f"PFD {_FE:.5f}")
    + f'<line x1="232" y1="98" x2="296" y2="98" stroke="{_C}" stroke-width="2.5" marker-end="url(#ga)"/>'
    f'<line x1="502" y1="98" x2="566" y2="98" stroke="{_C}" stroke-width="2.5" marker-end="url(#ga)"/>'
    f'<text x="400" y="190" text-anchor="middle" font-size="14" font-weight="700" fill="{_TX}">Loop PFDavg = sum of the three, proof tested once a year</text>'
    f'<rect x="{_bx(0):.0f}" y="210" width="{_bx(_SE) - _bx(0):.0f}" height="34" fill="#8ce99a"/>'
    f'<rect x="{_bx(_SE):.0f}" y="210" width="{_bx(_SE + _LS) - _bx(_SE):.0f}" height="34" fill="#38d9a9"/>'
    f'<rect x="{_bx(_SE + _LS):.0f}" y="210" width="{_bx(_SUM) - _bx(_SE + _LS):.0f}" height="34" fill="#ffc078"/>'
    f'<rect x="60" y="210" width="680" height="34" fill="none" stroke="#adb5bd"/>'
    f'<line x1="{_bx(0.01):.0f}" y1="200" x2="{_bx(0.01):.0f}" y2="262" stroke="#c92a2a" stroke-width="2.5"/>'
    f'<text x="{_bx(0.01):.0f}" y="280" text-anchor="middle" font-size="12" font-weight="700" fill="#c92a2a">0.01 SIL 2 limit</text>'
    f'<text x="{_bx(_SUM):.0f}" y="280" text-anchor="middle" font-size="12" font-weight="700" fill="#212529">{_SUM:.4f}</text>'
    '<text x="60" y="280" font-size="12" fill="#495057">0</text>'
    '<text x="400" y="315" text-anchor="middle" font-size="12" fill="#495057">The final element takes about three quarters of the budget; the detector about a fifth</text>'
)

BODY = [
    takeaways([
        "SIL belongs to a safety function, not to a box. A gas detector can be SIL 2 capable, but the loop of detector, logic solver and final element is what reaches SIL 2 or not.",
        "In low demand mode SIL 2 means an average probability of failure on demand below 0.01, with PFDavg = 0.5 × λDU × proof test interval for each part.",
        "Published data puts single gas detectors at a PFDavg of roughly 0.0002 to 0.0023 with annual proof tests, so the valve or other final element usually dominates.",
        "Proof testing is the only way to find dangerous failures the detector cannot see itself, and one manufacturer limits the interval to one year.",
    ]),
    p("<strong>SIL rated gas detection</strong> is easy to misread as a property of the detector alone. If you are choosing " + link("/gas-detectors", "gas detectors") + " for a safety function, the SIL certificate and safety manual matter as much as the sensor."),
    h2("scope", "What SIL Rated Gas Detection Covers"),
    p("EN 50402 is the product standard for the functional safety of fixed gas detection systems for flammable gas, toxic gas and oxygen. BSI describes it as based on EN 61508 with added requirements from EN ISO 13849 part 1; the current edition is EN 50402:2017."),
    p("The standard does not say which SIL an application needs, and it leaves out installation, maintenance and sensor positioning, according to the " + ext("https://knowledge.bsigroup.com/products/electrical-apparatus-for-the-detection-and-measurement-of-combustible-or-toxic-gases-or-vapours-or-of-oxygen-requirements-on-the-functional-safety-of-fixed-gas-detection-systems", "BSI listing for EN 50402") + ". Those still come from the hazard study and from guides such as our " + link("/gas-detector-placement-guide", "gas detector placement guide") + "."),
    h3("SIL bands in low demand mode"),
    table(["SIL", "PFDavg", "Roughly one failure in"],
          [["1", "0.01 to 0.1", "10 to 100 demands"],
           ["2", "0.001 to 0.01", "100 to 1,000 demands"],
           ["3", "0.0001 to 0.001", "1,000 to 10,000 demands"],
           ["4", "0.00001 to 0.0001", "10,000 to 100,000 demands"]]),
    p("Bands as given in Dräger's functional safety brochure under IEC 61508 and 61511. The " + ext("https://zentacalculator.com/engineering/pfd-avg/", "PFDavg calculator") + " works out the figure for one device from its λDU and test interval."),
    h2("hardware", "Fault Tolerance and Safe Failure Fraction"),
    p("Besides the PFDavg sum, each subsystem in SIL rated gas detection must meet an architecture rule. Hardware fault tolerance (HFT) is 0 for a single 1oo1 channel, 1 for 1oo2 or 2oo3, and 2 for 1oo3."),
    rows([
        ("Safe failure fraction", "SFF = (λS + λDD) ÷ (λS + λD), the share of failures that are safe or detected. The " + ext("https://zentacalculator.com/engineering/safe-failure-fraction/", "safe failure fraction calculator") + " does the sum from FMEDA rates."),
        ("SIL 2 at HFT 0", "A complex (type B) device such as a smart gas transmitter needs SFF above 90%. A simple type A device needs above 60%."),
        ("Redundancy", "With two detectors in 1oo2, common cause failures are usually allowed for as a β factor of 1 to 10% of λDU."),
    ]),
    p("Every detector in the table below is a type B device, so a single transmitter claiming SIL 2 must show an SFF above 90%. The same rules apply to pressure trips, as in the " + link("/blog/ue-one-series-safety-transmitter-uae", "One Series safety transmitter") + "."),
    h2("data", "Safety Data From Three Detectors"),
    table(["Detector", "Type", "SFF", "PFDavg (1 year test)", "Claim"],
          [["Dräger Polytron 7000", "Electrochemical, toxic and O2", "90%", "0.00156", "Brochure data"],
           ["Dräger PIR 7000", "Infrared, flammable", "94%", "0.000204", "SIL 2 capable (TÜV)"],
           ["Dräger Polytron Pulsar 7000", "Open path infrared", "96.79%", "0.000834", "SIL 2, systematic capability SIL 3"],
           ["Crowcon IRmax", "Infrared, hydrocarbon", "95.11%", "0.0023", "SIL 2, low and high demand"]]),
    p("Pulsar figures come from its " + ext("https://www.draeger.com/Content/Documents/Products/pulsar-ifu-9033709-en.pdf", "safety manual") + ", which also gives 0.000975 at a 2 year and 0.0014 at a 5 year test interval and a 12 year useful life. Sira spent six months assessing the IRmax against IEC 61508 and EN 50402, as reported in this " + ext("https://www.offshore-technology.com/contractors/data/bp-1bn-aker-bp-share-sale/pressreleases/presscrowcons-irmax-infrared-hydrocarbon-gas-detector-certified-to-sil-2/", "IRmax certification release") + "."),
    p("For how these sensors work, see " + link("/infrared-gas-detector-working-principle", "infrared gas detectors") + " and " + link("/open-path-gas-detection-explained", "open path gas detection") + "."),
    h2("example", "A Worked SIL 2 Loop"),
    svg(_SVG, "Worked SIL 2 loop: Polytron 7000 transmitter, input module and logic, and a solenoid valve, each with PFD = 0.5 × λDU × 8760 h. The sum stays under the 0.01 limit for SIL 2.", 330),
    p(f"Dräger's brochure builds one loop from a Polytron 7000 (λDU 3.57 × 10⁻⁷ per hour), a 4 to 20 mA logic module (5.10 × 10⁻⁸) and a solenoid valve (1.20 × 10⁻⁶), all proof tested every 8,760 hours. Using 0.5 × λDU × TP gives {_SE:.5f}, {_LS:.5f} and {_FE:.5f}."),
    p(f"The sum is {_SUM:.4f}, under 0.01, so the loop meets SIL 2. The brochure prints 0.0052 for the valve; the formula gives {_FE:.4f}, which does not change the result."),
    h3("What if the test interval doubles?"),
    p(f"Every term scales with TP. Testing every two years doubles the sum to about {2 * _SUM:.3f}, above 0.01, and the same hardware falls to SIL 1. Since the valve takes about three quarters of the budget, a better final element buys more margin than a better detector."),
    h2("testing", "Proof Testing and the Safety Manual"),
    p("The Pulsar manual says proof testing is the only way to find dangerous failures that are not revealed by diagnostics, that the whole safety function must be tested, and that the interval must not exceed one year. Its steps run in this order:"),
    checklist([
        ("Isolate", "Disable extinguishing systems and other devices the loop would trip."),
        ("Inspect", "Check accessories, then clean and dry the lenses."),
        ("Align", "Check and correct the alignment of transmitter and receiver."),
        ("Zero", "Confirm the beam path is free of gas and the system shows the expected value, then zero."),
        ("Prove the fault signal", "Block the beam, or send a command that sets the fault current, and confirm the system sees it."),
        ("Prove the alarms", "Apply test gas or test filters to reach each alarm threshold and confirm the trip."),
        ("Restore", "Return everything to normal operation."),
    ]),
    p("Dräger says a SIL declaration should give the data for designing the loop, the conditions for reaching the SIL, maintenance and wear parts, and the proof test method. Routine checks between proof tests are covered in " + link("/bump-test-vs-calibration-gas-detectors", "bump test vs calibration") + "; the " + ext("https://www.instrumentationblog.in/fire-and-gas-system-process-plants/", "fire and gas system overview") + " shows where the detectors sit in the wider system."),
    h2("faq", "Frequently Asked Questions"),
    faq([
        ("What does the detector output when it finds a fault?", "Detected failures drive the current outside the normal band. The IRmax signals them below 3.6 mA or above 21 mA, and the Pulsar's safe state is 3.6 mA or less, with 1.0 mA for a fault and 2.0 mA for a blocked beam."),
        ("Can I use HART on a SIL loop?", "For configuration, yes, but the Pulsar safety manual bans HART multidrop in a safety system and adds a SIL lock with separate operator, calibration and parameter access levels."),
        ("Is there a standard for lower SIL detectors?", "EN 50402 notes that EN 50271 may be used for fixed apparatus up to SIL 1 and for portable apparatus."),
        ("How long can a SIL rated detector stay in service?", "The Pulsar safety manual gives a maximum useful life of 12 years, citing IEC 61508 part 2, which puts the range at 8 to 12 years for such electronics. After that the failure rates in the certificate no longer hold."),
    ]),
]
