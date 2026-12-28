"""Minimum prismatic NFPP cell line.

The storage line uses the same 14 machine designs as the LFP line.
Both electrodes coat aluminum foil. Copper foil, the copper drum, and
the copper anode tab stay off this line. The dry-room fill hold is
−40 °C. Formation starts from the conventional ChemSusChem protocol.
"""

from __future__ import annotations

from battery_mfg.process import MACHINES, Component, Machine, Process

NFPP_PROCESSES: tuple[Process, ...] = (
    Process(
        1,
        "receive",
        "",
        "Accept NFPP, hard carbon, aluminum foil, separator, electrolyte, and cans against the receiving windows. A failed lot does not enter the mixer.",
        "",
        False,
    ),
    Process(
        2,
        "mix cathode",
        "mix",
        "Disperse NFPP, carbon black, CNT, and PVDF in NMP. Dose by mass. Pull bubbles out before the coater.",
        "mixer",
        False,
    ),
    Process(
        3,
        "mix anode",
        "mix",
        "Disperse hard carbon, CMC, and SBR in water. Dose by mass.",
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
        "Drive NMP out of the cathode coat in the coater oven. Condense it from the exhaust.",
        "coater",
        False,
    ),
    Process(
        6,
        "coat anode",
        "coat",
        "Meter anode slurry through one slot die onto aluminum foil. Coat one side, dry, then coat the other side on the anode coater.",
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
        "Compress the dry anode coat on its own rolls. The anode foil is aluminum, so copper dust is not on this line.",
        "calender",
        False,
    ),
    Process(
        10,
        "slit",
        "slit",
        "Shear the wide rolls to cell width and leave the bare foil margin for the tab. Both electrodes are aluminum, so the slitter does not need a copper clean-down.",
        "slitter",
        False,
    ),
    Process(
        11,
        "vacuum dry",
        "",
        "Heat the slit reels under vacuum and backfill with dry air so residual water does not meet the electrolyte.",
        "vacuum_oven",
        False,
    ),
    Process(
        12,
        "stack",
        "stack",
        "Z-fold one separator web through cathode and anode sheets.",
        "stacker",
        True,
    ),
    Process(
        13,
        "weld tabs",
        "weld",
        "Ultrasonic-weld an aluminum tab to each electrode's foil margins, then weld each tab to its terminal.",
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
        "Evacuate the cell, meter the electrolyte through the fill port, and weld the plug. The dry-room hold is −40 °C.",
        "filler",
        True,
    ),
    Process(
        18,
        "leak test",
        "",
        "Pressure-decay test the sealed can before formation.",
        "leak_tester",
        False,
    ),
    Process(
        19,
        "form",
        "form",
        "Rest 24 h, charge at 0.1C to 1.80 V, then at 0.2C to 3.10 V. This is the conventional ChemSusChem start. This line has not confirmed it.",
        "formation_channel",
        False,
    ),
    Process(
        20,
        "age",
        "age",
        "Age at least 24 h and read the voltage drift on the formation channel.",
        "formation_channel",
        False,
    ),
    Process(
        21,
        "grade",
        "grade",
        "Measure capacity and resistance on the same channel design as formation.",
        "formation_channel",
        False,
    ),
)

NFPP_COMPONENTS: tuple[Component, ...] = (
    Component("NFPP", "in the cell", True, "Cathode host. Made on the NFPP plant, then accepted against the NFPP window."),
    Component("carbon black", "in the cell", True, "Cathode conductor. Planning coat: 1 wt% of the dry cathode."),
    Component("CNT", "in the cell", True, "Cathode conductor. Planning coat: 0.1 wt% of the dry cathode."),
    Component("PVDF", "in the cell", True, "Cathode binder. Planning coat: 1.9 wt% of the dry cathode."),
    Component("NMP", "process only", True, "Cathode solvent. Dried out of the coat and recovered."),
    Component("aluminum foil", "in the cell", True, "Current collector on both electrodes. Sodium does not require copper."),
    Component("hard carbon", "in the cell", True, "Anode host. Made from pitch, then accepted against the hard-carbon window."),
    Component("CMC", "in the cell", True, "Aqueous anode thickener and binder."),
    Component("SBR", "in the cell", True, "Aqueous anode latex binder."),
    Component("water", "process only", True, "Anode solvent. Leaves in the anode oven."),
    Component("polyethylene separator", "in the cell", True, "Porous electrical barrier between the coats."),
    Component("NaPF6 electrolyte", "in the cell", True, "1 M NaPF6 in EC/EMC 3:7 by weight, plus 1 wt% FEC. The salt is bought."),
    Component("aluminum can", "in the cell", True, "Prismatic body."),
    Component("cap, polymer seal, and vent", "in the cell", True, "Closes the can, isolates the terminals, and opens if pressure rises."),
    Component("aluminum cathode tab", "in the cell", True, "Joins the cathode foil margins to the terminal."),
    Component("aluminum anode tab", "in the cell", True, "Joins the anode foil margins to the terminal. No copper tab."),
    Component("polymer wrap", "in the cell", True, "One wrap so the stack cannot touch the can."),
    Component("fill plug", "in the cell", True, "Closes the fill port after dosing."),
    Component("argon", "process only", True, "Shield gas for the aluminum weld."),
    Component("copper foil", "in the cell", False, "Sodium does not require a copper anode collector."),
    Component("copper anode tab", "in the cell", False, "The anode tab is aluminum on this line."),
    Component("nickel tab", "in the cell", False, "Neither electrode uses a nickel tab."),
)

def _nfpp_machine(machine: Machine) -> Machine:
    notes = {
        "slitter": (
            machine.must_have,
            "Laser slitting and a second slitter. Both electrodes are aluminum, so the campaigns do not need a copper clean-down.",
        ),
        "dehumidifier": (
            machine.must_have,
            "A second humidity zone and a nitrogen makeup plant. The fill hold is −40 °C.",
        ),
        "lfp_kiln": (
            "",
            "NFPP calcining and milling sit on the feedstock path, not on the cell floor.",
        ),
        "graphitization_furnace": (
            "",
            "Pitch carbonization sits on the feedstock path, not on the cell floor.",
        ),
        "foil_mill": (
            "",
            "Aluminum foil rolling sits on the feedstock path. Copper plating is not on this line.",
        ),
        "electrolyte_plant": (
            "",
            "The blend tank sits on the feedstock path. NaPF6 salt is bought. Salt synthesis stays off this line.",
        ),
        "ball_mill": (
            "",
            "Incoming NFPP is already at the D50 window. Milling it would leave that window.",
        ),
    }
    if machine.id not in notes:
        return machine
    must_have, leave_off = notes[machine.id]
    renamed = {
        "lfp_kiln": ("nfpp_calciner", "NFPP calciner"),
        "graphitization_furnace": ("hc_carbonizer", "hard-carbon carbonizer"),
    }
    machine_id, name = renamed.get(machine.id, (machine.id, machine.name))
    return Machine(machine_id, name, machine.keep, machine.copies, must_have, leave_off)


NFPP_MACHINES: tuple[Machine, ...] = tuple(_nfpp_machine(machine) for machine in MACHINES)


def nfpp_cell_components() -> tuple[Component, ...]:
    return tuple(
        component
        for component in NFPP_COMPONENTS
        if component.keep and component.kind == "in the cell"
    )


def nfpp_machine_design_count() -> int:
    return len(tuple(machine for machine in NFPP_MACHINES if machine.keep))
