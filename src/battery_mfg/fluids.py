"""Electrolyte components and slurry solvents for a 10 GWh start.

The LFP electrolyte split uses the 25 °C density of LiPF6 in EMC:EC 7:3
by mass from Jung, Wang, and Monroe, ACS Omega 2023,
doi:10.1021/acsomega.3c02088, SI Table S3. Density at 1.0 M is
interpolated between the two bracketing measurements. VC is 2 wt% of the
finished electrolyte. The NFPP electrolyte is not split: no NaPF6 density
for that blend is attached, and the EES electrolyte mass uses another blend.

NMP recovery is the ~98% rate used by Voß et al., EES 2025. The NFPP
slurry solids come from EES SI Table S3 and are labeled as modeled.
"""

from __future__ import annotations

from battery_mfg.nfpp import nfpp_coat_bill_kg_per_started_kwh
from battery_mfg.recipe import ANODE_SOLIDS_WT_PERCENT, CATHODE_SOLIDS_WT_PERCENT, cell_bill_kg_per_started_kwh

LIPF6_G_PER_MOL = 151.905
DENSITY_LOW = (0.95820, 1.1885)
DENSITY_HIGH = (1.30135, 1.2189)
VC_FRACTION = 0.02
EC_SHARE = 0.30
NMP_RECOVERY = 0.98
# EES SI Table S3: polyanionic cathode in NMP, hard carbon in water.
NFPP_CATHODE_SOLIDS_WT_PERCENT = 70.0
NFPP_ANODE_SOLIDS_WT_PERCENT = 50.0


def lfp_electrolyte_density_g_cm3(molarity: float = 1.0) -> float:
    (c0, d0), (c1, d1) = DENSITY_LOW, DENSITY_HIGH
    if not c0 <= molarity <= c1:
        raise ValueError("molarity is outside the measured bracket")
    return d0 + (molarity - c0) / (c1 - c0) * (d1 - d0)


def lfp_electrolyte_fractions() -> dict[str, float]:
    salt = LIPF6_G_PER_MOL / (lfp_electrolyte_density_g_cm3() * 1000.0)
    base = 1.0 - VC_FRACTION
    solvent = base * (1.0 - salt)
    return {
        "LiPF6": base * salt,
        "EC": solvent * EC_SHARE,
        "EMC": solvent * (1.0 - EC_SHARE),
        "VC": VC_FRACTION,
    }


def lfp_electrolyte_split(started_gwh: float = 10.0) -> list[dict[str, float | str]]:
    if started_gwh <= 0:
        raise ValueError("started_gwh must be positive")
    per_kwh = cell_bill_kg_per_started_kwh()["electrolyte_kg"]
    return [
        {
            "component": name,
            "wt_percent": fraction * 100.0,
            "kg_per_started_kwh": per_kwh * fraction,
            "tonnes": per_kwh * fraction * started_gwh * 1000.0,
        }
        for name, fraction in lfp_electrolyte_fractions().items()
    ]


def solvent_kg(dry_coat_kg: float, solids_wt_percent: float) -> float:
    solids = solids_wt_percent / 100.0
    return dry_coat_kg * (1.0 - solids) / solids


def solvent_demand(started_gwh: float = 10.0) -> list[dict[str, float | str]]:
    if started_gwh <= 0:
        raise ValueError("started_gwh must be positive")
    lfp = cell_bill_kg_per_started_kwh()
    nfpp = nfpp_coat_bill_kg_per_started_kwh()
    cases = (
        ("LFP", "cathode", "NMP", lfp["cathode_coat_kg"], CATHODE_SOLIDS_WT_PERCENT, NMP_RECOVERY, "planning recipe"),
        ("LFP", "anode", "water", lfp["anode_coat_kg"], ANODE_SOLIDS_WT_PERCENT, 0.0, "planning recipe"),
        ("NFPP", "cathode", "NMP", nfpp["cathode_coat_kg"], NFPP_CATHODE_SOLIDS_WT_PERCENT, NMP_RECOVERY, "EES SI Table S3 solids"),
        ("NFPP", "anode", "water", nfpp["anode_coat_kg"], NFPP_ANODE_SOLIDS_WT_PERCENT, 0.0, "EES SI Table S3 solids"),
    )
    rows = []
    for line, electrode, solvent, coat, solids, recovery, basis in cases:
        per_kwh = solvent_kg(coat, solids)
        tonnes = per_kwh * started_gwh * 1000.0
        rows.append(
            {
                "line": line,
                "electrode": electrode,
                "solvent": solvent,
                "solids_wt_percent": solids,
                "kg_per_started_kwh": per_kwh,
                "circulating_tonnes": tonnes,
                "recovery_fraction": recovery,
                "makeup_tonnes": tonnes * (1.0 - recovery),
                "basis": basis,
            }
        )
    return rows
