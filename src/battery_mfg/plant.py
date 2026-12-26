"""What a 10 GWh LFP start has to buy.

Started kilowatt-hours are coated, stacked, and formed. Good kilowatt-hours
are what the line can ship at the planning yield. Recoat scrap returns 80%
of its cathode and anode powder to the slurry tank. Black mass and lost
scrap are bought and not returned this week.

Element masses per started kilowatt-hour come from the electrode balance.
"""

from __future__ import annotations

from battery_mfg.balance import DESIGNS, electrode_masses_kg_per_kwh, element_kg_per_kwh
from battery_mfg.line import RECOAT_ACTIVE_RECOVERY, baseline_steps, rollup_totals, scrap_rollup

CATHODE_ELEMENTS = ("Li", "Fe", "P")
NFPP_CATHODE_ELEMENTS = ("Na", "Fe", "P")


def annual_purchase(started_gwh: float = 10.0) -> list[dict[str, float | str]]:
    if started_gwh <= 0:
        raise ValueError("started_gwh must be positive")
    started_kwh = started_gwh * 1_000_000.0
    design = DESIGNS["lfp"]
    cathode_kg, anode_kg = electrode_masses_kg_per_kwh(design)
    elements = element_kg_per_kwh(design)
    totals = rollup_totals(scrap_rollup(started_kwh, baseline_steps()))
    recoat_kwh = totals["recoat"]
    recovered_cathode_kg = recoat_kwh * cathode_kg * RECOAT_ACTIVE_RECOVERY
    recovered_anode_kg = recoat_kwh * anode_kg * RECOAT_ACTIVE_RECOVERY
    good_kwh = float(totals["good_kwh"])

    rows: list[dict[str, float | str]] = []
    for name in CATHODE_ELEMENTS:
        gross_kg = started_kwh * elements[name]
        recovered_kg = recovered_cathode_kg * (elements[name] / cathode_kg)
        rows.append(_row(name, gross_kg, recovered_kg, good_kwh))
    gross_carbon = started_kwh * anode_kg
    rows.append(_row("anode_carbon", gross_carbon, recovered_anode_kg, good_kwh))
    rows.append(_row("Ni", 0.0, 0.0, good_kwh))
    rows.append(_row("Co", 0.0, 0.0, good_kwh))
    rows.append(_row("rare_earth", 0.0, 0.0, good_kwh))
    return rows


def nfpp_annual_purchase(started_gwh: float = 10.0) -> list[dict[str, float | str]]:
    """Same 90% planning yield and 80% recoat credit, on the NFPP balance."""
    if started_gwh <= 0:
        raise ValueError("started_gwh must be positive")
    started_kwh = started_gwh * 1_000_000.0
    design = DESIGNS["nfpp"]
    cathode_kg, anode_kg = electrode_masses_kg_per_kwh(design)
    elements = element_kg_per_kwh(design)
    totals = rollup_totals(scrap_rollup(started_kwh, baseline_steps()))
    recoat_kwh = totals["recoat"]
    recovered_cathode_kg = recoat_kwh * cathode_kg * RECOAT_ACTIVE_RECOVERY
    recovered_anode_kg = recoat_kwh * anode_kg * RECOAT_ACTIVE_RECOVERY
    good_kwh = float(totals["good_kwh"])

    rows: list[dict[str, float | str]] = []
    for name in NFPP_CATHODE_ELEMENTS:
        gross_kg = started_kwh * elements[name]
        recovered_kg = recovered_cathode_kg * (elements[name] / cathode_kg)
        rows.append(_row(name, gross_kg, recovered_kg, good_kwh))
    gross_carbon = started_kwh * anode_kg
    rows.append(_row("anode_carbon", gross_carbon, recovered_anode_kg, good_kwh))
    rows.append(_row("Li", 0.0, 0.0, good_kwh))
    rows.append(_row("Ni", 0.0, 0.0, good_kwh))
    rows.append(_row("Co", 0.0, 0.0, good_kwh))
    rows.append(_row("rare_earth", 0.0, 0.0, good_kwh))
    return rows


# Voß et al., EES 2025, SI Tables S31, S32, and S27. Masses are kilograms
# of precursor per kilogram of carbon-coated powder, modeled
# stoichiometrically. Pitch hard-carbon yield is 65% from the same SI.
LFP_PRECURSOR_PER_KG = {
    "FePO4": 0.91,
    "Li2CO3": 0.22,
    "glucose_lfp": 0.13,
}
FEPO4_PRECURSOR_PER_KG = {
    "FeSO4": 1.00,
    "H3PO4_fepo4": 0.65,
    "H2O2": 0.11,
}
NFPP_PRECURSOR_PER_KG = {
    "FePO4": 0.690,
    "Na2CO3": 0.323,
    "H3PO4": 0.149,
    "glucose_nfpp": 0.125,
}
PITCH_HC_YIELD = 0.65


def _net_powder_kg(started_gwh: float, design_key: str) -> tuple[float, float, float]:
    started_kwh = started_gwh * 1_000_000.0
    design = DESIGNS[design_key]
    cathode_kg, anode_kg = electrode_masses_kg_per_kwh(design)
    totals = rollup_totals(scrap_rollup(started_kwh, baseline_steps()))
    recoat_kwh = totals["recoat"]
    net_cathode = started_kwh * cathode_kg - recoat_kwh * cathode_kg * RECOAT_ACTIVE_RECOVERY
    net_anode = started_kwh * anode_kg - recoat_kwh * anode_kg * RECOAT_ACTIVE_RECOVERY
    return net_cathode, net_anode, float(totals["good_kwh"])


def lfp_precursor_purchase(started_gwh: float = 10.0) -> list[dict[str, float | str]]:
    """Planning precursor buy for the LFP cathode plant, net of recoat."""
    if started_gwh <= 0:
        raise ValueError("started_gwh must be positive")
    net_cathode, _net_anode, good_kwh = _net_powder_kg(started_gwh, "lfp")
    rows = []
    fepo4_kg = net_cathode * LFP_PRECURSOR_PER_KG["FePO4"]
    rows.append(_row("FePO4", net_cathode * LFP_PRECURSOR_PER_KG["FePO4"], 0.0, good_kwh))
    rows.append(_row("Li2CO3", net_cathode * LFP_PRECURSOR_PER_KG["Li2CO3"], 0.0, good_kwh))
    rows.append(_row("glucose", net_cathode * LFP_PRECURSOR_PER_KG["glucose_lfp"], 0.0, good_kwh))
    for name, factor in FEPO4_PRECURSOR_PER_KG.items():
        rows.append(_row(name, fepo4_kg * factor, 0.0, good_kwh))
    return rows


def nfpp_precursor_purchase(started_gwh: float = 10.0) -> list[dict[str, float | str]]:
    """Planning precursor buy for NFPP powder and pitch hard carbon."""
    if started_gwh <= 0:
        raise ValueError("started_gwh must be positive")
    net_cathode, net_anode, good_kwh = _net_powder_kg(started_gwh, "nfpp")
    rows = []
    fepo4_kg = net_cathode * NFPP_PRECURSOR_PER_KG["FePO4"]
    rows.append(_row("FePO4", fepo4_kg, 0.0, good_kwh))
    rows.append(_row("Na2CO3", net_cathode * NFPP_PRECURSOR_PER_KG["Na2CO3"], 0.0, good_kwh))
    rows.append(_row("H3PO4", net_cathode * NFPP_PRECURSOR_PER_KG["H3PO4"], 0.0, good_kwh))
    rows.append(_row("glucose", net_cathode * NFPP_PRECURSOR_PER_KG["glucose_nfpp"], 0.0, good_kwh))
    rows.append(_row("pitch", net_anode / PITCH_HC_YIELD, 0.0, good_kwh))
    for name, factor in FEPO4_PRECURSOR_PER_KG.items():
        rows.append(_row(name, fepo4_kg * factor, 0.0, good_kwh))
    return rows


def _row(name: str, gross_kg: float, recovered_kg: float, good_kwh: float) -> dict[str, float | str]:
    net_kg = gross_kg - recovered_kg
    return {
        "material": name,
        "gross_tonnes": gross_kg / 1000.0,
        "recovered_tonnes": recovered_kg / 1000.0,
        "net_tonnes": net_kg / 1000.0,
        "net_kg_per_good_kwh": net_kg / good_kwh,
    }
