"""Raw feedstock to a graded prismatic LFP cell.

The cell line in process.py still describes electrode making through
grade. This module adds the plants that turn traded feedstocks into the
powders, foils, separator, can, and blended electrolyte.

LiPF6 salt is a bought feedstock. Its synthesis is left off this line.
Graphite purification is a named step; the leach recipe is not part of
the machine design.
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class RawStep:
    order: int
    name: str
    machine_id: str
    feedstock: str
    product: str


RAW_STEPS: tuple[RawStep, ...] = (
    RawStep(1, "precipitate iron phosphate", "fepo4_reactor", "iron sulfate, phosphoric acid", "FePO4 slurry"),
    RawStep(2, "filter and wash iron phosphate", "filter_press", "FePO4 slurry", "washed cake"),
    RawStep(3, "dry iron phosphate", "spray_dryer", "washed cake", "FePO4 powder"),
    RawStep(4, "mix LFP precursor", "lfp_mixer", "FePO4, Li2CO3, glucose", "precursor"),
    RawStep(5, "calcine LFP", "lfp_calciner", "precursor", "LiFePO4/C"),
    RawStep(6, "mill LFP to the D50 window", "jet_mill", "LiFePO4/C", "cathode powder"),
    RawStep(7, "calcine coke", "coke_calciner", "green coke", "calcined coke"),
    RawStep(8, "mill coke", "jet_mill", "calcined coke", "milled coke"),
    RawStep(9, "graphitize", "graphitizer", "milled coke", "graphite"),
    RawStep(10, "coat graphite with pitch", "pitch_coater", "graphite, coal tar pitch", "coated graphite"),
    RawStep(11, "carbonize the pitch coat", "carbonizer", "coated graphite", "carbon-coated graphite"),
    RawStep(12, "purify graphite", "leach_tank", "carbon-coated graphite", "washed graphite"),
    RawStep(13, "dry graphite", "graphite_dryer", "washed graphite", "anode powder"),
    RawStep(14, "melt aluminum", "al_melt", "aluminum ingot", "melt"),
    RawStep(15, "cast aluminum strip", "twin_roll_caster", "melt", "cast strip"),
    RawStep(16, "roll foil and can sheet", "foil_mill", "cast strip", "foil and sheet"),
    RawStep(17, "anneal aluminum foil", "al_anneal", "foil", "cathode foil"),
    RawStep(18, "plate copper foil", "cu_drum", "copper cathode", "copper foil"),
    RawStep(19, "anneal copper foil", "cu_anneal", "copper foil", "anode foil"),
    RawStep(20, "extrude separator precursor", "separator_extruder", "polyethylene", "precursor film"),
    RawStep(21, "anneal and stretch separator", "separator_stretch", "precursor film", "separator"),
    RawStep(22, "draw the can and cap", "can_press", "aluminum sheet", "can and cap"),
    RawStep(23, "blend electrolyte", "electrolyte_blender", "LiPF6, carbonates, additive", "electrolyte"),
)


def machine_ids() -> tuple[str, ...]:
    return tuple(dict.fromkeys(step.machine_id for step in RAW_STEPS))
