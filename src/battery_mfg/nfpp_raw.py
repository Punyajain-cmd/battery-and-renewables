"""Feedstock path for the NFPP | hard-carbon storage line.

Iron phosphate, aluminum foil, separator, and cans reuse the LFP plants.
The NFPP powder route follows the industrial sand-mill, spray-dry, and
calcine path described for NFPP in Voß et al., EES 2025, SI. Hard carbon
follows the pitch pre-oxidation and carbonization path in the same SI.
NaPF6 salt is bought. Heat setpoints stay unlocked.
"""

from __future__ import annotations

from battery_mfg.heat import HeatStep
from battery_mfg.raw import RawStep

NFPP_RAW_STEPS: tuple[RawStep, ...] = (
    RawStep(1, "precipitate iron phosphate", "fepo4_reactor", "iron sulfate, phosphoric acid", "FePO4 slurry"),
    RawStep(2, "filter and wash iron phosphate", "filter_press", "FePO4 slurry", "washed cake"),
    RawStep(3, "dry iron phosphate", "spray_dryer", "washed cake", "FePO4 powder"),
    RawStep(4, "sand-mill NFPP slurry", "sand_mill", "FePO4, Na2CO3, H3PO4, glucose, water", "NFPP slurry"),
    RawStep(5, "spray-dry NFPP precursor", "spray_dryer", "NFPP slurry", "NFPP precursor"),
    RawStep(6, "calcine NFPP", "nfpp_calciner", "NFPP precursor", "NFPP/C"),
    RawStep(7, "mill NFPP to powder", "jet_mill", "NFPP/C", "cathode powder"),
    RawStep(8, "pre-oxidize pitch", "hc_oxidizer", "petroleum or coal-tar pitch", "oxidized pitch"),
    RawStep(9, "carbonize hard carbon", "hc_carbonizer", "oxidized pitch", "hard carbon"),
    RawStep(10, "mill hard carbon", "jet_mill", "hard carbon", "anode powder"),
    RawStep(11, "melt aluminum", "al_melt", "aluminum ingot", "melt"),
    RawStep(12, "cast aluminum strip", "twin_roll_caster", "melt", "cast strip"),
    RawStep(13, "roll foil and can sheet", "foil_mill", "cast strip", "foil and sheet"),
    RawStep(14, "anneal aluminum foil", "al_anneal", "foil", "collector foil"),
    RawStep(15, "extrude separator precursor", "separator_extruder", "polyethylene", "precursor film"),
    RawStep(16, "anneal and stretch separator", "separator_stretch", "precursor film", "separator"),
    RawStep(17, "draw the can and cap", "can_press", "aluminum sheet", "can and cap"),
    RawStep(18, "blend electrolyte", "electrolyte_blender", "NaPF6, carbonates, FEC", "electrolyte"),
)

NFPP_HEAT_STEPS: tuple[HeatStep, ...] = (
    HeatStep(
        1,
        "NFPP spray dry",
        "inlet 180–250 °C, outlet about 80 °C",
        "air",
        "Dry the sand-milled slurry to a precursor powder. Published examples sit at inlet 180 °C or 250 °C.",
        "Lab spray-dry route, 180 °C / 80 °C; patent CN118083938A example, 250 °C / 80 °C",
        False,
        "spray_dryer",
    ),
    HeatStep(
        2,
        "NFPP calcination",
        "500–700 °C",
        "inert",
        "Convert the precursor to NFPP/C. A published 550 °C / 14 h example and a 500 °C / 10 h argon example sit in this band. The lot sweep starts at 550 °C.",
        "Patent CN118083938A, 550 °C / 14 h; lab spray-dry route, 500 °C / 10 h Ar; industrial band 550–700 °C",
        False,
        "nfpp_calciner",
    ),
    HeatStep(
        3,
        "hard-carbon pre-oxidation",
        "100–300 °C",
        "air or oxygen",
        "Cross-link pitch so the later carbonization stays solid-state and forms closed pores.",
        "Voß et al., EES 2025, SI Figure S2, pitch hard-carbon path",
        False,
        "hc_oxidizer",
    ),
    HeatStep(
        4,
        "hard-carbon carbonization",
        "1000–1500 °C",
        "inert",
        "Carbonize the oxidized pitch to hard carbon. The SI overview also lists 900–1600 °C.",
        "Voß et al., EES 2025, SI, carbonization of thermosetting or pre-oxidized precursors",
        False,
        "hc_carbonizer",
    ),
)


def nfpp_machine_ids() -> tuple[str, ...]:
    return tuple(dict.fromkeys(step.machine_id for step in NFPP_RAW_STEPS))


def unlocked_nfpp_heat_steps() -> tuple[HeatStep, ...]:
    return tuple(step for step in NFPP_HEAT_STEPS if not step.locked)
