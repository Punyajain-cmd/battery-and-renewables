"""Heat treatments from raw feedstock to a graded prismatic LFP cell.

Temperatures are published ranges or published setpoints from the cited
sources. A setpoint is locked for this line only when a lot made here
has passed the receiving window. None of these setpoints is locked yet.
The furnace is designed to cover the published range so the lot can be
swept.
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class HeatStep:
    order: int
    name: str
    temperature: str
    atmosphere: str
    purpose: str
    source: str
    locked: bool
    machine_id: str


HEAT_STEPS: tuple[HeatStep, ...] = (
    HeatStep(
        1,
        "iron phosphate precipitation",
        "60–80 °C",
        "aqueous",
        "Precipitate FePO4·2H2O. Published routes sit at 60 °C or 80 °C.",
        "Electrochem. Sci. 2020 spherical FePO4, 60 °C; battery-grade FePO4 from ferric sulfate, 80 °C",
        False,
        "fepo4_reactor",
    ),
    HeatStep(
        2,
        "iron phosphate dry",
        "100–180 °C",
        "air",
        "Dry the washed cake. Spray drying at 180 °C gave spherical precursor. Oven drying at 100–120 °C is the slower route.",
        "Electrochem. Sci. 2020 spray dry 180 °C; Bull. Mater. Sci. vacuum dry 100 °C",
        False,
        "spray_dryer",
    ),
    HeatStep(
        3,
        "LFP calcination",
        "600–750 °C",
        "nitrogen or argon",
        "Form LiFePO4 and the carbon coat. Below about 550 °C, impurity phases remain. Above about 700 °C, grains grow and the carbon coat suffers. A 650 °C / 9 h lot in one study reached 151.2 mAh/g, which is under this line's 154 mAh/g floor. The setpoint stays open until a lot passes that floor.",
        "J. Power Sources 2009 carbothermal LFP; Chem Circularity 2026 Fe2O3-derived LFP; project powder window",
        False,
        "lfp_calciner",
    ),
    HeatStep(
        4,
        "coke calcination",
        "above 1000 °C",
        "low oxygen",
        "Drive moisture and volatiles out of green petroleum coke before milling.",
        "Environmental Science: Advances 2025, synthetic graphite anode LCA",
        False,
        "coke_calciner",
    ),
    HeatStep(
        5,
        "graphitization",
        "about 3000 °C",
        "packed coke bed",
        "Turn milled coke into graphite. Published Acheson holds are days, and the full furnace cycle is often 2–3 weeks.",
        "Environmental Science: Advances 2025; Argonne synthetic-graphite LCA",
        False,
        "graphitizer",
    ),
    HeatStep(
        6,
        "pitch carbonization",
        "about 1000–1200 °C",
        "inert",
        "Carbonize the pitch coat that fills voids left by graphitization. The shortened published route skips the carbonization before graphitization.",
        "Processes 2024 shortened artificial-graphite route; Environmental Science: Advances 2025",
        False,
        "carbonizer",
    ),
    HeatStep(
        7,
        "graphite dry",
        "about 100 °C",
        "air",
        "Dry the washed graphite after purification, before the anode window is checked.",
        "Falcon graphite purification description, drying after wash",
        False,
        "graphite_dryer",
    ),
    HeatStep(
        8,
        "aluminum melt",
        "700–740 °C",
        "air, covered melt",
        "Melt aluminum for foil and for can sheet.",
        "CN122061047A battery aluminum foil process",
        False,
        "al_melt",
    ),
    HeatStep(
        9,
        "aluminum foil anneal",
        "380–460 °C",
        "protective atmosphere",
        "Anneal the rolled foil. One published battery-foil route uses 380–420 °C then 440–460 °C. An older route anneals an intermediate gauge at 400–440 °C.",
        "CN122061047A; CN102744255B",
        False,
        "al_anneal",
    ),
    HeatStep(
        10,
        "copper foil plate",
        "35–55 °C",
        "acid sulfate bath",
        "Deposit foil on a rotating drum. Published battery-foil baths sit in this band.",
        "US10581081B1; US10985378",
        False,
        "cu_drum",
    ),
    HeatStep(
        11,
        "copper foil anneal",
        "175–300 °C",
        "nitrogen",
        "Relieve the deposited foil. Above 350 °C the foil oxidizes unless oxidation is separately prevented.",
        "Nippon Mining electrolytic copper foil, US20100136434",
        False,
        "cu_anneal",
    ),
    HeatStep(
        12,
        "separator extrude",
        "about 170 °C",
        "air",
        "Melt and extrude polyethylene into a non-porous precursor film.",
        "Batteries 2024 dry-electrode and separator review, dry-process PE melt",
        False,
        "separator_extruder",
    ),
    HeatStep(
        13,
        "separator anneal and stretch",
        "about 120 °C",
        "air",
        "Anneal the PE precursor, then stretch it to open pores. One patent route anneals PE at 120 °C and stretches PE at 120 °C.",
        "US6878226B2",
        False,
        "separator_stretch",
    ),
    HeatStep(
        14,
        "cathode coat dry",
        "80–100 °C",
        "air, NMP exhaust",
        "Dry the LFP coat slowly enough to limit binder migration. Carbon-coated LFP was reported with a homogeneous binder distribution in this band. The oven itself is built for 60–150 °C.",
        "Energies 2021 electrode-production review; Hirano coater oven 60–150 °C",
        False,
        "coater",
    ),
    HeatStep(
        15,
        "anode coat dry",
        "55–110 °C",
        "air",
        "Dry the aqueous graphite coat. Published anode drying results disagree on the best temperature, so the oven covers the band and the setpoint stays open.",
        "Energies 2021 electrode-production review",
        False,
        "coater",
    ),
    HeatStep(
        16,
        "electrode vacuum dry",
        "120 °C",
        "vacuum, then dry air",
        "Pull residual solvent and water out before the dry room. A pilot study used 120 °C for 12 h to stand in for the production vacuum dry.",
        "Warwick coating-drying study, 2021",
        False,
        "vacuum_oven",
    ),
    HeatStep(
        17,
        "calender rolls",
        "85 °C",
        "air",
        "Warm the rolls so the coat compresses. Pilot cathodes were calendered at 85 °C. Production calenders can heat rolls further; this line starts at the published pilot setpoint.",
        "Warwick coating-drying study; PMC pilot cathode dataset",
        False,
        "calender",
    ),
    HeatStep(
        18,
        "electrolyte wet",
        "25 °C, then 40–60 °C",
        "sealed cell",
        "Let electrolyte wet the pores before and between formation charges. One industrial example rests at 25 °C, then at 40–60 °C.",
        "FBICRC 2021 formation report, Table 8",
        False,
        "formation_rack",
    ),
    HeatStep(
        19,
        "formation",
        "25 °C",
        "sealed cell",
        "First charges that build the graphite interface. The same example runs formation at 25 °C. Cell finishing is otherwise listed at 22 ± 3 °C.",
        "FBICRC 2021 formation report, Table 8 and Table 14",
        False,
        "formation_rack",
    ),
    HeatStep(
        20,
        "high-temperature age",
        "30–50 °C",
        "sealed cell",
        "Hold the formed cell warm, then age at room temperature while open-circuit voltage is read.",
        "FBICRC 2021, Table 14",
        False,
        "formation_rack",
    ),
)


def unlocked_heat_steps() -> tuple[HeatStep, ...]:
    return tuple(step for step in HEAT_STEPS if not step.locked)
