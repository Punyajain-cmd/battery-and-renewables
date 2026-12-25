"""Minimum prismatic LFP cell line: processes, parts, and machines.

The product is one sealed prismatic cell. The cell line receives powders,
foil, separator, electrolyte, and cans from the feedstock plants in
raw.py. This module does not add a pack line or a motor line.

Step yields stay in line.py. Vacuum drying, the short test, and the leak
test are required here and do not yet have their own yield numbers.
"""

from __future__ import annotations

from dataclasses import dataclass

from battery_mfg.line import baseline_steps


@dataclass(frozen=True)
class Process:
    order: int
    name: str
    line_step: str
    what: str
    machine_id: str
    in_dry_room: bool


@dataclass(frozen=True)
class Component:
    name: str
    kind: str
    keep: bool
    why: str


@dataclass(frozen=True)
class Machine:
    id: str
    name: str
    keep: bool
    copies: int
    must_have: str
    leave_off: str


PROCESSES: tuple[Process, ...] = (
    Process(
        1,
        "receive",
        "",
        "Accept LFP, graphite, foil, separator, electrolyte, and cans from the feedstock plants against the receiving windows. A failed lot does not enter the mixer.",
        "",
        False,
    ),
    Process(
        2,
        "mix cathode",
        "mix",
        "Disperse carbon-coated LFP, carbon black, and PVDF in NMP. Dose by mass. Pull bubbles out before the coater.",
        "mixer",
        False,
    ),
    Process(
        3,
        "mix anode",
        "mix",
        "Disperse graphite, CMC, and SBR in water. Dose by mass. No extra carbon black unless a finished anode fails the resistance check.",
        "mixer",
        False,
    ),
    Process(
        4,
        "coat cathode",
        "coat",
        "Meter cathode slurry through one slot die onto aluminum foil. Coat one side, dry, then coat the other side on the same coater.",
        "coater",
        False,
    ),
    Process(
        5,
        "dry cathode",
        "dry",
        "Drive NMP out of the cathode coat in the coater oven. Condense it from the exhaust. Roller-support the web from the dry side.",
        "coater",
        False,
    ),
    Process(
        6,
        "coat anode",
        "coat",
        "Meter anode slurry through one slot die onto copper foil. Coat one side, dry, then coat the other side on the anode coater.",
        "coater",
        False,
    ),
    Process(
        7,
        "dry anode",
        "dry",
        "Drive water out of the anode coat in the coater oven. Exhaust stays off the NMP still.",
        "coater",
        False,
    ),
    Process(
        8,
        "calender cathode",
        "calender",
        "Compress the dry cathode coat between two rolls to the thickness the cell design needs.",
        "calender",
        False,
    ),
    Process(
        9,
        "calender anode",
        "calender",
        "Compress the dry anode coat on its own rolls. Copper dust does not share a roll with the cathode.",
        "calender",
        False,
    ),
    Process(
        10,
        "slit",
        "slit",
        "Shear the wide rolls to cell width and leave the bare foil margin for the tab. Cathode and anode campaigns share one slitter only with a clean-down and a copper check on the next cathode edge.",
        "slitter",
        False,
    ),
    Process(
        11,
        "vacuum dry",
        "",
        "Heat the slit reels under vacuum and backfill with dry air so residual water does not meet the electrolyte. No yield number is assigned yet.",
        "vacuum_oven",
        False,
    ),
    Process(
        12,
        "stack",
        "stack",
        "Z-fold one separator web through cathode and anode sheets. The anode sheet is larger than the cathode on every edge. The separator is larger than the anode. Stops on the nest set the alignment.",
        "stacker",
        True,
    ),
    Process(
        13,
        "weld tabs",
        "weld",
        "Ultrasonic-weld the aluminum tab to the cathode foil margins and the copper tab to the anode foil margins, then weld each tab to its own terminal.",
        "ultrasonic_welder",
        True,
    ),
    Process(
        14,
        "insert",
        "weld",
        "Wrap the stack once so it cannot touch the can, and set it in the can under the cap.",
        "laser_welder",
        True,
    ),
    Process(
        15,
        "weld cap",
        "weld",
        "Laser-weld the cap to the can. The same laser later welds the fill plug. Argon shields the weld.",
        "laser_welder",
        True,
    ),
    Process(
        16,
        "short test",
        "",
        "Check isolation between the two terminals and from each terminal to the can. A shorted cell is not filled.",
        "",
        True,
    ),
    Process(
        17,
        "fill",
        "fill",
        "Evacuate the cell, meter the electrolyte through the fill port, and weld the plug with the cap laser. The dry-room hold is −50 °C.",
        "filler",
        True,
    ),
    Process(
        18,
        "leak test",
        "",
        "Pressure-decay test the sealed can before formation. No yield number is assigned yet.",
        "leak_tester",
        False,
    ),
    Process(
        19,
        "form",
        "form",
        "Charge and discharge the cell so the graphite builds a solid-electrolyte interface. The starting protocol is the published FBICRC ranges at 25 °C, charge window 2.5–3.65 V. This line has not confirmed those ranges.",
        "formation_channel",
        False,
    ),
    Process(
        20,
        "age",
        "age",
        "Rest the cell and read the voltage drift. The formation rack and its voltmeter do this. There is no second cycler.",
        "formation_channel",
        False,
    ),
    Process(
        21,
        "grade",
        "grade",
        "Measure capacity and resistance on the same channel design as formation. Ship only cells inside the grade window.",
        "formation_channel",
        False,
    ),
)


COMPONENTS: tuple[Component, ...] = (
    Component(
        "carbon-coated LFP",
        "in the cell",
        True,
        "Cathode host. Made on the LFP plant, then accepted against the powder window. The electrode balance uses 2.083 kg per started kWh.",
    ),
    Component(
        "carbon black",
        "in the cell",
        True,
        "Conductive network between LFP particles. LFP itself is a poor conductor. Planning coat: 3 wt% of the dry cathode.",
    ),
    Component(
        "PVDF",
        "in the cell",
        True,
        "Cathode binder. Holds the coat on the aluminum foil. Planning coat: 3 wt% of the dry cathode.",
    ),
    Component(
        "NMP",
        "process only",
        True,
        "Cathode solvent. Dried out of the coat and recovered. It is not a cell ingredient.",
    ),
    Component(
        "aluminum foil",
        "in the cell",
        True,
        "Cathode current collector. Aluminum stays passive at LFP potential. Copper would dissolve there.",
    ),
    Component(
        "graphite",
        "in the cell",
        True,
        "Anode host. Made on the graphite plant, then accepted against the anode window. The electrode balance uses 0.955 kg per started kWh at 360 mAh/g.",
    ),
    Component(
        "CMC",
        "in the cell",
        True,
        "Aqueous anode thickener and binder.",
    ),
    Component(
        "SBR",
        "in the cell",
        True,
        "Aqueous anode latex binder. CMC alone leaves a brittle coat.",
    ),
    Component(
        "water",
        "process only",
        True,
        "Anode solvent. Leaves in the anode oven.",
    ),
    Component(
        "copper foil",
        "in the cell",
        True,
        "Anode current collector. Copper does not alloy with lithium. Aluminum would.",
    ),
    Component(
        "polyethylene separator",
        "in the cell",
        True,
        "Porous electrical barrier between the coats. Ions pass; the two coats do not touch.",
    ),
    Component(
        "LiPF6 electrolyte",
        "in the cell",
        True,
        "Blended on site: 1 M LiPF6 in EC/EMC 3:7 by weight, plus 2 wt% VC. The salt is the bought feedstock.",
    ),
    Component(
        "aluminum can",
        "in the cell",
        True,
        "Prismatic body. Headspace stays in the can so formation gas does not need a degas punch.",
    ),
    Component(
        "cap, polymer seal, and vent",
        "in the cell",
        True,
        "Closes the can, isolates the terminals, and opens if pressure rises. A sealed can without a vent is not the design.",
    ),
    Component(
        "aluminum cathode tab",
        "in the cell",
        True,
        "Joins the cathode foil margins to the aluminum terminal.",
    ),
    Component(
        "copper anode tab",
        "in the cell",
        True,
        "Joins the anode foil margins to the copper terminal. No nickel tab.",
    ),
    Component(
        "polymer wrap",
        "in the cell",
        True,
        "One wrap so the stack cannot touch the can.",
    ),
    Component(
        "fill plug",
        "in the cell",
        True,
        "Closes the fill port after dosing. Welded by the cap laser.",
    ),
    Component(
        "argon",
        "process only",
        True,
        "Shield gas for the aluminum weld. Bought in cylinders. No air-separation plant.",
    ),
    Component(
        "anode carbon black",
        "in the cell",
        False,
        "Graphite already conducts. Add it only if a finished anode fails the resistance check.",
    ),
    Component(
        "nickel tab",
        "in the cell",
        False,
        "The anode tab is copper, welded to a copper terminal.",
    ),
    Component(
        "ceramic-coated separator",
        "in the cell",
        False,
        "Plain polyethylene is the ion barrier. A ceramic layer is a later safety add, bought as film if a heat test requires it.",
    ),
    Component(
        "nitrogen supply",
        "process only",
        False,
        "Dry air from the dehumidifier blankets the dry room, the vacuum oven, and the electrolyte tank.",
    ),
)


MACHINES: tuple[Machine, ...] = (
    Machine(
        "mixer",
        "planetary mixer",
        True,
        2,
        "Sealed vessel, slow planetary blade, fast disperser disk, load cells, vacuum port, discharge pipe with a magnet bar and a screen.",
        "Sack opener, heating jacket, and a second disperser. One vessel is cathode NMP. The other is anode water. Same drawings.",
    ),
    Machine(
        "coater",
        "slot-die coater with oven",
        True,
        2,
        "Unwind, one slot die, metering pump, roller-supported oven, rewind, bought thickness gauge. The cathode unit adds a condenser on the oven exhaust.",
        "Second die, comma bar, flotation air bars, and an in-line calender. Two passes put coat on both sides.",
    ),
    Machine(
        "calender",
        "two-roll calender",
        True,
        2,
        "Two steel rolls, set gap, unwind, and rewind. A cartridge heater in each roll, because PVDF yields when warm.",
        "Four-roll stack and a separate press for cut sheets. Cathode and anode do not share rolls.",
    ),
    Machine(
        "slitter",
        "shear slitter",
        True,
        1,
        "Paired shear knives, unwind, and a rewind for the strips. Knife positions are set and locked.",
        "Laser slitting and a second slitter. A clean-down and a copper check separate the campaigns.",
    ),
    Machine(
        "vacuum_oven",
        "vacuum oven",
        True,
        1,
        "Chamber, shelves, vacuum pump, heater, dry-air backfill.",
        "Nitrogen purge and a solvent condenser. The coater oven already took the solvent out.",
    ),
    Machine(
        "dehumidifier",
        "desiccant dehumidifier",
        True,
        1,
        "One desiccant wheel, process fan, regeneration heater, ducts, and a bought dew-point probe. One room holds stack, weld, insert, short test, and fill.",
        "A second humidity zone and a nitrogen makeup plant. The fill hold is −50 °C, the warm end of the published extra-dry band.",
    ),
    Machine(
        "stacker",
        "Z-fold stacker",
        True,
        1,
        "Separator unwind, cathode magazine, anode magazine, and a nest with mechanical stops.",
        "Camera, six-axis arm, and a separate notching press. The nest cuts sheets to length.",
    ),
    Machine(
        "ultrasonic_welder",
        "ultrasonic welder",
        True,
        1,
        "Generator, transducer, booster, horn, anvil, and clamp. Two nests: foil to tab, then tab to terminal.",
        "A second welder and an index table.",
    ),
    Machine(
        "laser_welder",
        "gantry laser welder",
        True,
        1,
        "Fiber laser, weld head, two-axis gantry, clamp, argon nozzle. The fume duct joins the dust collector. Two fixtures: cap seam and fill plug.",
        "A six-axis robot and a second laser.",
    ),
    Machine(
        "filler",
        "vacuum filler",
        True,
        1,
        "Electrolyte tank, dose piston, valves, vacuum pump, and one cell nest.",
        "A multi-nozzle manifold.",
    ),
    Machine(
        "formation_channel",
        "formation channel",
        True,
        1,
        "One bidirectional channel: source and sink current, a shunt, cell contacts, and a temperature sensor. Discharge into a resistor. Aging uses the same voltmeter on the rack.",
        "A separate grading cycler and a grid-tie inverter. More channels are copies of this board, and the copy count is not set.",
    ),
    Machine(
        "leak_tester",
        "pressure-decay tester",
        True,
        1,
        "A chamber and a pressure sensor around the sealed cell.",
        "A helium mass spectrometer.",
    ),
    Machine(
        "dust_collector",
        "dust collector",
        True,
        1,
        "One fan, one filter, and ducts from the mixers, calenders, slitter, and laser fume.",
        "A second collector on the coater. Cathode oven exhaust goes to the condenser and the still, not into this filter.",
    ),
    Machine(
        "nmp_still",
        "NMP still",
        True,
        1,
        "Column, reboiler, condenser, recovered-solvent tank, and residue tank. Feed is the coater condenser.",
        "A dryer column and molecular sieves, until a moisture check on the recovered NMP fails.",
    ),
    Machine(
        "lfp_kiln",
        "LFP kiln and jet mill",
        False,
        0,
        "",
        "Calcining and milling sit on the feedstock path, not on the cell floor.",
    ),
    Machine(
        "graphitization_furnace",
        "graphitization furnace",
        False,
        0,
        "",
        "A 3000 °C graphitizer sits on the feedstock path, not on the cell floor.",
    ),
    Machine(
        "foil_mill",
        "foil rolling mill",
        False,
        0,
        "",
        "Foil rolling and copper plating sit on the feedstock path, not on the cell floor.",
    ),
    Machine(
        "separator_line",
        "separator stretch line",
        False,
        0,
        "",
        "Separator extrusion and stretch sit on the feedstock path, not on the cell floor.",
    ),
    Machine(
        "electrolyte_plant",
        "electrolyte synthesis plant",
        False,
        0,
        "",
        "The blend tank sits on the feedstock path. LiPF6 salt is bought. Salt synthesis stays off this line.",
    ),
    Machine(
        "can_press",
        "can stamping line",
        False,
        0,
        "",
        "Can drawing sits on the feedstock path, not on the cell floor.",
    ),
    Machine(
        "nitrogen_generator",
        "nitrogen generator",
        False,
        0,
        "",
        "Dry air covers the room and the tanks. Argon for the laser comes in cylinders.",
    ),
    Machine(
        "winder",
        "electrode winder",
        False,
        0,
        "",
        "This cell is a Z-fold stack, so there is no jelly roll.",
    ),
    Machine(
        "pouch_former",
        "pouch former and degas punch",
        False,
        0,
        "",
        "The body is an aluminum can with headspace and a vent.",
    ),
    Machine(
        "notcher",
        "notching press",
        False,
        0,
        "",
        "The stacker nest cuts the sheet.",
    ),
    Machine(
        "ball_mill",
        "ball mill",
        False,
        0,
        "",
        "Incoming LFP is already at the D50 window. Milling it would leave that window.",
    ),
    Machine(
        "glovebox",
        "glovebox line",
        False,
        0,
        "",
        "One dry room is the atmosphere control from stack through fill.",
    ),
    Machine(
        "helium_tester",
        "helium leak detector",
        False,
        0,
        "",
        "Pressure decay is the leak test.",
    ),
    Machine(
        "grading_cycler",
        "separate grading cycler",
        False,
        0,
        "",
        "Grade on the formation channel.",
    ),
    Machine(
        "agv",
        "AGV and automated warehouse",
        False,
        0,
        "",
        "Rolls and cells move on carts. Storage is racks.",
    ),
    Machine(
        "ct_scanner",
        "CT scanner",
        False,
        0,
        "",
        "Alignment is the stacker stops. A short test and a leak test gate the cell.",
    ),
)


def processes() -> tuple[Process, ...]:
    return PROCESSES


def kept_components() -> tuple[Component, ...]:
    return tuple(component for component in COMPONENTS if component.keep)


def cell_components() -> tuple[Component, ...]:
    return tuple(
        component
        for component in COMPONENTS
        if component.keep and component.kind == "in the cell"
    )


def machines_to_build() -> tuple[Machine, ...]:
    return tuple(machine for machine in MACHINES if machine.keep)


def machine_design_count() -> int:
    return len(machines_to_build())


def machine_unit_count() -> int:
    return sum(machine.copies for machine in machines_to_build())


def uncovered_line_steps() -> tuple[str, ...]:
    covered = {process.line_step for process in PROCESSES if process.line_step}
    return tuple(step.name for step in baseline_steps() if step.name not in covered)
