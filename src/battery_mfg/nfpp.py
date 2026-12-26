"""Planning recipe and cell bills for the NFPP | hard-carbon storage line.

The dry-coat fractions, aluminum collectors, electrolyte, dry-room dew
point, and formation start come from a published 1.03 Ah NFPP | hard-carbon
pouch cell (ChemSusChem, 2025, doi:10.1002/cssc.202500389). They are a
starting point for this prismatic line. They are not a measured lot, and
the paper's cycle and storage results are not plant numbers.

Foil, separator, electrolyte, and housing masses for a modeled prismatic
cell come from Voß et al., Energy & Environmental Science, 2025,
doi:10.1039/d5ee00415b, Table 3, NFPP column, HC-basic scenario. That
modeled cell uses a 96/2/2 cathode and a hard-carbon anode that includes
carbon black. Those fractions stay labeled as the modeled cell. They do
not replace the ChemSusChem planning coat.

Capacity and price gates stay on the CellEst 3.0 Table 1 references:
NFPP 128 mAh/g and $4.13/kg, hard carbon 325 mAh/g and $5.2/kg.
The fuller receiving windows live in powder.py.
"""

from __future__ import annotations

from battery_mfg.balance import DESIGNS, HARD_CARBON, electrode_masses_kg_per_kwh
from battery_mfg.recipe import RecipeLine

# ChemSusChem 2025 pouch cell: 97% NFPP, 1% Super P, 0.1% CNT, 1.9% PVDF.
NFPP_CATHODE_DRY: tuple[RecipeLine, ...] = (
    RecipeLine("NFPP", 97.0, "active"),
    RecipeLine("carbon black", 1.0, "conductor"),
    RecipeLine("CNT", 0.1, "conductor"),
    RecipeLine("PVDF", 1.9, "binder"),
)

# Same cell: 95% hard carbon, 2% CMC, 3% SBR, coated on aluminum foil.
NFPP_ANODE_DRY: tuple[RecipeLine, ...] = (
    RecipeLine("hard carbon", 95.0, "active"),
    RecipeLine("CMC", 2.0, "binder"),
    RecipeLine("SBR", 3.0, "binder"),
)

NFPP_CATHODE_SOLVENT = "NMP"
NFPP_ANODE_SOLVENT = "water"
NFPP_COLLECTOR = "aluminum foil on both electrodes"
NFPP_ELECTROLYTE = (
    "1 M NaPF6 in EC/EMC 3:7 by weight, plus 1 wt% FEC. "
    "NaPF6 salt is bought. Salt synthesis stays off this line."
)
# The published pouch cells were assembled in a dry room below −40 °C.
NFPP_FILL_DEW_POINT_C = -40.0
NFPP_COAT_DRY_C = 80.0
NFPP_FORMATION_START = (
    "Rest at room temperature for 24 h. Charge at 0.1C to 1.80 V, then at 0.2C to 3.10 V. "
    "Age at least 24 h. This is the conventional protocol from the same pouch-cell study. "
    "The faster protocols in that study are comparison results, not this line's result."
)

HARD_CARBON_MAH_PER_G = HARD_CARBON.mah_per_g
HARD_CARBON_USD_PER_KG = HARD_CARBON.usd_per_kg
NFPP_MAH_PER_G = DESIGNS["nfpp"].cathode.mah_per_g
NFPP_USD_PER_KG = DESIGNS["nfpp"].cathode.usd_per_kg

# Voß et al., EES 2025, Table 3, modeled prismatic NFPP | hard-carbon cell.
EES_NFPP_WH = 235.6
EES_NFPP_MASS_G = 1870.4
EES_NFPP_WH_PER_KG = 126.0
EES_HOUSING_MM = (300.0, 100.0, 30.0)
EES_HOUSING_G = 330.0
EES_CATHODE_SHEET_MM = (279.0, 86.0)
EES_ANODE_SHEET_MM = (283.0, 90.0)
EES_SEPARATOR_SHEET_MM = (287.0, 94.0)
EES_AL_FOIL_UM = 10.0
EES_SEPARATOR_UM = 11.0
EES_NFPP_BOM_G: dict[str, float] = {
    "hard_carbon_g": 300.8,
    "cmc_g": 6.3,
    "sbr_g": 4.7,
    "anode_carbon_black_g": 1.6,
    "anode_aluminum_foil_g": 46.6,
    "nfpp_g": 634.7,
    "pvdf_g": 13.2,
    "cathode_carbon_black_g": 13.2,
    "cathode_aluminum_foil_g": 42.6,
    "electrolyte_g": 432.4,
    "separator_g": 44.4,
    "housing_g": 330.0,
}


def _coat_kg(active_kg: float, active_wt_percent: float) -> float:
    return active_kg / (active_wt_percent / 100.0)


def nfpp_coat_bill_kg_per_started_kwh() -> dict[str, float]:
    """ChemSusChem planning coat masses per started kWh."""
    cathode_active, anode_active = electrode_masses_kg_per_kwh(DESIGNS["nfpp"])
    cathode_coat = _coat_kg(cathode_active, 97.0)
    anode_coat = _coat_kg(anode_active, 95.0)
    return {
        "nfpp_kg": cathode_active,
        "cathode_carbon_black_kg": cathode_coat * 0.010,
        "cnt_kg": cathode_coat * 0.001,
        "pvdf_kg": cathode_coat * 0.019,
        "cathode_coat_kg": cathode_coat,
        "hard_carbon_kg": anode_active,
        "cmc_kg": anode_coat * 0.02,
        "sbr_kg": anode_coat * 0.03,
        "anode_coat_kg": anode_coat,
    }


def nfpp_modeled_cell_bill_kg_per_kwh() -> dict[str, float]:
    """EES Table 3 masses divided by the modeled cell energy of 235.6 Wh."""
    kwh = EES_NFPP_WH / 1000.0
    bill = {name.replace("_g", "_kg"): mass_g / 1000.0 / kwh for name, mass_g in EES_NFPP_BOM_G.items()}
    bill["housing_kg"] = EES_HOUSING_G / 1000.0 / kwh
    bill["modeled_cell_kg"] = EES_NFPP_MASS_G / 1000.0 / kwh
    return bill


def hard_carbon_lot_accepted(reversible_mah_per_g: float, usd_per_kg: float) -> bool:
    return reversible_mah_per_g >= HARD_CARBON_MAH_PER_G and usd_per_kg <= HARD_CARBON_USD_PER_KG


def nfpp_lot_accepted(discharge_mah_per_g: float, usd_per_kg: float) -> bool:
    return discharge_mah_per_g >= NFPP_MAH_PER_G and usd_per_kg <= NFPP_USD_PER_KG
