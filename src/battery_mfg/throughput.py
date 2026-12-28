"""Planning throughput and machine counts for a yearly nameplate.

The schedule is 300 operating days, the base case in Mauler et al.,
Int. J. Production Economics 2021, doi:10.1016/j.ijpe.2020.107982, run
around the clock. Web speeds are the low end of the Heimes ranges in
Liu et al., iScience 2021, doi:10.1016/j.isci.2021.102332. Stacking is
60 sheets per minute from Mauler et al. Formation and aging occupy a
channel for 1.5 to 3 weeks. Counts are planning estimates.
"""

from __future__ import annotations

import math

from battery_mfg.design import WEB_WIDTH_MM
from battery_mfg.line import baseline_steps, scrap_rollup
from battery_mfg.nfpp import EES_ANODE_SHEET_MM, EES_CATHODE_SHEET_MM, EES_NFPP_WH
from battery_mfg.recipe import (
    ANODE_LAYERS,
    ANODE_SHEET_MM,
    CATHODE_LAYERS,
    CATHODE_SHEET_MM,
    anode_foil_m2_per_started_kwh,
    blade_cell_kwh,
    cathode_foil_m2_per_started_kwh,
)
from battery_mfg.stack import nfpp_foil_m2_per_kwh, nfpp_stack

OPERATING_DAYS = 300
HOURS_PER_DAY = 24
COAT_M_PER_MIN = 35.0
CALENDER_M_PER_MIN = 60.0
SLIT_M_PER_MIN = 80.0
COAT_PASSES = 2
# Industrial coater width in doi:10.1109/tem.2022.3144882.
INDUSTRIAL_WEB_MM = 750.0
STACK_SHEETS_PER_MIN = 60.0
FORMATION_WEEKS = (1.5, 3.0)


def operating_hours() -> float:
    return float(OPERATING_DAYS * HOURS_PER_DAY)


def _line(design_key: str) -> dict[str, float]:
    if design_key == "lfp":
        return {
            "cell_kwh": blade_cell_kwh(),
            "cathode_m2": cathode_foil_m2_per_started_kwh(),
            "anode_m2": anode_foil_m2_per_started_kwh(),
            "cathode_width": CATHODE_SHEET_MM[0],
            "anode_width": ANODE_SHEET_MM[0],
            "sheets": float(CATHODE_LAYERS + ANODE_LAYERS),
        }
    if design_key == "nfpp":
        areas = nfpp_foil_m2_per_kwh()
        stack = nfpp_stack()
        return {
            "cell_kwh": EES_NFPP_WH / 1000.0,
            "cathode_m2": areas["cathode"],
            "anode_m2": areas["anode"],
            "cathode_width": EES_CATHODE_SHEET_MM[1],
            "anode_width": EES_ANODE_SHEET_MM[1],
            "sheets": stack["cathode_layers"] + stack["anode_layers"],
        }
    raise KeyError(design_key)


def lanes(sheet_width_mm: float, web_mm: float = WEB_WIDTH_MM) -> int:
    count = int(web_mm // sheet_width_mm)
    if count < 1:
        raise ValueError("sheet is wider than the web")
    return count


def _web_machines(m2_per_year: float, sheet_width_mm: float, speed: float, passes: int = 1, web_mm: float = WEB_WIDTH_MM) -> float:
    used_m = lanes(sheet_width_mm, web_mm) * sheet_width_mm / 1000.0
    web_m = m2_per_year / used_m * passes
    return web_m / (speed * 60.0 * operating_hours())


def throughput(design_key: str, started_gwh: float = 10.0) -> list[dict[str, float | str]]:
    if started_gwh <= 0:
        raise ValueError("started_gwh must be positive")
    spec = _line(design_key)
    started_kwh = started_gwh * 1e6
    steps = {r["step"]: r for r in scrap_rollup(started_kwh, baseline_steps())}
    hours = operating_hours()
    line = design_key.upper()
    rows: list[dict[str, float | str]] = []

    def add(item: str, value: float, unit: str, note: str = "") -> None:
        rows.append({"line": line, "item": item, "value": round(value, 3), "unit": unit, "note": note})

    cells = started_kwh / spec["cell_kwh"]
    add("operating hours", hours, "h/year", "300 days, 24 h")
    add("started energy rate", started_kwh / hours, "kWh/h")
    add("cells started", cells, "cells/year")
    add("cell rate", cells / hours / 60.0, "cells/min")

    cathode_m2 = spec["cathode_m2"] * started_kwh
    anode_m2 = spec["anode_m2"] * started_kwh
    for name, area, width in (("cathode", cathode_m2, spec["cathode_width"]), ("anode", anode_m2, spec["anode_width"])):
        add(f"{name} foil area", area / 1e6, "million m²/year")
        add(f"{name} lanes on web", lanes(width), "lanes", f"{WEB_WIDTH_MM:.0f} mm web")
        add(f"{name} coaters", math.ceil(_web_machines(area, width, COAT_M_PER_MIN, COAT_PASSES)), "machines", f"{COAT_M_PER_MIN:.0f} m/min, two passes")
        add(f"{name} coaters on a 750 mm web", math.ceil(_web_machines(area, width, COAT_M_PER_MIN, COAT_PASSES, INDUSTRIAL_WEB_MM)), "machines", "industrial web comparison")
        add(f"{name} calenders", math.ceil(_web_machines(area, width, CALENDER_M_PER_MIN)), "machines", f"{CALENDER_M_PER_MIN:.0f} m/min")
    slit = _web_machines(cathode_m2, spec["cathode_width"], SLIT_M_PER_MIN) + _web_machines(anode_m2, spec["anode_width"], SLIT_M_PER_MIN)
    add("slitters", math.ceil(slit), "machines", f"{SLIT_M_PER_MIN:.0f} m/min, both electrodes")

    stacked = float(steps["stack"]["entering_kwh"]) / spec["cell_kwh"]
    sheets_per_min = stacked * spec["sheets"] / (hours * 60.0)
    add("sheets stacked", sheets_per_min, "sheets/min")
    add("stackers", math.ceil(sheets_per_min / STACK_SHEETS_PER_MIN), "machines", "60 sheets/min")

    formed_per_hour = float(steps["form"]["entering_kwh"]) / spec["cell_kwh"] / hours
    for weeks in FORMATION_WEEKS:
        add(f"formation and aging positions at {weeks:g} weeks", math.ceil(formed_per_hour * weeks * 168.0), "positions", "one cell per position")
    good = float(steps["grade"]["leaving_kwh"]) / spec["cell_kwh"]
    add("cells shipped", good, "cells/year")
    return rows
