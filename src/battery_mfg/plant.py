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
from battery_mfg.nfpp import nfpp_coat_bill_kg_per_started_kwh, nfpp_modeled_cell_bill_kg_per_kwh
from battery_mfg.recipe import cell_bill_kg_per_started_kwh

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


# Voß et al., EES 2025, SI Tables S31, S32, S27, S5, and S7.
# LFP-C and NFPP-C factors are kilograms of precursor per kilogram of
# carbon-coated powder. Table S32 prints 0.91 kg of FePO4 output, but the
# SI says the inputs are the stoichiometric amounts of equation S25, and
# 1.00 kg FeSO4, 0.65 kg H3PO4, and 0.11 kg H2O2 are the amounts for 1 kg
# FePO4. Those inputs are therefore read per kilogram of FePO4. Pitch
# hard-carbon yield is 65%. Synthetic graphite uses 1.179 kg green coke
# per kg graphite. The SI omitted the pitch coat, so none is added.
LFP_PRECURSOR_PER_KG = {
    "FePO4": 0.91,
    "Li2CO3": 0.22,
    "glucose_lfp": 0.13,
}
FEPO4_PRECURSOR_PER_KG = {
    "FeSO4": 1.00,
    "H3PO4_fepo4": 0.65,
    "H2O2": 0.11,
    "NaOH": 0.27,
}
NFPP_PRECURSOR_PER_KG = {
    "FePO4": 0.690,
    "Na2CO3": 0.323,
    "H3PO4": 0.149,
    "glucose_nfpp": 0.125,
}
PITCH_HC_YIELD = 0.65
GREEN_COKE_PER_KG_GRAPHITE = 1.179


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


def graphite_precursor_purchase(started_gwh: float = 10.0) -> list[dict[str, float | str]]:
    """Green-coke buy for synthetic graphite, net of recoat. Pitch coat is not in the EES factor."""
    if started_gwh <= 0:
        raise ValueError("started_gwh must be positive")
    _net_cathode, net_anode, good_kwh = _net_powder_kg(started_gwh, "lfp")
    return [_row("green_coke", net_anode * GREEN_COKE_PER_KG_GRAPHITE, 0.0, good_kwh)]


def lfp_cell_material_purchase(started_gwh: float = 10.0) -> list[dict[str, float | str]]:
    """Planning cell-material buy for a 10 GWh LFP start.

    Cathode and anode powders are net of the 80% recoat credit. Binders,
    foils, separator, electrolyte, and the geometric can shell are bought
    for every started kilowatt-hour. Tab and wrap masses stay off the buy.
    """
    if started_gwh <= 0:
        raise ValueError("started_gwh must be positive")
    started_kwh = started_gwh * 1_000_000.0
    bill = cell_bill_kg_per_started_kwh()
    net_cathode, net_anode, good_kwh = _net_powder_kg(started_gwh, "lfp")
    rows = [
        _row("LFP", net_cathode, 0.0, good_kwh),
        _row("graphite", net_anode, 0.0, good_kwh),
        _row("carbon_black", started_kwh * bill["cathode_carbon_black_kg"], 0.0, good_kwh),
        _row("PVDF", started_kwh * bill["pvdf_kg"], 0.0, good_kwh),
        _row("CMC", started_kwh * bill["cmc_kg"], 0.0, good_kwh),
        _row("SBR", started_kwh * bill["sbr_kg"], 0.0, good_kwh),
        _row("aluminum_foil", started_kwh * bill["aluminum_foil_kg"], 0.0, good_kwh),
        _row("copper_foil", started_kwh * bill["copper_foil_kg"], 0.0, good_kwh),
        _row("separator", started_kwh * bill["separator_kg"], 0.0, good_kwh),
        _row("electrolyte", started_kwh * bill["electrolyte_kg"], 0.0, good_kwh),
        _row("VC", started_kwh * bill["electrolyte_kg"] * 0.02, 0.0, good_kwh),
        _row("can_shell", started_kwh * bill["can_shell_kg"], 0.0, good_kwh),
    ]
    return rows


def nfpp_cell_material_purchase(started_gwh: float = 10.0) -> list[dict[str, float | str]]:
    """Planning coat buy plus the EES modeled inactive masses for NFPP.

    Coat powders are net of recoat. Modeled foil, separator, electrolyte,
    and housing stay on the EES bill and are not mixed into the LFP buy.
    """
    if started_gwh <= 0:
        raise ValueError("started_gwh must be positive")
    started_kwh = started_gwh * 1_000_000.0
    coat = nfpp_coat_bill_kg_per_started_kwh()
    modeled = nfpp_modeled_cell_bill_kg_per_kwh()
    net_cathode, net_anode, good_kwh = _net_powder_kg(started_gwh, "nfpp")
    return [
        _row("NFPP", net_cathode, 0.0, good_kwh),
        _row("hard_carbon", net_anode, 0.0, good_kwh),
        _row("carbon_black", started_kwh * coat["cathode_carbon_black_kg"], 0.0, good_kwh),
        _row("CNT", started_kwh * coat["cnt_kg"], 0.0, good_kwh),
        _row("PVDF", started_kwh * coat["pvdf_kg"], 0.0, good_kwh),
        _row("CMC", started_kwh * coat["cmc_kg"], 0.0, good_kwh),
        _row("SBR", started_kwh * coat["sbr_kg"], 0.0, good_kwh),
        _row("modeled_aluminum_foil", started_kwh * (modeled["cathode_aluminum_foil_kg"] + modeled["anode_aluminum_foil_kg"]), 0.0, good_kwh),
        _row("modeled_separator", started_kwh * modeled["separator_kg"], 0.0, good_kwh),
        _row("modeled_electrolyte", started_kwh * modeled["electrolyte_kg"], 0.0, good_kwh),
        _row("modeled_housing", started_kwh * modeled["housing_kg"], 0.0, good_kwh),
    ]


def _row(name: str, gross_kg: float, recovered_kg: float, good_kwh: float) -> dict[str, float | str]:
    net_kg = gross_kg - recovered_kg
    return {
        "material": name,
        "gross_tonnes": gross_kg / 1000.0,
        "recovered_tonnes": recovered_kg / 1000.0,
        "net_tonnes": net_kg / 1000.0,
        "net_kg_per_good_kwh": net_kg / good_kwh,
    }
