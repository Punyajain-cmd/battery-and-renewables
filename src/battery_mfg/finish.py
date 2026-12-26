"""What the design has closed, and what still needs a measured lot.

A gate stays open when the number can only come from this line running.
The design does not invent that number.
"""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
STEP_DIR = ROOT / "cad" / "step"

# Cell-line machine ids that do not match the STEP filename.
STEP_ALIASES = {
    "mixer": "slurry_mixer",
    "formation_channel": "formation_rack",
}


@dataclass(frozen=True)
class Gate:
    name: str
    status: str
    why: str


CLOSED = (
    Gate("cell", "closed", "Prismatic LFP at $56.1/kWh. No nickel, cobalt, or rare earths."),
    Gate("storage alternative", "closed", "NFPP stays the second line, at $57.3/kWh."),
    Gate("motor", "closed", "Externally excited if the rotor can be cooled, otherwise induction."),
    Gate("cell line", "closed", "21 processes, 16 cell materials, 14 machine designs."),
    Gate("feedstock path", "closed", "23 steps from traded feedstocks to the materials the cell line receives."),
    Gate("NFPP feedstock path", "closed", "18 steps from iron phosphate, soda ash, phosphoric acid, glucose, and pitch to the NFPP cell-line materials. NaPF6 is bought."),
    Gate("machine models", "closed", "One editable STEP assembly for each machine design, including the NFPP and hard-carbon machines."),
    Gate("coat recipes", "closed", "Cathode 94/3/3 LFP, carbon black, PVDF. Anode 98/1/1 graphite, CMC, SBR."),
    Gate("electrolyte recipe", "closed", "1 M LiPF6 in EC/EMC 3:7 by weight, plus 2 wt% VC."),
    Gate("fill dew-point hold", "closed", "Design hold −50 °C, the warm end of the published extra-dry fill band."),
    Gate("formation start", "closed", "The published industrial formation example is the starting protocol."),
    Gate("cell bill", "closed", "Coat, foil, separator, electrolyte, and a geometric 0.3 mm can shell per started kWh. Tab and wrap masses stay off the bill."),
    Gate("NFPP planning recipe", "closed", "Cathode 97/1/0.1/1.9 NFPP, carbon black, CNT, PVDF. Anode 95/2/3 hard carbon, CMC, SBR. Both coats on aluminum foil."),
    Gate("NFPP electrolyte and fill", "closed", "1 M NaPF6 in EC/EMC 3:7 by weight, plus 1 wt% FEC. Dry-room hold −40 °C."),
    Gate("NFPP coat bill", "closed", "ChemSusChem coat masses per started kWh."),
    Gate("NFPP modeled cell bill", "closed", "EES 2025 Table 3 prismatic NFPP masses, including foil, separator, electrolyte, and 330 g housing, divided by 235.6 Wh. Modeled cell, not a measured cell."),
    Gate("NFPP cell line", "closed", "21 processes on the same 14 machine designs. Both electrodes use aluminum foil and aluminum tabs. Fill hold −40 °C."),
    Gate("NFPP receiving window", "closed", "CellEst capacity floor 128 mAh/g and $4.13/kg, plus the Gelon NFPP-A2 physical window. A Gelon 95 mAh/g lot still fails."),
    Gate("hard carbon receiving window", "closed", "CellEst capacity floor 325 mAh/g and $5.2/kg, plus the NHC-B1 physical window. A typical 324.6 mAh/g lot still fails."),
    Gate("precursor buy", "closed", "EES 2025 stoichiometric precursor masses for LFP, FePO4, NFPP, pitch hard carbon, and green coke, net of recoat. FePO4 inputs are scaled from the 0.91 kg Table S32 output."),
    Gate("cell material buy", "closed", "10 GWh planning buy of coats, foils, separator, electrolyte, and cans. LFP inactive masses come from the planning bill. NFPP foil, separator, electrolyte, and housing stay on the EES modeled bill. Tab and wrap stay off."),
)

OPEN = (
    Gate("line yield", "open", "The 90% split is a planning model. Replace it with counted cells."),
    Gate("LFP lot", "open", "On-site powder must pass the receiving window, including 154 mAh/g."),
    Gate("graphite lot", "open", "On-site graphite must pass the Xingyao window, including D50 14–18 µm."),
    Gate("heat setpoints", "open", "Starting temperatures are set. The lot locks each setpoint after it passes."),
    Gate("recipe confirmation", "open", "The planning recipes still have to coat, fill, and cycle on this line."),
    Gate("NFPP powder lot", "open", "On-site NFPP must reach the CellEst capacity of 128 mAh/g at or below $4.13/kg."),
    Gate("hard carbon lot", "open", "Hard carbon must reach the CellEst reference of 325 mAh/g at or below $5.2/kg."),
    Gate("NFPP cold and cycle", "open", "The first NFPP lot still has to be measured."),
)


def step_path(machine_id: str) -> Path:
    filename = STEP_ALIASES.get(machine_id, machine_id)
    return STEP_DIR / f"{filename}.step"


def missing_step_files(machine_ids: tuple[str, ...]) -> tuple[str, ...]:
    return tuple(machine_id for machine_id in machine_ids if not step_path(machine_id).is_file())
