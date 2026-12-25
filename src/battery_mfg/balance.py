"""First-order electrode balance for rare-earth-free cell chemistries.

Active-material capacity, potential, density, and price come from CellEst 3.0
Table 1 (Ruppert et al., Journal of Power Sources Advances 36 (2025) 100190).
Cell voltage is cathode discharge potential minus anode discharge potential.
Cathode mass per kWh uses that cell voltage and the practical cathode
capacity. Anode mass uses an N/P ratio of 1.10. Element masses use the
stated stoichiometry. This is an electrode-balance estimate, not a full
BatPaC or CellEst factory cost.
"""

from __future__ import annotations

from dataclasses import dataclass

ATOMIC_MASS_G_PER_MOL = {
    "Li": 6.941,
    "Na": 22.990,
    "Ni": 58.693,
    "Mn": 54.938,
    "Co": 58.933,
    "Fe": 55.845,
    "P": 30.974,
    "O": 15.999,
}

# HKUST Li & Fung EV supply-chain report, December 2025:
# 100 kW of permanent-magnet motor capacity uses about 0.6 kg rare-earth oxides.
REE_OXIDE_KG_PER_100KW_MOTOR = 0.6
NP_RATIO = 1.10


@dataclass(frozen=True)
class ActiveMaterial:
    name: str
    mah_per_g: float
    potential_v: float
    density_g_per_cm3: float
    usd_per_kg: float
    price_date: str


@dataclass(frozen=True)
class CellDesign:
    key: str
    label: str
    cathode: ActiveMaterial
    anode: ActiveMaterial
    cathode_formula: dict[str, float]
    anode_element: str
    rare_earth_kg_per_kwh: float = 0.0


GRAPHITE = ActiveMaterial("Graphite", 360, 0.1, 2.25, 7.5, "CellEst Table 1")
HARD_CARBON = ActiveMaterial("Hard carbon", 325, 0.2, 1.5, 5.2, "CellEst Table 1, Sep 2024")

DESIGNS: dict[str, CellDesign] = {
    "lfp": CellDesign(
        key="lfp",
        label="LFP | graphite",
        cathode=ActiveMaterial("LFP", 150, 3.3, 3.45, 6.0, "CellEst Table 1"),
        anode=GRAPHITE,
        cathode_formula={"Li": 1, "Fe": 1, "P": 1, "O": 4},
        anode_element="C",
    ),
    "nmc811": CellDesign(
        key="nmc811",
        label="NMC811 | graphite",
        cathode=ActiveMaterial("NMC811", 200, 3.7, 4.78, 22.6, "CellEst Table 1, May 2024"),
        anode=GRAPHITE,
        cathode_formula={"Li": 1, "Ni": 0.8, "Mn": 0.1, "Co": 0.1, "O": 2},
        anode_element="C",
    ),
    "nanfm": CellDesign(
        key="nanfm",
        label="NaNFM111 | hard carbon",
        cathode=ActiveMaterial("NaNFM111", 160, 3.3, 4.52, 7.3, "CellEst Table 1, Sep 2024"),
        anode=HARD_CARBON,
        cathode_formula={"Na": 1, "Ni": 1 / 3, "Fe": 1 / 3, "Mn": 1 / 3, "O": 2},
        anode_element="C",
    ),
    "nfpp": CellDesign(
        key="nfpp",
        label="NFPP | hard carbon",
        cathode=ActiveMaterial("NFPP", 128, 3.1, 3.2, 4.13, "CellEst Table 1, Apr 2025"),
        anode=HARD_CARBON,
        # CellEst text: Na4Fe3(PO4)2(P2O7).
        cathode_formula={"Na": 4, "Fe": 3, "P": 4, "O": 15},
        anode_element="C",
    ),
}


def molar_mass(formula: dict[str, float]) -> float:
    return sum(ATOMIC_MASS_G_PER_MOL[element] * amount for element, amount in formula.items())


def mass_fraction(formula: dict[str, float], element: str) -> float:
    if element not in formula:
        return 0.0
    return ATOMIC_MASS_G_PER_MOL[element] * formula[element] / molar_mass(formula)


def cell_voltage_v(design: CellDesign) -> float:
    return design.cathode.potential_v - design.anode.potential_v


def electrode_masses_kg_per_kwh(design: CellDesign, np_ratio: float = NP_RATIO) -> tuple[float, float]:
    """Return (cathode kg/kWh, anode kg/kWh) on a started-cell basis."""
    voltage = cell_voltage_v(design)
    if voltage <= 0:
        raise ValueError(f"Non-positive cell voltage for {design.key}")
    # mAh/g * V = Wh/kg, so kilograms per kWh need the factor of 1,000.
    cathode_kg = 1000.0 / (design.cathode.mah_per_g * voltage)
    ampere_hours_per_kwh = 1000.0 / voltage
    # mAh/g is numerically equal to Ah/kg.
    anode_kg = ampere_hours_per_kwh * np_ratio / design.anode.mah_per_g
    return cathode_kg, anode_kg


def element_kg_per_kwh(design: CellDesign, np_ratio: float = NP_RATIO) -> dict[str, float]:
    cathode_kg, anode_kg = electrode_masses_kg_per_kwh(design, np_ratio)
    elements = {
        element: cathode_kg * mass_fraction(design.cathode_formula, element)
        for element in ("Li", "Na", "Ni", "Co", "Mn", "Fe", "P")
    }
    if design.anode_element == "C":
        elements["anode_carbon"] = anode_kg
    elements["rare_earth"] = design.rare_earth_kg_per_kwh
    return elements


def active_material_usd_per_kwh(design: CellDesign, np_ratio: float = NP_RATIO) -> dict[str, float]:
    cathode_kg, anode_kg = electrode_masses_kg_per_kwh(design, np_ratio)
    cathode_usd = cathode_kg * design.cathode.usd_per_kg
    anode_usd = anode_kg * design.anode.usd_per_kg
    return {
        "cathode_usd_per_kwh": cathode_usd,
        "anode_usd_per_kwh": anode_usd,
        "active_usd_per_kwh": cathode_usd + anode_usd,
    }


def balance_row(design: CellDesign, np_ratio: float = NP_RATIO) -> dict[str, float | str]:
    cathode_kg, anode_kg = electrode_masses_kg_per_kwh(design, np_ratio)
    elements = element_kg_per_kwh(design, np_ratio)
    costs = active_material_usd_per_kwh(design, np_ratio)
    return {
        "key": design.key,
        "label": design.label,
        "cell_voltage_v": cell_voltage_v(design),
        "cathode_kg_per_kwh": cathode_kg,
        "anode_kg_per_kwh": anode_kg,
        **elements,
        **costs,
    }


def all_rows(np_ratio: float = NP_RATIO) -> list[dict[str, float | str]]:
    return [balance_row(design, np_ratio) for design in DESIGNS.values()]


def ree_oxide_tonnes_for_pm_motors(vehicle_count: float, motor_kw: float) -> float:
    """Tonnes of rare-earth oxide if every vehicle uses a permanent-magnet motor."""
    kg = vehicle_count * (motor_kw / 100.0) * REE_OXIDE_KG_PER_100KW_MOTOR
    return kg / 1000.0
