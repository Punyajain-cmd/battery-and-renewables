"""Scale and sensitivity cases around the 10 GWh planning design."""

from __future__ import annotations

from dataclasses import replace

from battery_mfg.balance import DESIGNS, active_material_usd_per_kwh, electrode_masses_kg_per_kwh, element_kg_per_kwh
from battery_mfg.cellest import CASES
from battery_mfg.energy import energy_totals
from battery_mfg.systems import good_kwh

SCALES_GWH = (1.0, 5.0, 10.0, 20.0, 50.0)
NP_CASES = (1.05, 1.10, 1.15, 1.20)
CAPACITY_CASES = (0.90, 0.95, 1.00, 1.05, 1.10)


def scale_rows() -> list[dict[str, float | str]]:
    rows = []
    for key in ("lfp", "nfpp"):
        elements = element_kg_per_kwh(DESIGNS[key])
        carrier = "Li" if key == "lfp" else "Na"
        for gwh in SCALES_GWH:
            shipped = good_kwh(gwh)
            energy = energy_totals(key, gwh)
            rows.append(
                {
                    "line": key.upper(),
                    "started_gwh": gwh,
                    "good_gwh": shipped / 1e6,
                    "carrier": carrier,
                    "gross_carrier_tonnes": elements[carrier] * gwh * 1000.0,
                    "electricity_gwh": energy["electricity_gwh"],
                    "gas_gwh": energy["gas_gwh"],
                    "cell_cost_musd": shipped * CASES[key].usd_per_kwh["prismatic"] / 1e6,
                }
            )
    return rows


def sensitivity_rows() -> list[dict[str, float | str]]:
    rows = []
    for key in ("lfp", "nfpp"):
        design = DESIGNS[key]
        for np_ratio in NP_CASES:
            rows.append(_row(design, "N/P ratio", np_ratio, np_ratio))
        for factor in CAPACITY_CASES:
            cathode = replace(design.cathode, mah_per_g=design.cathode.mah_per_g * factor)
            rows.append(_row(replace(design, cathode=cathode), "cathode capacity factor", factor, 1.10))
    return rows


def _row(design, case: str, value: float, np_ratio: float) -> dict[str, float | str]:
    cathode, anode = electrode_masses_kg_per_kwh(design, np_ratio)
    return {
        "line": design.key.upper(),
        "case": case,
        "value": value,
        "cathode_kg_per_kwh": cathode,
        "anode_kg_per_kwh": anode,
        "active_usd_per_kwh": active_material_usd_per_kwh(design, np_ratio)["active_usd_per_kwh"],
    }
