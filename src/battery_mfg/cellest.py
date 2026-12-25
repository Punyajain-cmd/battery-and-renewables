"""Published CellEst 3.0 factory costs, kept separate from the powder balance.

Totals are the Fig. 3 cell costs in Ruppert et al., Journal of Power Sources
Advances 36 (2025) 100190. Within each chemistry the three rows are pouch,
prismatic, then cylindrical: pouch is the dearest, prismatic the cheapest,
and cylindrical sits 2–4% above prismatic, which matches the paper. Component
bars in the extracted figure were not usable, so this module stores totals
only. Gravimetric energies are approximate reads of Fig. 2.

These are CellEst's China gigafactory case. They already include that
model's scrap. Do not divide them again by the line yield in line.py.
"""

from __future__ import annotations

from dataclasses import dataclass

FORMATS = ("pouch", "prismatic", "cylindrical")


@dataclass(frozen=True)
class CellEstCase:
    key: str
    label: str
    usd_per_kwh: dict[str, float]
    prismatic_wh_per_kg: float
    contains_nickel: bool
    contains_lithium: bool
    rare_earth_kg_per_kwh: float = 0.0


CASES: dict[str, CellEstCase] = {
    "nmc811": CellEstCase(
        key="nmc811",
        label="NMC811 | graphite",
        usd_per_kwh={"pouch": 75.1, "prismatic": 69.2, "cylindrical": 71.0},
        prismatic_wh_per_kg=250,
        contains_nickel=True,
        contains_lithium=True,
    ),
    "lfp": CellEstCase(
        key="lfp",
        label="LFP | graphite",
        usd_per_kwh={"pouch": 62.3, "prismatic": 56.1, "cylindrical": 57.7},
        prismatic_wh_per_kg=170,
        contains_nickel=False,
        contains_lithium=True,
    ),
    "nanfm": CellEstCase(
        key="nanfm",
        label="NaNFM111 | hard carbon",
        usd_per_kwh={"pouch": 62.0, "prismatic": 54.4, "cylindrical": 56.7},
        prismatic_wh_per_kg=170,
        contains_nickel=True,
        contains_lithium=False,
    ),
    "nfpp": CellEstCase(
        key="nfpp",
        label="NFPP | hard carbon",
        usd_per_kwh={"pouch": 65.8, "prismatic": 57.3, "cylindrical": 58.7},
        prismatic_wh_per_kg=130,
        contains_nickel=False,
        contains_lithium=False,
    ),
}

# First line of this program: nickel-free, rare-earth-free, prismatic.
FIRST_LINE_KEY = "lfp"


def prismatic_rows() -> list[dict[str, float | str | bool]]:
    rows = []
    for case in CASES.values():
        rows.append(
            {
                "key": case.key,
                "label": case.label,
                "usd_per_kwh": case.usd_per_kwh["prismatic"],
                "wh_per_kg": case.prismatic_wh_per_kg,
                "contains_nickel": case.contains_nickel,
                "contains_lithium": case.contains_lithium,
                "rare_earth_kg_per_kwh": case.rare_earth_kg_per_kwh,
            }
        )
    return rows


def first_line() -> CellEstCase:
    return CASES[FIRST_LINE_KEY]
