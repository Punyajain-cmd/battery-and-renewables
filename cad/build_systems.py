"""Build STEP assemblies for cells, systems, recycling, and site equipment.

Cell, pack, and container sizes come from battery_mfg. The machine and
motor models are mechanism models, not tolerance drawings.
"""

from __future__ import annotations

import math
import sys
from pathlib import Path

import cadquery as cq

sys.path.insert(0, str(Path(__file__).resolve().parent))
from build_machines import OUT, Assembly, _frame  # noqa: E402

from battery_mfg.nfpp import EES_HOUSING_MM  # noqa: E402
from battery_mfg.recipe import BLADE_CAN_WALL_MM, BLADE_CELL_MM  # noqa: E402
from battery_mfg.stack import lfp_stack  # noqa: E402
from battery_mfg.systems import CONTAINER_MM, pack_cases  # noqa: E402


def _shell(model: Assembly, name: str, size: tuple[float, float, float], wall: float) -> None:
    outer = cq.Workplane("XY").box(*size, centered=False)
    inner = cq.Workplane("XY").box(size[0] - 2 * wall, size[1] - 2 * wall, size[2] - 2 * wall, centered=False).translate((wall, wall, wall))
    model.assy.add(outer.cut(inner), name=name)


def blade_cell() -> Assembly:
    model = Assembly("blade_cell")
    width, length, thick = BLADE_CELL_MM
    _shell(model, "can", (length, width, thick), BLADE_CAN_WALL_MM)
    stack = lfp_stack()["stack_mm"]
    model.box("electrode_stack", (10, 4, (thick - stack) / 2), (885, 110, stack))
    model.box("positive_terminal", (-6, 40, 3), (6, 38, 7.5))
    model.box("negative_terminal", (length, 40, 3), (6, 38, 7.5))
    return model


def nfpp_cell() -> Assembly:
    model = Assembly("nfpp_cell")
    length, height, thick = EES_HOUSING_MM
    _shell(model, "housing", (length, thick, height), 0.8)
    model.box("stack_a", (6, 2, 5), (283, 12.5, 90))
    model.box("stack_b", (6, 15.5, 5), (283, 12.5, 90))
    model.box("positive_terminal", (40, 8, height), (30, 14, 6))
    model.box("negative_terminal", (230, 8, height), (30, 14, 6))
    model.cylinder("vent", (150, 15, height), 8, 2)
    return model


def vehicle_pack() -> Assembly:
    model = Assembly("vehicle_pack")
    count = int(pack_cases()["400 V motor bus"]["series_cells"])
    width, length, thick = BLADE_CELL_MM
    span = count * thick
    model.box("tray", (-20, -20, -10), (span + 40, length + 40, 10))
    model.box("cooling_plate", (0, 0, 0), (span, length, 6))
    for index in range(count):
        model.box(f"cell_{index + 1:03d}", (index * thick, 0, 6), (thick, length, width))
    model.box("busbar_front", (0, -12, 50), (span, 8, 30))
    model.box("busbar_rear", (0, length + 4, 50), (span, 8, 30))
    model.box("cover", (-20, -20, 6 + width + 4), (span + 40, length + 40, 4))
    return model


def storage_rack_container() -> Assembly:
    model = Assembly("storage_container")
    length, depth, height = CONTAINER_MM
    _shell(model, "enclosure", (length, depth, height), 40)
    racks = 12
    pitch = (length - 900) / racks
    for index in range(racks):
        model.box(f"rack_{index + 1:02d}", (100 + index * pitch, 120, 80), (pitch - 30, depth - 240, height - 300))
    model.box("cooling_unit", (length - 760, 200, 80), (660, depth - 400, 1800))
    return model


def pack_loader() -> Assembly:
    model = Assembly("pack_loader")
    _frame(model, 2400, 1400)
    model.box("table", (200, 200, 80), (2000, 1000, 700))
    model.box("post_left", (100, 650, 80), (80, 100, 1800))
    model.box("post_right", (2220, 650, 80), (80, 100, 1800))
    model.box("beam", (100, 650, 1880), (2200, 100, 100))
    model.box("carriage", (1100, 600, 1500), (200, 200, 380))
    return model


def pack_tester() -> Assembly:
    model = Assembly("pack_tester")
    _frame(model, 1600, 1000)
    model.box("cabinet", (60, 100, 80), (500, 800, 1600))
    model.box("fixture", (700, 150, 80), (800, 700, 500))
    model.box("probe_head", (900, 400, 580), (400, 200, 80))
    return model


def discharge_station() -> Assembly:
    model = Assembly("discharge_station")
    _frame(model, 1400, 900)
    model.box("resistor_bank", (60, 100, 80), (400, 700, 900))
    for index in range(6):
        model.box(f"cell_slot_{index + 1}", (560 + index * 130, 150, 80), (100, 600, 200))
    return model


def shredder() -> Assembly:
    model = Assembly("shredder")
    _frame(model, 1400, 1000)
    model.box("housing", (200, 150, 300), (1000, 700, 600))
    model.box("hopper", (300, 250, 900), (800, 500, 400))
    model.cylinder("shaft_a", (150, 400, 600), 70, 1100, axis="x")
    model.cylinder("shaft_b", (150, 600, 600), 70, 1100, axis="x")
    model.box("drive", (0, 350, 450), (150, 300, 300))
    model.box("outlet", (450, 300, 80), (500, 400, 220))
    return model


def scrap_separator() -> Assembly:
    model = Assembly("scrap_separator")
    _frame(model, 2200, 900)
    model.box("screen_deck", (100, 150, 600), (1400, 600, 80))
    model.cylinder("magnet_drum", (1700, 750, 500), 180, 600, axis="y")
    for index, name in enumerate(("black_mass_bin", "copper_bin", "aluminum_bin")):
        model.box(name, (150 + index * 500, 200, 80), (400, 500, 300))
    return model


def incinerator() -> Assembly:
    model = Assembly("incinerator")
    _frame(model, 2000, 900)
    model.cylinder("chamber", (200, 450, 450), 320, 1200, axis="x")
    model.box("heat_exchanger", (1450, 200, 80), (450, 500, 700))
    model.cylinder("stack", (1675, 450, 780), 100, 900)
    return model


def eesm_motor() -> Assembly:
    model = Assembly("eesm_motor")
    stator = cq.Workplane("YZ").circle(125).circle(80).extrude(160)
    model.assy.add(stator, name="stator")
    model.cylinder("rotor", (0, 0, 0), 78, 160, axis="x")
    model.cylinder("shaft", (-80, 0, 0), 20, 320, axis="x")
    model.cylinder("exciter", (170, 0, 0), 50, 40, axis="x")
    for index in range(12):
        angle = 2 * math.pi * index / 12
        model.cylinder(f"winding_{index + 1:02d}", (-20, 100 * math.cos(angle), 100 * math.sin(angle)), 10, 200, axis="x")
    return model


def solar_row() -> Assembly:
    model = Assembly("solar_row")
    for index in range(6):
        panel = cq.Workplane("XY").box(1100, 2200, 35, centered=False).rotate((0, 0, 0), (1, 0, 0), 20)
        model.assy.add(panel.translate((index * 1150, 0, 800)), name=f"panel_{index + 1}")
    for index in range(4):
        model.box(f"post_{index + 1}", (100 + index * 2200, 1000, 0), (80, 80, 1150))
    return model


SYSTEM_BUILDERS = {
    "blade_cell": blade_cell,
    "nfpp_cell": nfpp_cell,
    "vehicle_pack": vehicle_pack,
    "storage_container": storage_rack_container,
    "pack_loader": pack_loader,
    "pack_tester": pack_tester,
    "discharge_station": discharge_station,
    "shredder": shredder,
    "scrap_separator": scrap_separator,
    "incinerator": incinerator,
    "eesm_motor": eesm_motor,
    "solar_row": solar_row,
}


def build_systems() -> list[Path]:
    written = []
    for name, builder in SYSTEM_BUILDERS.items():
        path = OUT / f"{name}.step"
        builder().save(path)
        written.append(path)
    return written


if __name__ == "__main__":
    paths = build_systems()
    print(f"Wrote {len(paths)} STEP assemblies to {OUT}")
