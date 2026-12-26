"""Coater acceptance window for LFP powder and the graphite price check.

The LFP limits are the line's receiving spec. Each limit is taken from a
published datasheet band, not from a measured lot. A lot that misses the
window cannot be coated on the project 01 line.

Sources for the numeric limits:
- Gelon LFP-E80 datasheet: capacity, D50, moisture, magnetic material,
  Fe, Li, P, carbon, and Ni/Cr/Cu/Zn.
- IBUvolt LFP402 datasheet: D90 and first-cycle efficiency.
- CellEst 3.0 Table 1: imported LFP at $6/kg and graphite at 360 mAh/g
  and $7.5/kg.

The graphite receiving window is the Xingyao XYSM-2 standard column,
a long-cycle artificial graphite with an accept/reject spec. That
datasheet lists the grade for 3C cells. The balance model still sizes
the anode at the CellEst capacity of 360 mAh/g, which sits inside the
355–365 mAh/g band.

The NFPP physical window is the Gelon NFPP-A2 listing. Capacity stays
the CellEst floor of 128 mAh/g, so a Gelon 95 mAh/g lot still fails.
The hard-carbon physical window is the NHC-B1 listing. Capacity stays
the CellEst floor of 325 mAh/g, so a typical 324.6 mAh/g lot still fails.
"""

from __future__ import annotations

from dataclasses import dataclass

IMPORTED_LFP_USD_PER_KG = 6.0
GRAPHITE_MAH_PER_G = 360.0
GRAPHITE_USD_PER_KG = 7.5


@dataclass(frozen=True)
class Limit:
    key: str
    label: str
    unit: str
    minimum: float | None
    maximum: float | None
    source: str


LFP_LIMITS: tuple[Limit, ...] = (
    Limit("discharge_mah_per_g", "0.1C discharge capacity", "mAh/g", 154.0, None, "Gelon LFP-E80"),
    Limit("first_cycle_efficiency_pct", "First-cycle efficiency", "%", 95.0, None, "IBUvolt LFP402"),
    Limit("d50_um", "D50", "µm", 0.8, 1.5, "Overlap of Gelon, DY17, and IBUvolt spec bands"),
    Limit("d90_um", "D90", "µm", None, 8.0, "IBUvolt LFP402"),
    Limit("moisture_ppm", "Moisture", "ppm", None, 1000.0, "Gelon LFP-E80 and IBUvolt LFP402"),
    Limit("magnetic_ppm", "Magnetic material", "ppm", None, 1.0, "Gelon LFP-E80"),
    Limit("iron_wt_pct", "Iron", "wt%", 33.0, 35.0, "Gelon LFP-E80, 34.0 ± 1.0"),
    Limit("lithium_wt_pct", "Lithium", "wt%", 4.2, 4.6, "Gelon LFP-E80, 4.4 ± 0.2"),
    Limit("phosphorus_wt_pct", "Phosphorus", "wt%", 19.0, 20.0, "Gelon LFP-E80, 19.5 ± 0.5"),
    Limit("carbon_wt_pct", "Carbon coat", "wt%", 1.1, 1.5, "Gelon LFP-E80, 1.3 ± 0.2"),
    Limit("nickel_ppm", "Nickel", "ppm", None, 50.0, "Gelon LFP-E80"),
    Limit("chromium_ppm", "Chromium", "ppm", None, 50.0, "Gelon LFP-E80"),
    Limit("copper_ppm", "Copper", "ppm", None, 50.0, "Gelon LFP-E80"),
    Limit("zinc_ppm", "Zinc", "ppm", None, 50.0, "Gelon LFP-E80"),
)


def failing_limits(lot: dict[str, float], limits: tuple[Limit, ...] = LFP_LIMITS) -> list[str]:
    failures = []
    for limit in limits:
        if limit.key not in lot:
            failures.append(limit.key)
            continue
        value = lot[limit.key]
        if limit.minimum is not None and value < limit.minimum:
            failures.append(limit.key)
        elif limit.maximum is not None and value > limit.maximum:
            failures.append(limit.key)
    return failures


def lfp_lot_accepted(lot: dict[str, float], usd_per_kg: float) -> bool:
    return not failing_limits(lot) and usd_per_kg <= IMPORTED_LFP_USD_PER_KG


GRAPHITE_LIMITS: tuple[Limit, ...] = (
    Limit("reversible_mah_per_g", "Reversible capacity", "mAh/g", 355.0, 365.0, "Xingyao XYSM-2"),
    Limit("d50_um", "D50", "µm", 14.0, 18.0, "Xingyao XYSM-2, 16 ± 2"),
    Limit("d90_um", "D90", "µm", 27.0, 33.0, "Xingyao XYSM-2, 30 ± 3"),
    Limit("tap_density_g_per_cm3", "Tap density", "g/cm³", 1.0, 1.2, "Xingyao XYSM-2, 1.1 ± 0.1"),
    Limit("carbon_wt_pct", "Carbon", "wt%", 99.95, None, "Xingyao XYSM-2"),
    Limit("first_cycle_efficiency_pct", "First-cycle efficiency", "%", 92.0, None, "Xingyao XYSM-2"),
    Limit("iron_ppm", "Iron", "ppm", None, 15.0, "Xingyao XYSM-2"),
)


def graphite_lot_accepted(lot: dict[str, float], usd_per_kg: float) -> bool:
    return not failing_limits(lot, GRAPHITE_LIMITS) and usd_per_kg <= GRAPHITE_USD_PER_KG


# Gelon NFPP-A2 physical window, December 2026 listing. Capacity stays
# the CellEst floor of 128 mAh/g. Gelon's own discharge floor is 95 mAh/g,
# so a lot that only meets the Gelon sheet still fails this line.
NFPP_USD_PER_KG = 4.13
NFPP_LIMITS: tuple[Limit, ...] = (
    Limit("discharge_mah_per_g", "Discharge capacity", "mAh/g", 128.0, None, "CellEst 3.0 Table 1"),
    Limit("first_cycle_efficiency_pct", "First-cycle efficiency", "%", 87.0, None, "Gelon NFPP-A2"),
    Limit("d50_um", "D50", "µm", None, 6.0, "Gelon NFPP-A2"),
    Limit("d90_um", "D90", "µm", None, 12.0, "Gelon NFPP-A2"),
    Limit("moisture_ppm", "Moisture", "ppm", None, 1000.0, "Gelon NFPP-A2"),
    Limit("magnetic_ppm", "Magnetic material", "ppm", None, 1.5, "Gelon NFPP-A2"),
    Limit("sodium_wt_pct", "Sodium", "wt%", 13.5, 15.5, "Gelon NFPP-A2, 14.5 ± 1.0"),
    Limit("iron_wt_pct", "Iron", "wt%", 23.0, 27.0, "Gelon NFPP-A2, 25.0 ± 2.0"),
    Limit("phosphorus_wt_pct", "Phosphorus", "wt%", 17.5, 20.5, "Gelon NFPP-A2, 19.0 ± 1.5"),
    Limit("carbon_wt_pct", "Carbon coat", "wt%", 1.1, 1.5, "Gelon NFPP-A2, 1.30 ± 0.20"),
)

# NHC-B1 physical window from the Xnergy listing. Capacity stays the
# CellEst floor of 325 mAh/g. The NHC-B1 typical capacity is 324.6 mAh/g,
# so a typical lot of that grade still fails this line. Kuraray Type 2
# sodium discharge near 298 mAh/g also fails.
HARD_CARBON_USD_PER_KG = 5.2
HARD_CARBON_LIMITS: tuple[Limit, ...] = (
    Limit("reversible_mah_per_g", "Sodium reversible capacity", "mAh/g", 325.0, None, "CellEst 3.0 Table 1"),
    Limit("first_cycle_efficiency_pct", "First-cycle efficiency", "%", 92.0, None, "NHC-B1"),
    Limit("d50_um", "D50", "µm", 8.0, 11.0, "NHC-B1"),
    Limit("d90_um", "D90", "µm", 14.0, 22.0, "NHC-B1"),
    Limit("moisture_pct", "Moisture", "%", None, 0.2, "NHC-B1"),
    Limit("ash_pct", "Ash", "%", None, 1.0, "NHC-B1"),
    Limit("tap_density_g_per_cm3", "Tap density", "g/cm³", 0.75, None, "NHC-B1"),
    Limit("ssa_m2_per_g", "Specific surface area", "m²/g", 2.0, 6.0, "NHC-B1"),
)


def nfpp_window_accepted(lot: dict[str, float], usd_per_kg: float) -> bool:
    return not failing_limits(lot, NFPP_LIMITS) and usd_per_kg <= NFPP_USD_PER_KG


def hard_carbon_window_accepted(lot: dict[str, float], usd_per_kg: float) -> bool:
    return not failing_limits(lot, HARD_CARBON_LIMITS) and usd_per_kg <= HARD_CARBON_USD_PER_KG

