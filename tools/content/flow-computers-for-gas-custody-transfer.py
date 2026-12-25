META = {
    "category": "flow-measurement-guides",
    "title": "Flow Computers for Gas Custody Transfer",
    "keyword": "flow computer",
    "subtitle": "What a gas flow computer calculates, which AGA and API standards it runs, the records API 21.1 asks for, the no flow cutoff rule with worked numbers, and what to check before a meter station is audited",
    "meta_title": "Flow Computers for Gas Custody Transfer Explained",
    "meta_description": "How a flow computer turns DP, pressure and temperature into gas volume at base conditions: AGA 3, AGA 8, API 21.1 records, no flow cutoff and audit checks.",
    "summary": "What a gas flow computer does at a custody transfer meter station: inputs, AGA and API calculations, API 21.1 QTRs and logs, no flow cutoff examples and audit points.",
    "card_title": "Flow Computers for Gas Custody Transfer",
    "author": "SWME Technical Staff",
    "published": "2026-12-25",
    "status": "published",
    "sort_order": 24,
    "thumbnail": "thumbnail.webp",
}

_C = "#1971c2"
_BG = "#eef5fd"
_TX = "#14508a"


def _box(x, y, w, h, title, lines, fill=_BG):
    out = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="{fill}" stroke="{_C}" stroke-width="2"/>'
    out += f'<text x="{x + w/2:.0f}" y="{y + 24}" text-anchor="middle" font-size="14" font-weight="700" fill="{_TX}">{title}</text>'
    for i, ln in enumerate(lines):
        out += f'<text x="{x + w/2:.0f}" y="{y + 46 + i*18}" text-anchor="middle" font-size="12" fill="#212529">{ln}</text>'
    return out


_SVG = (
    arrow_defs(_C)
    # pipe with orifice
    + '<rect x="20" y="300" width="230" height="30" fill="#dee2e6" stroke="#495057"/>'
    + '<line x1="135" y1="296" x2="135" y2="312" stroke="#212529" stroke-width="4"/>'
    + '<line x1="135" y1="318" x2="135" y2="334" stroke="#212529" stroke-width="4"/>'
    + '<text x="135" y="356" text-anchor="middle" font-size="12" fill="#495057">orifice plate in the meter run</text>'
    + _box(20, 180, 230, 92, "Primary device", ["orifice, V cone, pitot or wedge", "creates the differential"])
    + _box(20, 30, 230, 128, "Secondary devices", ["differential pressure", "static pressure", "temperature", "sampled at least once a second"])
    + _box(300, 30, 200, 128, "Gas chromatograph", ["mol % of each component", "or fixed composition", "entered in configuration"], fill="#ffffff")
    + _box(300, 190, 200, 140, "Tertiary device", ["the flow computer", "AGA 3 / API 14.3 flow", "AGA 8 compressibility", "integrates over time"])
    + _box(560, 30, 220, 300, "Records (API 21.1)", ["hourly QTRs", "daily QTRs at contract hour", "configuration log", "event log", "alarm log", "field test reports", "corrected QTRs", "with a reason for", "each correction"], fill="#ffffff")
    + f'<line x1="135" y1="180" x2="135" y2="162" stroke="{_C}" stroke-width="2.5" marker-end="url(#ah)"/>'
    + f'<line x1="250" y1="110" x2="296" y2="236" stroke="{_C}" stroke-width="2.5" marker-end="url(#ah)"/>'
    + f'<line x1="400" y1="158" x2="400" y2="186" stroke="{_C}" stroke-width="2.5" marker-end="url(#ah)"/>'
    + f'<line x1="500" y1="260" x2="556" y2="260" stroke="{_C}" stroke-width="2.5" marker-end="url(#ah)"/>'
    + '<line x1="135" y1="272" x2="135" y2="296" stroke="#868e96" stroke-width="2" stroke-dasharray="4 3"/>'
)

BODY = [
    takeaways([
        "A flow computer takes differential pressure, static pressure and temperature, and gives volume at base conditions, mass or energy.",
        "API 21.1 calls the transmitters secondary devices and the flow computer the tertiary device. Inputs are sampled at least once per second.",
        "Since the 2013 second edition, averages in the quantity transaction record are flow time linear averages.",
        "For DP meters the no flow cutoff is 0.25% of the transmitter span or 0.5 inch of water column, whichever is less.",
    ]),
    p("At a gas custody transfer point the transmitters measure, and the <strong>flow computer</strong> works out the quantity that gets billed. It sits behind the " + link("/orifice-plates", "orifice plate") + " or meter, applies the contract standards and keeps the records that the buyer, the seller and any auditor will check."),

    h2("what", "What Does a Flow Computer Actually Calculate?"),
    p("A flow computer runs algorithms on signals from the meter and from temperature, pressure and density transmitters. It turns them into volumes at base conditions, keeps a running total for each meter and writes hourly, daily, batch or monthly records."),
    svg(_SVG, "API 21.1 measurement chain: primary device, secondary transmitters sampled at least once a second, optional gas chromatograph, flow computer as tertiary device, and the records it keeps.", 370),
    p("Gas composition for density and compressibility comes live from a chromatograph or is typed into the configuration. Fixed inputs include viscosity, ratio of specific heats, pipe diameter and bore. The difference between " + link("/mass-vs-volumetric-flow-measurement", "mass and volumetric flow") + " is why composition matters."),

    h2("standards", "Which Standards Does It Run?"),
    table(["Standard", "Also known as", "Covers"], [
        ["AGA Report 3", "API MPMS 14.3", "Concentric square edged orifice meters"],
        ["AGA Report 8", "API MPMS 14.2", "Gas compressibility; Part 2 is GERG 2008"],
        ["AGA Report 11", "API MPMS 14.9", "Coriolis meters for gas"],
        ["AGA 7", "", "Turbine meters"],
        ["API MPMS 21.1", "AGA 13", "Electronic gas measurement, records and audit trail"],
        ["ISO 5167", "", "Used where AGA and API are not adopted"],
    ]),
    p("Pairings as given in an " + ext("https://asgmt.com/wp-content/uploads/2023/09/2023_Common_Industry_Standards_Related_to_Natural_Gas_Measurement.pdf", "overview of natural gas measurement standards") + " and a measurement software vendor's guide. API 14.3 gives the instantaneous flow rate. API 21.1 integrates it over time to give the total quantity."),
    p("Outside the US, national metrological approval is usually required. Flow computers can be approved to EN 12405 for gas and WELMEC 7.2 for software, approvals described as key in Europe, the Middle East, Asia and Latin America."),

    h2("records", "What Records Does API 21.1 Require?"),
    p("An " + ext("https://asgmt.com/wp-content/uploads/2023/09/2023_EGM_Auditing_Per_API-21_1.pdf", "auditing paper on API 21.1") + " lists the minimum set: quantity transaction records (QTRs), software or firmware identifiers, configuration logs, event logs, field test reports, and corrected QTRs with a reason for each correction."),
    rows([
        ("Hourly QTR", "At most 60 consecutive minutes, and at least 24 per day outside daylight saving changes. It holds the quantity, flow time, average DP, pressure and temperature, and the integral value for DP meters."),
        ("Daily QTR", "Begins and ends at the contract hour."),
        ("Event log", "Each change records the parameter, the old value, the new value, and the date and time."),
        ("Alarm log", "Records when an input or output goes above a high limit or below a low limit."),
    ]),
    p("API 21.1 sets no retention period and leaves it to contracts and regulators. For federal leases in the US, " + ext("https://www.law.cornell.edu/cfr/text/43/3175.104", "43 CFR 3175.104") + " asks for original, unaltered QTRs, with volume and integral value reported to at least 5 decimal places."),

    h2("cutoff", "How Is the No Flow Cutoff Set?"),
    p("The no flow cutoff is the value below which the signal is treated as meter noise. API 21.1 (2013) gives 0 for pulse and serial meters, 0.25% of span for analog meters, and for DP meters 0.25% of the user defined span or 0.5 inch of water column, whichever is less."),
    table(["DP transmitter span", "0.25% of span", "Cutoff to use"], [
        ["100 inH2O", "0.25 inH2O", "0.25 inH2O"],
        ["200 inH2O", "0.5 inH2O", "0.5 inH2O"],
        ["400 inH2O", "1.0 inH2O", "0.5 inH2O"],
    ]),
    p("On wide spans the fixed 0.5 inch limit takes over, so low flow is still counted. Check the " + link("/differential-pressure-transmitters", "DP transmitter") + " span before entering the cutoff, and use the " + ext("https://zentacalculator.com/engineering/orifice-flow/", "orifice flow calculator") + " to see what flow a given DP represents."),

    h2("audit", "What Gets Checked at Commissioning and Audit?"),
    checklist([
        ("DP verification", "At commissioning, check DP in sequence including about 25% of the operating range. Routine checks cover DP at 6 points, static pressure at 3 and temperature at 1."),
        ("Quantity recheck", "Verify quantity recalculations within the first 90 days of flow."),
        ("Primary element", "The computer assumes a clean, undamaged plate. Only inspection proves it, so follow " + link("/orifice-plate-flow-measurement-basics", "orifice plate basics") + " for the inspection points."),
        ("Volume correction factors", "VCFs far from 1.0 may point to widely varying flow, corrupted data or mismatched parameters."),
        ("Event log review", "The event log is there to show the configuration has not been changed or tampered with, so read it alongside the QTRs."),
    ]),
    p("Auditors recreate quantities from the original data, correct for parameters and contract terms, adjust for out of tolerance equipment and estimate missing data, where check meters give the best basis. The " + ext("https://zentacalculator.com/engineering/gas-flow-correction/", "gas flow correction calculator") + " is handy for a quick sanity check of actual against base volume."),

    h2("faq", "Frequently Asked Questions"),
    faq([
        ("How fast does a flow computer calculate?", "One example, ABB's microFLOG5, scans inputs and performs all calculations once per second, and by default stores 40 days of hourly and 50 days of daily data."),
        ("Can one flow computer handle several meter runs?", "Many can. The same ABB unit handles up to eight DP runs per RS 485 port using Modbus multivariable sensors. Our " + link("/flow-transmitters", "flow transmitters") + " page lists suitable inputs."),
        ("How does it connect to SCADA?", "Flow computers expose data through an electronic interface, with Modbus TCP on some models. This " + ext("https://zentaengineering.com/automation-robotics/scada-system-architecture/", "SCADA system architecture") + " overview shows where it fits."),
        ("Why does my station total differ from the meter display?", "See " + link("/blog/flow-meter-incorrect-readings-causes-fixes", "flow meter incorrect readings") + " for common causes and fixes, and our " + link("/flow", "flow measurement range") + " for replacement instruments."),
    ]),
]
