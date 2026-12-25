"""Yield economics for cell lines that are still ramping.

Two views:

1. Active-material cost per good kWh scales as 1/yield, because scrap throws
   away cathode and anode powder. This uses the electrode-balance prices.

2. Ola Cell Technologies said, in its November 2026 shareholder letter, that
   in-house cells become cost-neutral with bought cells at about 70% yield,
   and that 85% yield saves about 10-15% versus buying. Fitting
   cost(y) = M/y + F to the 70% point and the midpoint of that saving (12.5%)
   splits the 70%-yield cost into a yield-sensitive term and a fixed term.
   That split is an inference from those two statements, not a plant audit.
"""

from __future__ import annotations

from battery_mfg.balance import CellDesign, active_material_usd_per_kwh

OLA_NEUTRAL_YIELD = 0.70
OLA_STATED_YIELD = 0.85
OLA_SAVING_AT_85_MIDPOINT = 0.125


def active_usd_per_good_kwh(design: CellDesign, yield_fraction: float) -> float:
    if not 0 < yield_fraction <= 1:
        raise ValueError("yield_fraction must be in (0, 1]")
    started = active_material_usd_per_kwh(design)["active_usd_per_kwh"]
    return started / yield_fraction


def ola_cost_split(neutral_yield: float = OLA_NEUTRAL_YIELD) -> dict[str, float]:
    """Return M and F as fractions of the import price P.

    cost/P = M_over_P / yield + F_over_P
    cost(neutral_yield) = P
    cost(0.85) = P * (1 - 0.125)
    """
    y0 = neutral_yield
    y1 = OLA_STATED_YIELD
    target = 1.0 - OLA_SAVING_AT_85_MIDPOINT
    material_over_p = (1.0 - target) / (1.0 / y0 - 1.0 / y1)
    fixed_over_p = 1.0 - material_over_p / y0
    return {
        "material_fraction_of_import_price": material_over_p,
        "fixed_fraction_of_import_price": fixed_over_p,
    }


def ola_cost_index(yield_fraction: float) -> float:
    """In-house cost divided by the bought-cell price, using the Ola fit."""
    if not 0 < yield_fraction <= 1:
        raise ValueError("yield_fraction must be in (0, 1]")
    split = ola_cost_split()
    return (
        split["material_fraction_of_import_price"] / yield_fraction
        + split["fixed_fraction_of_import_price"]
    )


def saleable_gwh(nameplate_gwh: float, yield_fraction: float) -> float:
    return nameplate_gwh * yield_fraction
