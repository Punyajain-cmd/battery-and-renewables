"""Finished scope for the manufacturing program."""

from __future__ import annotations

from battery_mfg.balance import DESIGNS, element_kg_per_kwh
from battery_mfg.cellest import CASES, first_line
from battery_mfg.line import LINE_YIELD_TARGET
from battery_mfg.motors import recommend_motor

CELL_CHEMISTRY = "lfp"
SECOND_CHEMISTRY = "nfpp"
CELL_FORMAT = "prismatic"


def materials_per_good_kwh(line_yield: float = LINE_YIELD_TARGET) -> dict[str, float]:
    """LFP element mass purchased per good kWh at the stated line yield."""
    if not 0 < line_yield <= 1:
        raise ValueError("line_yield must be in (0, 1]")
    started = element_kg_per_kwh(DESIGNS[CELL_CHEMISTRY])
    return {name: value / line_yield for name, value in started.items()}


def decision(rotor_cooling_available: bool = True) -> dict[str, str | float]:
    cell = first_line()
    storage = CASES[SECOND_CHEMISTRY]
    motor = recommend_motor(rotor_cooling_available)
    materials = materials_per_good_kwh()
    return {
        "cell": cell.label,
        "cell_format": CELL_FORMAT,
        "cell_usd_per_kwh": cell.usd_per_kwh[CELL_FORMAT],
        "storage_alternative": storage.label,
        "storage_usd_per_kwh": storage.usd_per_kwh[CELL_FORMAT],
        "cell_rare_earth_kg_per_kwh": 0.0,
        "lithium_kg_per_good_kwh": materials["Li"],
        "iron_kg_per_good_kwh": materials["Fe"],
        "phosphorus_kg_per_good_kwh": materials["P"],
        "anode_carbon_kg_per_good_kwh": materials["anode_carbon"],
        "motor": motor.label,
        "motor_mass_kg": motor.mass_kg,
        "motor_magnet_kg": motor.magnet_kg,
        "rotor_cooling_available": rotor_cooling_available,
    }
