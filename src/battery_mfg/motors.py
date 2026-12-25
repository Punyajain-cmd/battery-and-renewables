"""150 kW passenger-car motor comparison, kept off the cell line.

Mass, magnet mass, and peak efficiency are from the white paper
"Performance Analysis of Electric Motor Technologies for an Electric
Vehicle Powertrain". All three machines were designed to the same
350 Nm and 150 kW target, with a 250 mm stator and a 400 V DC link.
The wound-field machine is the externally excited synchronous motor.

The paper gives the induction machine a 95.5% peak efficiency and the
permanent-magnet machine 96.8%. It describes the wound-field peak
efficiency as similar to the induction machine and does not print a
separate number, so none is stored here. It also says the wound-field
rotor runs hot and needs rotor cooling.

Rare-earth oxide per 100 kW is the HKUST Li & Fung figure used in
balance.py. Magnet kilograms below are the NdFeB alloy in that design,
which is a different quantity from rare-earth oxide.
"""

from __future__ import annotations

from dataclasses import dataclass

from battery_mfg.balance import REE_OXIDE_KG_PER_100KW_MOTOR

DESIGN_PEAK_KW = 150.0
DESIGN_PEAK_NM = 350.0


@dataclass(frozen=True)
class MotorDesign:
    key: str
    label: str
    mass_kg: float
    magnet_kg: float
    copper_kg: float
    steel_kg: float
    peak_efficiency_pct: float | None
    needs_rotor_cooling: bool


MOTORS: dict[str, MotorDesign] = {
    "pmsm": MotorDesign(
        key="pmsm",
        label="Permanent-magnet synchronous",
        mass_kg=33.2,
        magnet_kg=2.05,
        copper_kg=5.05,
        steel_kg=26.1,
        peak_efficiency_pct=96.8,
        needs_rotor_cooling=False,
    ),
    "induction": MotorDesign(
        key="induction",
        label="Induction",
        mass_kg=47.0,
        magnet_kg=0.0,
        copper_kg=13.7,
        steel_kg=33.4,
        peak_efficiency_pct=95.5,
        needs_rotor_cooling=False,
    ),
    "eesm": MotorDesign(
        key="eesm",
        label="Externally excited synchronous",
        mass_kg=36.7,
        magnet_kg=0.0,
        copper_kg=8.5,
        steel_kg=28.17,
        peak_efficiency_pct=None,
        needs_rotor_cooling=True,
    ),
}


def recommend_motor(rotor_cooling_available: bool) -> MotorDesign:
    """Zero-magnet machine for this program.

    With rotor cooling, use the lighter externally excited machine.
    Without it, use the induction machine.
    """
    if rotor_cooling_available:
        return MOTORS["eesm"]
    return MOTORS["induction"]


def ree_oxide_kg(motor: MotorDesign) -> float:
    if motor.magnet_kg == 0:
        return 0.0
    return (DESIGN_PEAK_KW / 100.0) * REE_OXIDE_KG_PER_100KW_MOTOR


def magnet_alloy_tonnes(vehicle_count: float, motor: MotorDesign) -> float:
    return vehicle_count * motor.magnet_kg / 1000.0
