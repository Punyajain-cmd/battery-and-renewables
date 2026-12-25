"""Prismatic LFP line: process steps, scrap class, and a weekly yield rollup.

Step yields are a planning baseline whose product is 90% good kWh per
started kWh. They are not measurements from a running plant. Recoat,
black-mass, and lost are the three scrap destinations in project 01.

Recoat steps are the electrode steps before stacking. An 80% planning
recovery returns that share of active-material cost to the slurry tank.
Black-mass and lost scrap leave the week. Black mass can be recycled
later. Lost scrap is formation, age, and grade reject that this line
does not put back into slurry.
"""

from __future__ import annotations

from dataclasses import dataclass

from battery_mfg.balance import DESIGNS, active_material_usd_per_kwh

LINE_YIELD_TARGET = 0.90
RECOAT_ACTIVE_RECOVERY = 0.80

# Yields before the formation step. Formation is set so the full line
# multiplies to LINE_YIELD_TARGET.
_BEFORE_FORMATION = (
    ("mix", "recoat", 0.998),
    ("coat", "recoat", 0.985),
    ("dry", "recoat", 0.990),
    ("calender", "recoat", 0.995),
    ("slit", "recoat", 0.997),
    ("stack", "black_mass", 0.992),
    ("weld", "black_mass", 0.996),
    ("fill", "black_mass", 0.994),
)
_AFTER_FORMATION = (
    ("age", "lost", 0.998),
    ("grade", "lost", 0.985),
)


@dataclass(frozen=True)
class ProcessStep:
    name: str
    scrap_class: str
    yield_fraction: float


def _product(yields: tuple[float, ...]) -> float:
    value = 1.0
    for yield_fraction in yields:
        value *= yield_fraction
    return value


def _formation_yield() -> float:
    fixed = tuple(yield_fraction for _, _, yield_fraction in _BEFORE_FORMATION + _AFTER_FORMATION)
    return LINE_YIELD_TARGET / _product(fixed)


def baseline_steps() -> tuple[ProcessStep, ...]:
    formation = _formation_yield()
    raw = _BEFORE_FORMATION + (("form", "lost", formation),) + _AFTER_FORMATION
    return tuple(ProcessStep(name, scrap_class, yield_fraction) for name, scrap_class, yield_fraction in raw)


def line_yield(steps: tuple[ProcessStep, ...] | None = None) -> float:
    chosen = baseline_steps() if steps is None else steps
    return _product(tuple(step.yield_fraction for step in chosen))


def scale_to_yield(target: float, steps: tuple[ProcessStep, ...] | None = None) -> tuple[ProcessStep, ...]:
    """Scale every step's defect so the line yield equals target.

    Defects stay in the same proportion as the 90% baseline. A target above
    the baseline shrinks defects. A target below it stretches them.
    """
    if not 0 < target <= 1:
        raise ValueError("target yield must be in (0, 1]")
    chosen = baseline_steps() if steps is None else steps
    defects = tuple(1.0 - step.yield_fraction for step in chosen)
    max_defect = max(defects)

    def product_at(scale: float) -> float:
        value = 1.0
        for defect in defects:
            step_yield = 1.0 - scale * defect
            if step_yield <= 0:
                return 0.0
            value *= step_yield
        return value

    low = 0.0
    high = 0.999 / max_defect
    for _ in range(80):
        mid = (low + high) / 2.0
        if product_at(mid) > target:
            low = mid
        else:
            high = mid
    scale = high
    return tuple(
        ProcessStep(step.name, step.scrap_class, 1.0 - scale * (1.0 - step.yield_fraction))
        for step in chosen
    )


def scrap_rollup(
    started_kwh: float,
    steps: tuple[ProcessStep, ...] | None = None,
    active_usd_per_started_kwh: float | None = None,
) -> list[dict[str, float | str]]:
    """Roll a started-kWh batch through the line."""
    if started_kwh < 0:
        raise ValueError("started_kwh must be non-negative")
    chosen = baseline_steps() if steps is None else steps
    if active_usd_per_started_kwh is None:
        active_usd_per_started_kwh = active_material_usd_per_kwh(DESIGNS["lfp"])["active_usd_per_kwh"]
    entering = started_kwh
    cumulative = 1.0
    rows: list[dict[str, float | str]] = []
    for step in chosen:
        scrap_kwh = entering * (1.0 - step.yield_fraction)
        leaving = entering * step.yield_fraction
        cumulative *= step.yield_fraction
        recovered = 0.0
        if step.scrap_class == "recoat":
            recovered = scrap_kwh * active_usd_per_started_kwh * RECOAT_ACTIVE_RECOVERY
        rows.append(
            {
                "step": step.name,
                "scrap_class": step.scrap_class,
                "step_yield": step.yield_fraction,
                "entering_kwh": entering,
                "scrap_kwh": scrap_kwh,
                "leaving_kwh": leaving,
                "cumulative_yield": cumulative,
                "recovered_active_usd": recovered,
            }
        )
        entering = leaving
    return rows


def rollup_totals(rows: list[dict[str, float | str]]) -> dict[str, float]:
    totals = {"recoat": 0.0, "black_mass": 0.0, "lost": 0.0, "recovered_active_usd": 0.0}
    for row in rows:
        totals[str(row["scrap_class"])] += float(row["scrap_kwh"])
        totals["recovered_active_usd"] += float(row["recovered_active_usd"])
    totals["good_kwh"] = float(rows[-1]["leaving_kwh"]) if rows else 0.0
    return totals


def passes_line_gate(line_good_fraction: float, coating_in_window: bool, dew_point_ok: bool) -> bool:
    """Project 01 gate: 90% good output, coating window, and dry-room dew point."""
    return line_good_fraction >= LINE_YIELD_TARGET and coating_in_window and dew_point_ok
