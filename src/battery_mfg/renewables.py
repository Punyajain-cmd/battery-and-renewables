"""Renewable capacity that matches each line's yearly electricity.

Capacity factors, installed costs, and levelized costs are the 2024 global
weighted averages in IRENA, Renewable Power Generation Costs in 2024.
Matching yearly energy is not the same as supplying every hour, so the
storage figure is a separate planning case.
"""

from __future__ import annotations

import math

from battery_mfg.energy import energy_totals
from battery_mfg.systems import ROUND_TRIP, storage_container
from battery_mfg.throughput import operating_hours

SOURCES = {
    "solar PV": {"capacity_factor": 0.174, "usd_per_kw": 691.0, "lcoe_usd_per_kwh": 0.043},
    "onshore wind": {"capacity_factor": 0.34, "usd_per_kw": 1041.0, "lcoe_usd_per_kwh": 0.034},
}
HOURS_PER_YEAR = 8760.0
FIRMING_HOURS = 4.0


def renewable_supply(design_key: str, started_gwh: float = 10.0) -> list[dict[str, float | str]]:
    electricity = energy_totals(design_key, started_gwh)["electricity_gwh"]
    load_mw = electricity * 1000.0 / operating_hours()
    box_mwh = storage_container()["energy_kwh"] / 1000.0
    firming_mwh = load_mw * FIRMING_HOURS / ROUND_TRIP
    rows = []
    for name, source in SOURCES.items():
        mw = electricity * 1000.0 / (HOURS_PER_YEAR * source["capacity_factor"])
        rows.append(
            {
                "line": design_key.upper(),
                "source": name,
                "electricity_gwh": electricity,
                "average_load_mw": load_mw,
                "capacity_factor": source["capacity_factor"],
                "installed_mw": mw,
                "installed_cost_musd": mw * 1000.0 * source["usd_per_kw"] / 1e6,
                "energy_cost_musd": electricity * source["lcoe_usd_per_kwh"],
                "firming_storage_mwh": firming_mwh,
                "nfpp_containers": math.ceil(firming_mwh / box_mwh),
            }
        )
    return rows
