"""Electrode loading and stack geometry for the two prismatic cells.

The LFP stack uses the Yang and Wang blade-cell table. The NFPP stack is
read back from the Voß et al. EES 2025 modeled prismatic cell. Binder and
conductor densities come from EES SI Table S1. These are design
calculations, not measured electrodes.
"""

from __future__ import annotations

import math

from battery_mfg.balance import DESIGNS, NP_RATIO
from battery_mfg.nfpp import (
    EES_AL_FOIL_UM,
    EES_ANODE_SHEET_MM,
    EES_CATHODE_SHEET_MM,
    EES_HOUSING_MM,
    EES_NFPP_BOM_G,
    EES_NFPP_MASS_G,
    EES_NFPP_WH,
    EES_SEPARATOR_SHEET_MM,
    EES_SEPARATOR_UM,
)
from battery_mfg.recipe import (
    AL_FOIL_UM,
    ANODE_AREAL_MAH_CM2,
    ANODE_COAT_UM,
    ANODE_DRY,
    ANODE_LAYERS,
    BLADE_CAN_WALL_MM,
    BLADE_CELL_AH,
    BLADE_CELL_MM,
    BLADE_CELL_WEIGHT_G,
    CATHODE_AREAL_MAH_CM2,
    CATHODE_COAT_UM,
    CATHODE_DRY,
    CATHODE_LAYERS,
    CATHODE_SHEET_MM,
    CU_FOIL_UM,
    ELECTRODE_POROSITY,
    SEPARATOR_LAYERS,
    SEPARATOR_UM,
    blade_cell_kwh,
)

ADDITIVE_DENSITY_G_CM3 = {
    "carbon black": 2.25,
    "PVDF": 1.8,
    "CMC": 1.6,
    "SBR": 1.5,
}
EES_AL_DENSITY = 2.69
# Read as the bulk film density: it puts about two separator layers on
# each cathode sheet, which is the stack in EES Figure S1.
EES_SEPARATOR_DENSITY = 1.1
EES_CATHODE_COAT_UM = 90.0
EES_PUNCH_RADIUS_MM = 4.2


def coat_solid_density(recipe, active_density: float) -> float:
    """Density of the dry coat solids, g/cm³, from the mass fractions."""
    inverse = 0.0
    for line in recipe:
        density = active_density if line.role == "active" else ADDITIVE_DENSITY_G_CM3[line.name]
        inverse += (line.wt_percent / 100.0) / density
    return 1.0 / inverse


def electrode_loading(areal_mah_cm2: float, mah_per_g: float, recipe, active_density: float, porosity: float) -> dict[str, float]:
    active_fraction = next(line.wt_percent for line in recipe if line.role == "active") / 100.0
    active_mg_cm2 = areal_mah_cm2 / mah_per_g * 1000.0
    coat_mg_cm2 = active_mg_cm2 / active_fraction
    density = coat_solid_density(recipe, active_density)
    # mg/cm² divided by g/cm³ is 10 µm.
    thickness_um = coat_mg_cm2 / (density * (1.0 - porosity)) * 10.0
    return {
        "active_mg_cm2": active_mg_cm2,
        "coat_mg_cm2": coat_mg_cm2,
        "solid_density_g_cm3": density,
        "thickness_um": thickness_um,
    }


def lfp_stack() -> dict[str, float]:
    design = DESIGNS["lfp"]
    cathode = electrode_loading(CATHODE_AREAL_MAH_CM2, design.cathode.mah_per_g, CATHODE_DRY, design.cathode.density_g_per_cm3, ELECTRODE_POROSITY)
    anode = electrode_loading(ANODE_AREAL_MAH_CM2, design.anode.mah_per_g, ANODE_DRY, design.anode.density_g_per_cm3, ELECTRODE_POROSITY)
    cathode_sheet_um = 2.0 * CATHODE_COAT_UM + AL_FOIL_UM
    anode_sheet_um = 2.0 * ANODE_COAT_UM + CU_FOIL_UM
    stack_mm = (
        CATHODE_LAYERS * cathode_sheet_um + ANODE_LAYERS * anode_sheet_um + SEPARATOR_LAYERS * SEPARATOR_UM
    ) / 1000.0
    inner_mm = BLADE_CELL_MM[2] - 2.0 * BLADE_CAN_WALL_MM
    face_cm2 = CATHODE_SHEET_MM[0] * CATHODE_SHEET_MM[1] / 100.0
    geometric_ah = CATHODE_LAYERS * 2.0 * face_cm2 * CATHODE_AREAL_MAH_CM2 / 1000.0
    wh = blade_cell_kwh() * 1000.0
    volume_l = BLADE_CELL_MM[0] * BLADE_CELL_MM[1] * BLADE_CELL_MM[2] * 1e-6
    return {
        "cathode_active_mg_cm2": cathode["active_mg_cm2"],
        "cathode_coat_mg_cm2": cathode["coat_mg_cm2"],
        "cathode_calculated_um": cathode["thickness_um"],
        "cathode_published_um": CATHODE_COAT_UM,
        "anode_active_mg_cm2": anode["active_mg_cm2"],
        "anode_coat_mg_cm2": anode["coat_mg_cm2"],
        "anode_calculated_um": anode["thickness_um"],
        "anode_published_um": ANODE_COAT_UM,
        "cathode_layers": CATHODE_LAYERS,
        "anode_layers": ANODE_LAYERS,
        "separator_layers": SEPARATOR_LAYERS,
        "stack_mm": stack_mm,
        "inner_can_mm": inner_mm,
        "clearance_mm": inner_mm - stack_mm,
        "geometric_ah": geometric_ah,
        "published_ah": BLADE_CELL_AH,
        "wh_per_kg": wh / (BLADE_CELL_WEIGHT_G / 1000.0),
        "wh_per_l": wh / volume_l,
    }


def _rounded_area_cm2(size_mm: tuple[float, float]) -> float:
    length, width = size_mm
    r = EES_PUNCH_RADIUS_MM
    return (length * width - (4.0 * r * r - math.pi * r * r)) / 100.0


def nfpp_foil_m2_per_kwh() -> dict[str, float]:
    """Areas implied by the EES Table 3 foil and separator masses."""
    kwh = EES_NFPP_WH / 1000.0
    foil_g_cm2 = EES_AL_FOIL_UM * 1e-4 * EES_AL_DENSITY
    separator_g_cm2 = EES_SEPARATOR_UM * 1e-4 * EES_SEPARATOR_DENSITY
    return {
        "cathode": EES_NFPP_BOM_G["cathode_aluminum_foil_g"] / foil_g_cm2 / 1e4 / kwh,
        "anode": EES_NFPP_BOM_G["anode_aluminum_foil_g"] / foil_g_cm2 / 1e4 / kwh,
        "separator": EES_NFPP_BOM_G["separator_g"] / separator_g_cm2 / 1e4 / kwh,
    }


def nfpp_stack() -> dict[str, float]:
    kwh = EES_NFPP_WH / 1000.0
    areas = nfpp_foil_m2_per_kwh()
    cathode_cm2 = areas["cathode"] * kwh * 1e4
    anode_cm2 = areas["anode"] * kwh * 1e4
    separator_cm2 = areas["separator"] * kwh * 1e4
    cathode_layers = cathode_cm2 / _rounded_area_cm2(EES_CATHODE_SHEET_MM)
    anode_layers = anode_cm2 / _rounded_area_cm2(EES_ANODE_SHEET_MM)
    separator_layers = separator_cm2 / (EES_SEPARATOR_SHEET_MM[0] * EES_SEPARATOR_SHEET_MM[1] / 100.0)
    cathode_mg_cm2 = EES_NFPP_BOM_G["nfpp_g"] * 1000.0 / (2.0 * cathode_cm2)
    # EES NFPP-C capacity is 127.8 mAh/g. This only describes the modeled cell.
    cathode_areal = cathode_mg_cm2 * 127.8 / 1000.0
    volume_l = EES_HOUSING_MM[0] * EES_HOUSING_MM[1] * EES_HOUSING_MM[2] * 1e-6
    return {
        "cathode_active_mg_cm2": cathode_mg_cm2,
        "cathode_areal_mah_cm2": cathode_areal,
        "anode_areal_mah_cm2": cathode_areal * NP_RATIO,
        "anode_active_mg_cm2": EES_NFPP_BOM_G["hard_carbon_g"] * 1000.0 / (2.0 * anode_cm2),
        "cathode_published_um": EES_CATHODE_COAT_UM,
        "cathode_layers": cathode_layers,
        "anode_layers": anode_layers,
        "separator_layers": separator_layers,
        "wh_per_kg": EES_NFPP_WH / (EES_NFPP_MASS_G / 1000.0),
        "wh_per_l": EES_NFPP_WH / volume_l,
    }


def stack_rows() -> list[dict[str, float | str]]:
    rows: list[dict[str, float | str]] = []
    for cell, values in (("LFP blade", lfp_stack()), ("NFPP modeled prismatic", nfpp_stack())):
        for name, value in values.items():
            rows.append({"cell": cell, "item": name, "value": round(value, 4)})
    return rows
