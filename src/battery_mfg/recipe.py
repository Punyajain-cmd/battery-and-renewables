"""Planning recipes and design holds for the prismatic LFP line.

These are starting points taken from published formulations and published
cell designs. They are not measurements from this line. A lot still has
to pass the receiving windows, and the fill trial still has to confirm
the dew-point hold.
"""

from __future__ import annotations

from dataclasses import dataclass

from battery_mfg.balance import DESIGNS, cell_voltage_v, electrode_masses_kg_per_kwh


@dataclass(frozen=True)
class RecipeLine:
    name: str
    wt_percent: float
    role: str


# 94 wt% sits at the floor of the Warwick LFP formulation study, which
# treated 94 wt% LFP as the industrial minimum. Carbon black and PVDF
# at 3 wt% each sit inside the 2–5 wt% commercial band.
CATHODE_DRY: tuple[RecipeLine, ...] = (
    RecipeLine("LFP", 94.0, "active"),
    RecipeLine("carbon black", 3.0, "conductor"),
    RecipeLine("PVDF", 3.0, "binder"),
)
CATHODE_SOLIDS_WT_PERCENT = 50.0
CATHODE_SOLVENT = "NMP"

# Graphite electrodes with no carbon black have been made at 98:1:1
# graphite:CMC:SBR. That matches the earlier decision to leave anode
# carbon black off until a resistance check fails.
ANODE_DRY: tuple[RecipeLine, ...] = (
    RecipeLine("graphite", 98.0, "active"),
    RecipeLine("CMC", 1.0, "binder"),
    RecipeLine("SBR", 1.0, "binder"),
)
ANODE_SOLIDS_WT_PERCENT = 45.0
ANODE_SOLVENT = "water"

# Blade-type LFP cell, Yang and Wang supplementary design table:
# 1M LiPF6 in EC/EMC 3:7 by weight, plus 2 wt% VC.
ELECTROLYTE = (
    "1 M LiPF6 in EC/EMC 3:7 by weight, plus 2 wt% VC. "
    "Water at or below 20 ppm, the Solvionic E061 moisture limit."
)

# Same blade-cell design table.
AL_FOIL_UM = 13.0
CU_FOIL_UM = 8.0
SEPARATOR_UM = 20.0
SEPARATOR_POROSITY = 0.40
CATHODE_AREAL_MAH_CM2 = 3.0
ANODE_AREAL_MAH_CM2 = 3.3
ELECTRODE_POROSITY = 0.27
# Blade sheets: cathode 108 × 883 mm, anode 110 × 885 mm.
CATHODE_SHEET_MM = (108.0, 883.0)
ANODE_SHEET_MM = (110.0, 885.0)
CATHODE_LAYERS = 38
ANODE_LAYERS = 39
CATHODE_COAT_UM = 75.6
ANODE_COAT_UM = 56.8
# One separator layer on each coated cathode face. The Gorsch teardown of
# a 38-cathode Blade cell counted 78–79 layers, including the outer wraps.
SEPARATOR_LAYERS = 2 * CATHODE_LAYERS
# Yang and Wang blade-cell table: outer size 118 × 905 × 13.5 mm,
# modeled weight 3493.7 g, capacity 202 Ah.
BLADE_CELL_MM = (118.0, 905.0, 13.5)
BLADE_CELL_WEIGHT_G = 3493.7
BLADE_CELL_AH = 202.0
BLADE_CELL_V = 3.2
# BYD Blade patents, as cited by Cell Reports Physical Science 2026,
# enclose the cell in a 0.3 mm aluminum case. A 2025 teardown of a
# different 135 Ah Blade cell measured the same 0.3 mm side wall.
# This is a geometric shell from those two published figures. It is
# not a weighed can from the 202 Ah cell.
BLADE_CAN_WALL_MM = 0.3
# Standard densities used only to turn foil thickness into mass.
ALUMINUM_KG_M3 = 2700.0
COPPER_KG_M3 = 8960.0
# 20 µm PE separator listings give about 11 g/m². Celgard 2730 is the
# 20 µm, 43% porosity PE grade; the blade design uses 20 µm and 40%.
SEPARATOR_KG_M2 = 0.011
# Battery Design, electrolyte fill requirements: a commercial Li-ion
# cell is about 1.3 g/Ah. This is a planning fill, not a measured dose.
ELECTROLYTE_G_PER_AH = 1.3

# FBICRC Table 14 lists electrolyte filling as extra dry, −50 °C to −70 °C.
# The design hold is the warm end of that band.
FILL_DEW_POINT_C = -50.0

# FBICRC Table 8 industrial formation example, used as the starting protocol.
FORMATION_START = (
    "Wet at 25 °C for 6–24 h. First formation at 0.1–0.2C and 25 °C for 10–40 h. "
    "Wet again at 25 °C for 12–24 h. Second formation at 0.2–0.5C and 25 °C. "
    "Final wet at 40–60 °C for 12–24 h. Charge window 2.5–3.65 V."
)

HEAT_STARTS = (
    ("LFP calcination", "700 °C", "Start of the lot sweep. 650 °C is not used: one published lot at that temperature reached 151.2 mAh/g, under the 154 mAh/g floor."),
    ("cathode coat dry", "90 °C", "Middle of the 80–100 °C band reported for carbon-coated LFP."),
    ("anode coat dry", "80 °C", "Inside the published anode drying band. The setpoint stays open."),
    ("electrode vacuum dry", "120 °C", "The pilot stand-in for the production vacuum dry."),
    ("calender rolls", "85 °C", "The published pilot calender setpoint."),
    ("formation", "25 °C", "The published industrial formation temperature."),
)


def _coat_kg(active_kg: float, active_wt_percent: float) -> float:
    return active_kg / (active_wt_percent / 100.0)


def started_ah_per_kwh() -> float:
    return 1000.0 / cell_voltage_v(DESIGNS["lfp"])


def cathode_foil_m2_per_started_kwh() -> float:
    """Foil area if 3.0 mAh/cm² is the capacity of one coated face.

    Both faces are coated, so the foil carries 6.0 mAh/cm². Reading the
    blade table as 3.0 mAh/cm² per side is what puts a 38-layer stack
    near the published 202 Ah. Reading it as the two-sided total would
    put that stack near 109 Ah.
    """
    ah_per_m2 = 2.0 * CATHODE_AREAL_MAH_CM2 * 10.0
    return started_ah_per_kwh() / ah_per_m2


def anode_foil_m2_per_started_kwh() -> float:
    """Anode foil area, including the overhang and the extra outer anode sheet."""
    cathode_area = CATHODE_SHEET_MM[0] * CATHODE_SHEET_MM[1]
    anode_area = ANODE_SHEET_MM[0] * ANODE_SHEET_MM[1]
    return cathode_foil_m2_per_started_kwh() * (anode_area / cathode_area) * (ANODE_LAYERS / CATHODE_LAYERS)


def separator_m2_per_started_kwh() -> float:
    """Separator area at the anode sheet size. Overhang past the anode is not published."""
    cathode_area = CATHODE_SHEET_MM[0] * CATHODE_SHEET_MM[1]
    anode_area = ANODE_SHEET_MM[0] * ANODE_SHEET_MM[1]
    return cathode_foil_m2_per_started_kwh() * (anode_area / cathode_area) * (SEPARATOR_LAYERS / CATHODE_LAYERS)


def blade_cell_kwh() -> float:
    return BLADE_CELL_AH * BLADE_CELL_V / 1000.0


def blade_can_shell_kg() -> float:
    """Aluminum shell mass from the published outer size and 0.3 mm wall.

    The shell treats the lid and the walls as the same thickness. Tabs,
    terminals, and the wrap are not in this mass.
    """
    width, length, thickness = BLADE_CELL_MM
    wall = BLADE_CAN_WALL_MM
    outer_m3 = width * length * thickness * 1e-9
    inner_m3 = (width - 2.0 * wall) * (length - 2.0 * wall) * (thickness - 2.0 * wall) * 1e-9
    return (outer_m3 - inner_m3) * ALUMINUM_KG_M3


def cell_bill_kg_per_started_kwh() -> dict[str, float]:
    """Coat, foil, separator, electrolyte, and geometric can masses.

    Tab and wrap masses stay off the bill. No published mass for those
    parts is attached to this cell design. The can mass is a geometric
    shell, not a weighed can.
    """
    cathode_active, anode_active = electrode_masses_kg_per_kwh(DESIGNS["lfp"])
    cathode_coat = _coat_kg(cathode_active, 94.0)
    anode_coat = _coat_kg(anode_active, 98.0)
    cathode_m2 = cathode_foil_m2_per_started_kwh()
    anode_m2 = anode_foil_m2_per_started_kwh()
    return {
        "lfp_kg": cathode_active,
        "cathode_carbon_black_kg": cathode_coat * 0.03,
        "pvdf_kg": cathode_coat * 0.03,
        "cathode_coat_kg": cathode_coat,
        "graphite_kg": anode_active,
        "cmc_kg": anode_coat * 0.01,
        "sbr_kg": anode_coat * 0.01,
        "anode_coat_kg": anode_coat,
        "aluminum_foil_kg": cathode_m2 * (AL_FOIL_UM * 1e-6) * ALUMINUM_KG_M3,
        "copper_foil_kg": anode_m2 * (CU_FOIL_UM * 1e-6) * COPPER_KG_M3,
        "separator_kg": separator_m2_per_started_kwh() * SEPARATOR_KG_M2,
        "electrolyte_kg": started_ah_per_kwh() * ELECTROLYTE_G_PER_AH / 1000.0,
        "can_shell_kg": blade_can_shell_kg() / blade_cell_kwh(),
        "modeled_cell_kg": (BLADE_CELL_WEIGHT_G / 1000.0) / blade_cell_kwh(),
    }
