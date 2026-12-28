"""Planning energy, utilities, and carbon footprint for both lines.

Feedstock utilities and carbon factors come from Voß et al., EES 2025,
doi:10.1039/d5ee00415b, and its SI Tables S5, S7, S27, S31, and S32.
Cell-production energy is the Degen and Schütte 2022 inventory,
doi:10.1016/j.jclepro.2021.129798, as tabulated in doi:10.1111/jiec.13386.
That inventory was built for a cylindrical NMC622 cell, so it is a
reference for this line and not a measurement of it.
"""

from __future__ import annotations

from battery_mfg.fluids import solvent_demand
from battery_mfg.plant import (
    LFP_PRECURSOR_PER_KG,
    NFPP_PRECURSOR_PER_KG,
    PITCH_HC_YIELD,
    _net_powder_kg,
    lfp_cell_material_purchase,
    nfpp_cell_material_purchase,
)

MJ_PER_KWH = 3.6

# Per kilogram of product: electricity kWh, gas MJ, water kg, nitrogen kg,
# direct CO2 kg, surplus incinerator heat MJ.
FEEDSTOCK_UTILITIES = {
    "FePO4": {"electricity_kwh": 0.972, "gas_mj": 8.10, "water_kg": 50.0, "nitrogen_kg": 0.0, "direct_co2_kg": 0.0, "surplus_heat_mj": 0.0},
    "LFP": {"electricity_kwh": 0.496, "gas_mj": 18.72, "water_kg": 3.05, "nitrogen_kg": 0.21, "direct_co2_kg": 0.17, "surplus_heat_mj": 0.0},
    "NFPP": {"electricity_kwh": 0.496, "gas_mj": 18.72, "water_kg": 3.05, "nitrogen_kg": 0.217, "direct_co2_kg": 0.17, "surplus_heat_mj": 0.0},
    "graphite": {"electricity_kwh": 16.0, "gas_mj": 2.0, "water_kg": 0.0, "nitrogen_kg": 0.0, "direct_co2_kg": 0.190 + 0.725, "surplus_heat_mj": 2.9},
    "hard_carbon": {"electricity_kwh": 0.0, "gas_mj": 0.0, "water_kg": 0.0, "nitrogen_kg": 0.0, "direct_co2_kg": 1.702, "surplus_heat_mj": 11.7},
}

# Degen and Schütte 2022: (step, electricity kWh, gas kWh) per kWh of cell.
CELL_ENERGY = (
    ("mixing", 0.13, 0.00),
    ("coating and drying", 0.92, 10.10),
    ("calendering", 0.53, 0.00),
    ("slitting", 0.16, 0.00),
    ("vacuum drying", 0.04, 1.57),
    ("winding, read as stacking", 0.25, 0.00),
    ("assembling", 1.59, 0.00),
    ("washing", 1.98, 0.00),
    ("formation", 9.92, 0.25),
    ("aging", 0.00, 0.40),
    ("testing", 0.99, 0.00),
    ("handling", 1.98, 0.00),
    ("dry rooms", 1.62, 9.06),
)

# EES 2025 cradle-to-gate cell footprints, kg CO2-eq per kWh.
EES_CELL_FOOTPRINT = {
    "LFP | synthetic graphite": 76.1,
    "LFP | 75:25 synthetic:natural graphite": 71.2,
    "LFP | natural graphite": 56.5,
    "NFPP | hard carbon": 73.4,
}

# kg CO2-eq per kg, EES 2025 and SI.
MATERIAL_FOOTPRINT = {
    "LFP": 7.6,
    "NFPP": 5.8,
    "graphite": 25.1,
    "hard_carbon": 3.2,
    "PVDF": 61.1,
    "SBR": 2.5,
    "CMC": 4.8,
    "separator": 5.06,
    "aluminum": 13.8,
    "NMP": 6.7,
}

# EES 2025 grid and gas factors, ecoinvent 3.9.1.
GRIDS = {
    "China": {"electricity_kg_per_kwh": 0.954, "gas_kg_per_mj": 0.0785},
    "Germany": {"electricity_kg_per_kwh": 0.471, "gas_kg_per_mj": 0.0552},
}


def feedstock_utilities(design_key: str, started_gwh: float = 10.0) -> list[dict[str, float | str]]:
    if started_gwh <= 0:
        raise ValueError("started_gwh must be positive")
    cathode, anode, good_kwh = _net_powder_kg(started_gwh, design_key)
    if design_key == "lfp":
        products = (("FePO4", cathode * LFP_PRECURSOR_PER_KG["FePO4"]), ("LFP", cathode), ("graphite", anode))
    elif design_key == "nfpp":
        products = (("FePO4", cathode * NFPP_PRECURSOR_PER_KG["FePO4"]), ("NFPP", cathode), ("hard_carbon", anode))
    else:
        raise KeyError(design_key)
    rows = []
    for name, kg in products:
        u = FEEDSTOCK_UTILITIES[name]
        rows.append(
            {
                "line": design_key.upper(),
                "product": name,
                "product_tonnes": kg / 1000.0,
                "electricity_gwh": kg * u["electricity_kwh"] / 1e6,
                "gas_gwh": kg * u["gas_mj"] / MJ_PER_KWH / 1e6,
                "water_tonnes": kg * u["water_kg"] / 1000.0,
                "nitrogen_tonnes": kg * u["nitrogen_kg"] / 1000.0,
                "direct_co2_tonnes": kg * u["direct_co2_kg"] / 1000.0,
                "surplus_heat_gwh": kg * u["surplus_heat_mj"] / MJ_PER_KWH / 1e6,
                "electricity_kwh_per_good_kwh": kg * u["electricity_kwh"] / good_kwh,
            }
        )
    return rows


def cell_energy(started_gwh: float = 10.0) -> list[dict[str, float | str]]:
    if started_gwh <= 0:
        raise ValueError("started_gwh must be positive")
    return [
        {
            "step": step,
            "electricity_kwh_per_kwh": elec,
            "gas_kwh_per_kwh": gas,
            "electricity_gwh": elec * started_gwh,
            "gas_gwh": gas * started_gwh,
        }
        for step, elec, gas in CELL_ENERGY
    ]


def energy_totals(design_key: str, started_gwh: float = 10.0) -> dict[str, float]:
    feed = feedstock_utilities(design_key, started_gwh)
    cell = cell_energy(started_gwh)
    feed_e = sum(float(r["electricity_gwh"]) for r in feed)
    feed_g = sum(float(r["gas_gwh"]) for r in feed)
    cell_e = sum(float(r["electricity_gwh"]) for r in cell)
    cell_g = sum(float(r["gas_gwh"]) for r in cell)
    return {
        "feedstock_electricity_gwh": feed_e,
        "feedstock_gas_gwh": feed_g,
        "cell_electricity_gwh": cell_e,
        "cell_gas_gwh": cell_g,
        "electricity_gwh": feed_e + cell_e,
        "gas_gwh": feed_g + cell_g,
        "surplus_heat_gwh": sum(float(r["surplus_heat_gwh"]) for r in feed),
    }


def carbon_rows(design_key: str, started_gwh: float = 10.0) -> list[dict[str, float | str]]:
    """Partial material footprint plus energy footprint on two grids.

    Materials without a published factor in EES 2025 are left out, so the
    material rows are a partial sum. The EES whole-cell figure is listed
    separately and is not added to them. Feedstock energy is already inside
    the active-material factors, so those rows overlap the material rows.
    """
    if started_gwh <= 0:
        raise ValueError("started_gwh must be positive")
    _c, _a, good_kwh = _net_powder_kg(started_gwh, design_key)
    if design_key == "lfp":
        buy = {r["material"]: float(r["net_tonnes"]) for r in lfp_cell_material_purchase(started_gwh)}
        masses = {
            "LFP": buy["LFP"],
            "graphite": buy["graphite"],
            "PVDF": buy["PVDF"],
            "SBR": buy["SBR"],
            "CMC": buy["CMC"],
            "separator": buy["separator"],
            "aluminum": buy["aluminum_foil"] + buy["can_shell"],
        }
        reference = ("LFP | synthetic graphite", "LFP | natural graphite")
    elif design_key == "nfpp":
        buy = {r["material"]: float(r["net_tonnes"]) for r in nfpp_cell_material_purchase(started_gwh)}
        masses = {
            "NFPP": buy["NFPP"],
            "hard_carbon": buy["hard_carbon"],
            "PVDF": buy["PVDF"],
            "SBR": buy["SBR"],
            "CMC": buy["CMC"],
            "separator": buy["modeled_separator"],
            "aluminum": buy["modeled_aluminum_foil"] + buy["modeled_housing"],
        }
        reference = ("NFPP | hard carbon",)
    else:
        raise KeyError(design_key)
    line = design_key.upper()
    masses["NMP"] = next(float(r["makeup_tonnes"]) for r in solvent_demand(started_gwh) if r["line"] == line and r["solvent"] == "NMP")
    rows: list[dict[str, float | str]] = []

    def add(kind: str, item: str, tonnes: float) -> None:
        rows.append({"line": line, "kind": kind, "item": item, "t_co2e": tonnes, "kg_co2e_per_good_kwh": tonnes * 1000.0 / good_kwh})

    for name, tonnes in masses.items():
        add("material", name, tonnes * MATERIAL_FOOTPRINT[name])
    totals = energy_totals(design_key, started_gwh)
    for grid, factor in GRIDS.items():
        for stage in ("cell", "feedstock"):
            elec = totals[f"{stage}_electricity_gwh"] * 1e6 * factor["electricity_kg_per_kwh"] / 1000.0
            gas = totals[f"{stage}_gas_gwh"] * 1e6 * MJ_PER_KWH * factor["gas_kg_per_mj"] / 1000.0
            add(f"{stage} energy", f"{grid} grid electricity", elec)
            add(f"{stage} energy", f"{grid} natural gas", gas)
    for name in reference:
        add("EES whole-cell reference", name, EES_CELL_FOOTPRINT[name] * good_kwh / 1000.0)
    return rows


# Hard-carbon precursor options, EES SI Tables S7, S8, S11, S12.
# Carbon footprints are from the main text where printed.
HARD_CARBON_OPTIONS = (
    {"precursor": "pitch", "kg_per_kg_hc": 1.0 / PITCH_HC_YIELD, "hcl_kg": 0.0, "water_kg": 0.0, "electricity_kwh": 0.0, "gas_mj": 0.0, "surplus_heat_mj": 11.7, "kg_co2e_per_kg": 3.2, "chosen": True},
    {"precursor": "phenolic resin", "kg_per_kg_hc": 2.000, "hcl_kg": 0.0, "water_kg": 0.0, "electricity_kwh": 0.0, "gas_mj": 4.6, "surplus_heat_mj": 5.2, "kg_co2e_per_kg": None, "chosen": False},
    {"precursor": "coconut shell", "kg_per_kg_hc": 3.604, "hcl_kg": 0.821, "water_kg": 85.586, "electricity_kwh": 1.04, "gas_mj": 3.6, "surplus_heat_mj": 21.0, "kg_co2e_per_kg": 2.6, "chosen": False},
    {"precursor": "lignin", "kg_per_kg_hc": 2.339, "hcl_kg": 0.533, "water_kg": 55.555, "electricity_kwh": 0.68, "gas_mj": 2.3, "surplus_heat_mj": 12.9, "kg_co2e_per_kg": 3.4, "chosen": False},
)


def hard_carbon_options(started_gwh: float = 10.0) -> list[dict[str, float | str | bool]]:
    if started_gwh <= 0:
        raise ValueError("started_gwh must be positive")
    _c, hc, _g = _net_powder_kg(started_gwh, "nfpp")
    rows = []
    for option in HARD_CARBON_OPTIONS:
        footprint = option["kg_co2e_per_kg"]
        rows.append(
            {
                "precursor": option["precursor"],
                "chosen": option["chosen"],
                "precursor_tonnes": hc * option["kg_per_kg_hc"] / 1000.0,
                "hcl_tonnes": hc * option["hcl_kg"] / 1000.0,
                "wash_water_tonnes": hc * option["water_kg"] / 1000.0,
                "electricity_gwh": hc * option["electricity_kwh"] / 1e6,
                "gas_gwh": hc * option["gas_mj"] / MJ_PER_KWH / 1e6,
                "surplus_heat_gwh": hc * option["surplus_heat_mj"] / MJ_PER_KWH / 1e6,
                "kg_co2e_per_kg": "" if footprint is None else footprint,
            }
        )
    return rows
