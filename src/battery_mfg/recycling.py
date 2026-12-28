"""Scrap inventory and recovery targets for both cell lines.

Scrap masses follow the 90% planning line. A material enters the scrap
stream only at or after the step where it joins the cell. Recovery and
recycled-content figures are the legal targets in Regulation (EU)
2023/1542, Annex XII and Article 8. They are targets, not measured yields.
The LFP recovery route is selective lithium leaching that leaves FePO4,
as reviewed by Van Beek et al., ChemSusChem 2025, doi:10.1002/cssc.202402699.
"""

from __future__ import annotations

from battery_mfg.balance import DESIGNS, element_kg_per_kwh
from battery_mfg.fluids import LIPF6_G_PER_MOL, lfp_electrolyte_fractions
from battery_mfg.line import RECOAT_ACTIVE_RECOVERY, baseline_steps, scrap_rollup
from battery_mfg.nfpp import nfpp_coat_bill_kg_per_started_kwh, nfpp_modeled_cell_bill_kg_per_kwh
from battery_mfg.raw import RawStep
from battery_mfg.recipe import cell_bill_kg_per_started_kwh

RECOVERY_TARGETS = {
    "Li": {2027: 0.50, 2031: 0.80},
    "Cu": {2027: 0.90, 2031: 0.95},
}
EFFICIENCY_TARGETS = {"lfp": {2025: 0.65, 2030: 0.70}, "nfpp": {2025: 0.50}}
RECYCLED_LI_CONTENT = {2031: 0.06, 2036: 0.12}

RECYCLING_STEPS: tuple[RawStep, ...] = (
    RawStep(1, "discharge rejects", "discharge_station", "formed reject cells", "discharged cells"),
    RawStep(2, "shred", "shredder", "discharged cells and stack scrap", "shredded cell scrap"),
    RawStep(3, "separate fractions", "scrap_separator", "shredded cell scrap", "black mass, copper, aluminum, and polymer"),
    RawStep(4, "leach lithium", "leach_tank", "LFP black mass, acid, and H2O2", "lithium liquor and FePO4 residue"),
    RawStep(5, "filter FePO4", "filter_press", "leach slurry", "FePO4 cake"),
    RawStep(6, "precipitate Li2CO3", "fepo4_reactor", "lithium liquor and Na2CO3", "Li2CO3"),
    RawStep(7, "return to LFP synthesis", "lfp_calciner", "recovered FePO4 and Li2CO3", "LFP powder for the receiving window"),
)


def _materials(design_key: str) -> dict[str, tuple[float, str, bool]]:
    """name: (kg per started kWh, first step present, recoat-recovered)."""
    elements = element_kg_per_kwh(DESIGNS[design_key])
    if design_key == "lfp":
        bill = cell_bill_kg_per_started_kwh()
        salt = bill["electrolyte_kg"] * lfp_electrolyte_fractions()["LiPF6"]
        return {
            "Li in cathode": (elements["Li"], "mix", True),
            "Li in electrolyte": (salt * 6.941 / LIPF6_G_PER_MOL, "fill", False),
            "Fe": (elements["Fe"], "mix", True),
            "P": (elements["P"], "mix", True),
            "anode carbon": (elements["anode_carbon"], "mix", True),
            "Cu": (bill["copper_foil_kg"], "coat", False),
            "Al foil": (bill["aluminum_foil_kg"], "coat", False),
            "Al can": (bill["can_shell_kg"], "weld", False),
        }
    modeled = nfpp_modeled_cell_bill_kg_per_kwh()
    coat = nfpp_coat_bill_kg_per_started_kwh()
    return {
        "Na": (elements["Na"], "mix", True),
        "Fe": (elements["Fe"], "mix", True),
        "P": (elements["P"], "mix", True),
        "anode carbon": (coat["hard_carbon_kg"], "mix", True),
        "Al foil": (modeled["cathode_aluminum_foil_kg"] + modeled["anode_aluminum_foil_kg"], "coat", False),
        "housing": (modeled["housing_kg"], "weld", False),
    }


def scrap_inventory(design_key: str, started_gwh: float = 10.0) -> list[dict[str, float | str]]:
    if started_gwh <= 0:
        raise ValueError("started_gwh must be positive")
    steps = scrap_rollup(started_gwh * 1e6, baseline_steps())
    order = [str(r["step"]) for r in steps]
    rows = []
    for name, (per_kwh, first, recoat) in _materials(design_key).items():
        by_class = {"recoat": 0.0, "black_mass": 0.0, "lost": 0.0}
        for step in steps[order.index(first):]:
            kg = float(step["scrap_kwh"]) * per_kwh
            if recoat and step["scrap_class"] == "recoat":
                kg *= 1.0 - RECOAT_ACTIVE_RECOVERY
            by_class[str(step["scrap_class"])] += kg
        total = sum(by_class.values())
        rows.append(
            {
                "line": design_key.upper(),
                "material": name,
                "electrode_scrap_tonnes": by_class["recoat"] / 1000.0,
                "assembly_scrap_tonnes": by_class["black_mass"] / 1000.0,
                "reject_cell_tonnes": by_class["lost"] / 1000.0,
                "total_tonnes": total / 1000.0,
            }
        )
    return rows


def recovery_targets(started_gwh: float = 10.0) -> list[dict[str, float | str | int]]:
    inventory = {r["material"]: float(r["total_tonnes"]) for r in scrap_inventory("lfp", started_gwh)}
    lithium = inventory["Li in cathode"] + inventory["Li in electrolyte"]
    rows: list[dict[str, float | str | int]] = []
    for metal, tonnes in (("Li", lithium), ("Cu", inventory["Cu"])):
        for year, target in RECOVERY_TARGETS[metal].items():
            rows.append({"kind": "recovery target", "material": metal, "year": year, "fraction": target, "tonnes": tonnes * target})
    cathode_li = element_kg_per_kwh(DESIGNS["lfp"])["Li"] * started_gwh * 1000.0
    for year, share in RECYCLED_LI_CONTENT.items():
        rows.append({"kind": "recycled content required", "material": "Li", "year": year, "fraction": share, "tonnes": cathode_li * share})
    return rows
