"""Vehicle pack, storage container, and motor fleet built from shipped cells.

The vehicle pack uses the BYD Han cell-to-pack ratios in Yang and Wang,
Nature Energy 2021, Supplementary Table 1. The storage container uses the
20 ft high-cube envelope and 1500 V DC limit of the Trina Elementa 2 Pro
and fills the same cell volume as the 4992 reference 314 Ah cells listed
by AceOn. Round-trip efficiency is the 2025 NREL ATB planning value of
85%. None of these systems has been built.
"""

from __future__ import annotations

import math

from battery_mfg.balance import DESIGNS, cell_voltage_v
from battery_mfg.cellest import CASES
from battery_mfg.line import baseline_steps, rollup_totals, scrap_rollup
from battery_mfg.motors import MOTORS, ree_oxide_kg
from battery_mfg.process import Process
from battery_mfg.nfpp import EES_HOUSING_MM, EES_NFPP_MASS_G, EES_NFPP_WH
from battery_mfg.recipe import BLADE_CELL_MM, BLADE_CELL_V, BLADE_CELL_WEIGHT_G, blade_cell_kwh

HAN_PACK_KWH = 65.9
HAN_PACK_KG = 471.0
HAN_PACK_L = 238.0
HAN_GCTP = 0.85
HAN_VCTP = 0.62
MOTOR_BUS_V = 400.0
LFP_MAX_CELL_V = 3.65

CONTAINER_MM = (6058.0, 2438.0, 2896.0)
CONTAINER_MAX_V = 1500.0
REFERENCE_CELLS = 416 * 12
REFERENCE_CELL_MM = (174.7, 71.7, 207.1)
NFPP_MAX_CELL_V = 3.10
ROUND_TRIP = 0.85
STORAGE_HOURS = (2.0, 4.0, 8.0)


ASSEMBLY_PROCESSES: tuple[Process, ...] = (
    Process(1, "sort cells", "", "Group graded cells by capacity and resistance so one string stays matched.", "formation_channel", False),
    Process(2, "load tray", "", "Set the cells into the pack tray or container rack with compression plates at the ends.", "pack_loader", False),
    Process(3, "weld busbars", "", "Laser-weld aluminum busbars across the terminals in series.", "laser_welder", False),
    Process(4, "fit sensing and cooling", "", "Attach voltage and temperature sensing and the liquid cooling plate.", "pack_loader", False),
    Process(5, "close enclosure", "", "Fit the cover, seals, and vent path.", "pack_loader", False),
    Process(6, "end-of-line test", "", "Check isolation, string voltage, and a short charge and discharge.", "pack_tester", False),
)


def good_kwh(started_gwh: float = 10.0) -> float:
    if started_gwh <= 0:
        raise ValueError("started_gwh must be positive")
    return float(rollup_totals(scrap_rollup(started_gwh * 1e6, baseline_steps()))["good_kwh"])


def _volume_l(size_mm: tuple[float, float, float]) -> float:
    return size_mm[0] * size_mm[1] * size_mm[2] * 1e-6


def vehicle_pack(series: int) -> dict[str, float]:
    if series < 1:
        raise ValueError("series must be positive")
    cell_kg = series * BLADE_CELL_WEIGHT_G / 1000.0
    cell_l = series * _volume_l(BLADE_CELL_MM)
    energy = series * blade_cell_kwh()
    return {
        "series_cells": series,
        "nominal_v": series * BLADE_CELL_V,
        "max_v": series * LFP_MAX_CELL_V,
        "energy_kwh": energy,
        "cell_mass_kg": cell_kg,
        "pack_mass_kg": cell_kg / HAN_GCTP,
        "pack_volume_l": cell_l / HAN_VCTP,
        "pack_wh_per_kg": energy * 1000.0 / (cell_kg / HAN_GCTP),
        "cell_cost_usd": energy * CASES["lfp"].usd_per_kwh["prismatic"],
    }


def pack_cases() -> dict[str, dict[str, float]]:
    return {
        "BYD Han energy class": vehicle_pack(round(HAN_PACK_KWH / blade_cell_kwh())),
        "400 V motor bus": vehicle_pack(round(MOTOR_BUS_V / BLADE_CELL_V)),
    }


def storage_container() -> dict[str, float]:
    reference_l = REFERENCE_CELLS * _volume_l(REFERENCE_CELL_MM)
    cell_l = _volume_l(EES_HOUSING_MM)
    series = int(CONTAINER_MAX_V // NFPP_MAX_CELL_V)
    parallel = int(reference_l / cell_l) // series
    cells = series * parallel
    energy = cells * EES_NFPP_WH / 1000.0
    return {
        "series_cells": series,
        "parallel_strings": parallel,
        "cells": cells,
        "nominal_v": series * cell_voltage_v(DESIGNS["nfpp"]),
        "max_v": series * NFPP_MAX_CELL_V,
        "energy_kwh": energy,
        "cell_mass_kg": cells * EES_NFPP_MASS_G / 1000.0,
        "cell_volume_l": cells * cell_l,
        "cell_cost_usd": energy * CASES["nfpp"].usd_per_kwh["prismatic"],
        "delivered_kwh_per_cycle": energy * ROUND_TRIP,
    }


def system_rows(started_gwh: float = 10.0) -> list[dict[str, float | str]]:
    shipped = good_kwh(started_gwh)
    rows: list[dict[str, float | str]] = []
    for name, pack in pack_cases().items():
        for item, value in pack.items():
            rows.append({"system": f"LFP vehicle pack, {name}", "item": item, "value": round(value, 3)})
        rows.append({"system": f"LFP vehicle pack, {name}", "item": "packs_per_year", "value": math.floor(shipped / pack["energy_kwh"])})
    box = storage_container()
    label = "NFPP storage container"
    for item, value in box.items():
        rows.append({"system": label, "item": item, "value": round(value, 3)})
    for hours in STORAGE_HOURS:
        rows.append({"system": label, "item": f"power_kw_at_{hours:g}h", "value": round(box["energy_kwh"] / hours, 3)})
    rows.append({"system": label, "item": "containers_per_year", "value": math.floor(shipped / box["energy_kwh"])})
    return rows


def motor_fleet(started_gwh: float = 10.0) -> list[dict[str, float | str]]:
    """One 150 kW motor for each 400 V pack the LFP line can ship."""
    pack = pack_cases()["400 V motor bus"]
    vehicles = math.floor(good_kwh(started_gwh) / pack["energy_kwh"])
    return [
        {
            "motor": motor.label,
            "vehicles": vehicles,
            "motor_tonnes": vehicles * motor.mass_kg / 1000.0,
            "copper_tonnes": vehicles * motor.copper_kg / 1000.0,
            "steel_tonnes": vehicles * motor.steel_kg / 1000.0,
            "magnet_tonnes": vehicles * motor.magnet_kg / 1000.0,
            "ree_oxide_tonnes": vehicles * ree_oxide_kg(motor) / 1000.0,
        }
        for motor in MOTORS.values()
    ]
