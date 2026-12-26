"""Build one editable STEP assembly per machine on the raw-to-cell line.

Solids are CadQuery B-reps, exported as named assembly parts.
Dimensions are millimetres and come from battery_mfg.design where the
line has a planning size. These are mechanism models, not tolerance
drawings.
"""

from __future__ import annotations

import sys
from pathlib import Path

import cadquery as cq

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from battery_mfg.design import (  # noqa: E402
    CALENDER_FACE_MM,
    CALENDER_ROLL_DIAMETER_MM,
    COATER_FACE_MM,
    CU_DRUM_DIAMETER_MM,
    CU_DRUM_FACE_MM,
    GRAPHITIZER_BED_MM,
    LFP_CALCINER_LENGTH_MM,
    LFP_CALCINER_TUBE_ID_MM,
    MIXER_VESSEL_ID_MM,
    OVEN_ZONE_COUNT,
    OVEN_ZONE_LENGTH_MM,
    WEB_WIDTH_MM,
)

OUT = Path(__file__).resolve().parent / "step"


class Assembly:
    def __init__(self, name: str) -> None:
        self.name = name
        self.assy = cq.Assembly(name=name)

    def box(self, name: str, origin: tuple[float, float, float], size: tuple[float, float, float]) -> None:
        solid = cq.Workplane("XY").box(*size, centered=False).translate(origin)
        self.assy.add(solid, name=name)

    def cylinder(
        self,
        name: str,
        origin: tuple[float, float, float],
        radius: float,
        height: float,
        axis: str = "z",
    ) -> None:
        if axis == "z":
            solid = cq.Workplane("XY").circle(radius).extrude(height)
        elif axis == "y":
            solid = cq.Workplane("XZ").circle(radius).extrude(height)
        else:
            solid = cq.Workplane("YZ").circle(radius).extrude(height)
        self.assy.add(solid.translate(origin), name=name)

    def save(self, path: Path) -> None:
        path.parent.mkdir(parents=True, exist_ok=True)
        self.assy.save(str(path))


def _frame(model: Assembly, length: float, width: float, height: float = 80.0) -> None:
    model.box("base", (0, 0, 0), (length, width, height))


def fepo4_reactor() -> Assembly:
    model = Assembly("fepo4_reactor")
    _frame(model, 900, 900)
    model.cylinder("jacket", (450, 450, 80), 320, 700)
    model.cylinder("vessel", (450, 450, 140), 280, 620)
    model.cylinder("shaft", (450, 450, 760), 25, 280)
    model.box("impeller", (330, 430, 220), (240, 40, 16))
    model.box("dose_inlet", (700, 420, 700), (80, 60, 40))
    return model


def filter_press() -> Assembly:
    model = Assembly("filter_press")
    _frame(model, 1400, 500)
    model.box("head", (40, 80, 80), (60, 340, 420))
    for index in range(8):
        model.box(f"plate_{index + 1}", (140 + index * 90, 90, 120), (70, 320, 340))
    model.cylinder("tie_rod_a", (40, 120, 500), 12, 1100, axis="x")
    model.cylinder("tie_rod_b", (40, 380, 500), 12, 1100, axis="x")
    return model


def spray_dryer() -> Assembly:
    model = Assembly("spray_dryer")
    _frame(model, 1200, 1200)
    model.cylinder("chamber", (600, 600, 80), 420, 1400)
    model.cylinder("cone", (600, 600, 1480), 180, 360)
    model.box("air_heater", (40, 480, 200), (280, 240, 240))
    model.cylinder("cyclone", (1040, 600, 200), 120, 700)
    return model


def lfp_mixer() -> Assembly:
    model = Assembly("lfp_mixer")
    _frame(model, 800, 700)
    model.cylinder("bowl", (400, 350, 80), 260, 360)
    model.cylinder("blade_shaft", (400, 350, 440), 20, 220)
    model.box("lid", (140, 90, 400), (520, 520, 30))
    return model


def lfp_calciner() -> Assembly:
    model = Assembly("lfp_calciner")
    radius = LFP_CALCINER_TUBE_ID_MM / 2.0
    _frame(model, LFP_CALCINER_LENGTH_MM + 400, 700)
    model.cylinder("tube", (200, 350, 280), radius, LFP_CALCINER_LENGTH_MM, axis="x")
    model.cylinder("shell", (160, 350, 280), radius + 80, LFP_CALCINER_LENGTH_MM + 80, axis="x")
    model.box("gas_inlet", (80, 320, 250), (80, 60, 60))
    model.box("gas_outlet", (LFP_CALCINER_LENGTH_MM + 200, 320, 250), (80, 60, 60))
    model.box("heater_zone_1", (300, 80, 80), (500, 540, 40))
    model.box("heater_zone_2", (900, 80, 80), (500, 540, 40))
    model.box("heater_zone_3", (1500, 80, 80), (500, 540, 40))
    return model


def jet_mill() -> Assembly:
    model = Assembly("jet_mill")
    _frame(model, 900, 700)
    model.cylinder("mill_chamber", (320, 350, 80), 180, 280)
    model.cylinder("classifier", (320, 350, 360), 140, 220)
    model.cylinder("cyclone", (680, 350, 80), 110, 520)
    model.box("feed_hopper", (80, 250, 200), (160, 200, 260))
    return model


def coke_calciner() -> Assembly:
    model = Assembly("coke_calciner")
    _frame(model, 2200, 800)
    model.cylinder("kiln", (200, 400, 320), 220, 1800, axis="x")
    model.box("feed", (40, 300, 200), (160, 200, 240))
    model.box("discharge", (2000, 300, 80), (160, 200, 200))
    return model


def graphitizer() -> Assembly:
    model = Assembly("graphitizer")
    length, width, height = GRAPHITIZER_BED_MM
    _frame(model, length + 400, width + 400, 120)
    model.box("refractory_bed", (200, 200, 120), (length, width, height))
    model.box("electrode_a", (40, 200 + width / 2 - 40, 200), (160, 80, 80))
    model.box("electrode_b", (200 + length, 200 + width / 2 - 40, 200), (160, 80, 80))
    model.box("crucible", (360, 320, 220), (480, 360, 280))
    return model


def pitch_coater() -> Assembly:
    model = Assembly("pitch_coater")
    _frame(model, 800, 700)
    model.cylinder("heated_bowl", (400, 350, 80), 240, 320)
    model.cylinder("stirrer", (400, 350, 400), 18, 180)
    model.box("pitch_feed", (80, 280, 200), (140, 140, 180))
    return model


def carbonizer() -> Assembly:
    model = Assembly("carbonizer")
    _frame(model, 1800, 700)
    model.box("chamber", (200, 120, 80), (1400, 460, 520))
    model.box("door", (1600, 140, 120), (40, 420, 440))
    model.cylinder("gas_port", (240, 350, 600), 30, 80)
    return model


def leach_tank() -> Assembly:
    model = Assembly("leach_tank")
    _frame(model, 900, 800)
    model.cylinder("vessel", (450, 400, 80), 260, 520)
    model.cylinder("shaft", (450, 400, 600), 18, 180)
    model.box("lid", (180, 130, 560), (540, 540, 24))
    return model


def graphite_dryer() -> Assembly:
    model = Assembly("graphite_dryer")
    _frame(model, 1200, 700)
    model.box("oven", (80, 80, 80), (1040, 540, 480))
    model.box("tray", (140, 140, 160), (900, 420, 20))
    return model


def al_melt() -> Assembly:
    model = Assembly("al_melt")
    _frame(model, 1400, 1000)
    model.box("furnace", (200, 150, 80), (1000, 700, 700))
    model.box("crucible", (360, 280, 180), (680, 440, 480))
    model.box("lid", (200, 150, 780), (1000, 700, 60))
    return model


def twin_roll_caster() -> Assembly:
    model = Assembly("twin_roll_caster")
    _frame(model, 1200, 900)
    model.cylinder("roll_upper", (600, 200, 520), 180, 500, axis="y")
    model.cylinder("roll_lower", (600, 200, 280), 180, 500, axis="y")
    model.box("tundish", (200, 300, 620), (280, 300, 160))
    return model


def foil_mill() -> Assembly:
    model = Assembly("foil_mill")
    _frame(model, 1600, 900)
    model.cylinder("work_roll_upper", (800, 190, 560), 120, 520, axis="y")
    model.cylinder("work_roll_lower", (800, 190, 320), 120, 520, axis="y")
    model.cylinder("backup_upper", (800, 190, 760), 180, 520, axis="y")
    model.cylinder("backup_lower", (800, 190, 120), 180, 520, axis="y")
    model.cylinder("unwind", (220, 210, 360), 140, 480, axis="y")
    model.cylinder("rewind", (1380, 210, 360), 140, 480, axis="y")
    return model


def al_anneal() -> Assembly:
    model = Assembly("al_anneal")
    _frame(model, 1600, 800)
    model.box("furnace", (120, 100, 80), (1360, 600, 640))
    model.cylinder("coil", (800, 220, 280), 180, 360, axis="y")
    return model


def cu_drum() -> Assembly:
    model = Assembly("cu_drum")
    radius = CU_DRUM_DIAMETER_MM / 2.0
    _frame(model, CU_DRUM_DIAMETER_MM + 400, CU_DRUM_FACE_MM + 400)
    model.box("tank", (80, 80, 80), (CU_DRUM_DIAMETER_MM + 240, CU_DRUM_FACE_MM + 240, radius))
    model.cylinder(
        "titanium_drum",
        (200 + radius, 200, 80 + radius),
        radius,
        CU_DRUM_FACE_MM,
        axis="y",
    )
    model.box("anode", (160, 160, 100), (80, CU_DRUM_FACE_MM, radius))
    model.cylinder("rewind", (CU_DRUM_DIAMETER_MM + 280, 200, 400), 80, 200, axis="y")
    return model


def cu_anneal() -> Assembly:
    model = Assembly("cu_anneal")
    _frame(model, 1400, 800)
    model.box("furnace", (100, 100, 80), (1200, 600, 560))
    model.cylinder("coil", (700, 240, 260), 160, 320, axis="y")
    model.box("gas_port", (40, 360, 400), (60, 80, 60))
    return model


def separator_extruder() -> Assembly:
    model = Assembly("separator_extruder")
    _frame(model, 1800, 700)
    model.cylinder("barrel", (120, 350, 280), 70, 900, axis="x")
    model.box("die", (1020, 250, 220), (80, 200, 120))
    model.cylinder("chill_roll", (1280, 180, 280), 140, WEB_WIDTH_MM + 40, axis="y")
    model.box("hopper", (160, 280, 350), (160, 140, 200))
    return model


def separator_stretch() -> Assembly:
    model = Assembly("separator_stretch")
    _frame(model, 2400, 800)
    model.box("anneal_oven", (80, 80, 80), (700, 640, 420))
    model.box("stretch_oven", (860, 80, 80), (900, 640, 420))
    model.cylinder("infeed", (200, 250, 280), 60, WEB_WIDTH_MM, axis="y")
    model.cylinder("outfeed", (2100, 250, 280), 60, WEB_WIDTH_MM, axis="y")
    return model


def can_press() -> Assembly:
    model = Assembly("can_press")
    _frame(model, 1000, 800, 120)
    model.box("bed", (200, 150, 120), (600, 500, 80))
    model.box("ram", (320, 250, 520), (360, 300, 80))
    model.cylinder("punch", (500, 400, 280), 70, 240)
    model.box("die", (400, 300, 200), (200, 200, 80))
    return model


def electrolyte_blender() -> Assembly:
    model = Assembly("electrolyte_blender")
    _frame(model, 800, 700)
    model.cylinder("tank", (400, 350, 80), 240, 480)
    model.cylinder("shaft", (400, 350, 560), 16, 160)
    model.box("dry_air_inlet", (620, 320, 480), (60, 60, 40))
    return model


def slurry_mixer() -> Assembly:
    model = Assembly("slurry_mixer")
    radius = MIXER_VESSEL_ID_MM / 2.0
    _frame(model, 900, 800)
    model.cylinder("vessel", (450, 400, 80), radius, 520)
    model.cylinder("planetary_shaft", (450, 400, 600), 22, 240)
    model.cylinder("disperser_shaft", (450, 400, 600), 12, 280)
    model.box("discharge", (640, 370, 120), (80, 60, 40))
    return model


def coater() -> Assembly:
    model = Assembly("coater")
    oven_length = OVEN_ZONE_COUNT * OVEN_ZONE_LENGTH_MM
    _frame(model, oven_length + 1400, COATER_FACE_MM + 300)
    model.cylinder("unwind", (200, 150, 280), 120, COATER_FACE_MM, axis="y")
    model.box("slot_die", (480, 140, 300), (80, COATER_FACE_MM, 60))
    model.cylinder("backup_roll", (520, 150, 220), 80, COATER_FACE_MM, axis="y")
    for index in range(OVEN_ZONE_COUNT):
        x = 700 + index * OVEN_ZONE_LENGTH_MM
        model.box(
            f"oven_zone_{index + 1}",
            (x, 80, 80),
            (OVEN_ZONE_LENGTH_MM - 20, COATER_FACE_MM + 140, 520),
        )
    model.cylinder("rewind", (oven_length + 1100, 150, 280), 120, COATER_FACE_MM, axis="y")
    return model


def calender() -> Assembly:
    model = Assembly("calender")
    radius = CALENDER_ROLL_DIAMETER_MM / 2.0
    _frame(model, 1800, CALENDER_FACE_MM + 400, 140)
    model.cylinder(
        "roll_upper",
        (900, 200, 140 + radius + 8),
        radius,
        CALENDER_FACE_MM,
        axis="y",
    )
    model.cylinder("roll_lower", (900, 200, 140 + radius), radius, CALENDER_FACE_MM, axis="y")
    model.box("hydraulic_left", (820, 40, 140), (160, 120, 520))
    model.box("hydraulic_right", (820, 240 + CALENDER_FACE_MM, 140), (160, 120, 520))
    model.cylinder("unwind", (240, 200, 360), 110, CALENDER_FACE_MM, axis="y")
    model.cylinder("rewind", (1560, 200, 360), 110, CALENDER_FACE_MM, axis="y")
    return model


def slitter() -> Assembly:
    model = Assembly("slitter")
    _frame(model, 1400, WEB_WIDTH_MM + 300)
    model.cylinder("unwind", (200, 150, 260), 100, WEB_WIDTH_MM, axis="y")
    model.cylinder("knife_shaft_upper", (700, 150, 300), 50, WEB_WIDTH_MM, axis="y")
    model.cylinder("knife_shaft_lower", (700, 150, 200), 50, WEB_WIDTH_MM, axis="y")
    model.cylinder("rewind", (1160, 150, 260), 100, WEB_WIDTH_MM, axis="y")
    return model


def vacuum_oven() -> Assembly:
    model = Assembly("vacuum_oven")
    _frame(model, 1200, 900)
    model.box("chamber", (80, 80, 80), (900, 740, 700))
    model.box("door", (980, 100, 120), (40, 700, 620))
    model.cylinder("vacuum_port", (200, 450, 780), 30, 60)
    model.box("shelf", (140, 140, 280), (760, 620, 16))
    return model


def dehumidifier() -> Assembly:
    model = Assembly("dehumidifier")
    _frame(model, 1400, 800)
    model.cylinder("desiccant_wheel", (400, 340, 280), 260, 120, axis="y")
    model.box("process_fan", (760, 280, 160), (220, 240, 240))
    model.box("regen_heater", (1040, 280, 160), (240, 240, 200))
    return model


def stacker() -> Assembly:
    model = Assembly("stacker")
    _frame(model, 1200, 800)
    model.cylinder("separator_unwind", (180, 250, 280), 70, WEB_WIDTH_MM, axis="y")
    model.box("cathode_magazine", (400, 220, 80), (180, 360, 240))
    model.box("anode_magazine", (640, 220, 80), (180, 360, 240))
    model.box("nest", (900, 240, 80), (220, 320, 40))
    return model


def ultrasonic_welder() -> Assembly:
    model = Assembly("ultrasonic_welder")
    _frame(model, 700, 500)
    model.box("generator", (40, 40, 80), (220, 180, 160))
    model.cylinder("transducer", (420, 250, 280), 28, 140)
    model.box("horn", (390, 220, 180), (60, 60, 100))
    model.box("anvil", (370, 200, 120), (100, 100, 40))
    return model


def laser_welder() -> Assembly:
    model = Assembly("laser_welder")
    _frame(model, 1200, 800)
    model.box("source", (40, 40, 80), (280, 220, 200))
    model.box("gantry_beam", (200, 80, 520), (800, 60, 60))
    model.box("head", (520, 60, 360), (80, 80, 160))
    model.box("fixture", (420, 280, 80), (280, 240, 60))
    return model


def filler() -> Assembly:
    model = Assembly("filler")
    _frame(model, 800, 600)
    model.cylinder("electrolyte_tank", (180, 300, 80), 90, 280)
    model.cylinder("dose_piston", (420, 300, 200), 30, 180)
    model.box("nest", (560, 180, 80), (180, 240, 40))
    model.cylinder("vacuum_pump", (180, 80, 80), 50, 80)
    return model


def formation_rack() -> Assembly:
    model = Assembly("formation_rack")
    _frame(model, 1200, 600)
    model.box("channel", (40, 40, 80), (240, 200, 180))
    for row in range(3):
        model.box(f"shelf_{row + 1}", (340, 60, 80 + row * 140), (800, 480, 16))
    return model


def leak_tester() -> Assembly:
    model = Assembly("leak_tester")
    _frame(model, 600, 500)
    model.box("chamber", (80, 60, 80), (440, 380, 280))
    model.box("lid", (80, 60, 360), (440, 380, 24))
    return model


def dust_collector() -> Assembly:
    model = Assembly("dust_collector")
    _frame(model, 800, 600)
    model.box("filter_house", (80, 80, 80), (420, 440, 640))
    model.cylinder("fan", (620, 260, 200), 90, 80, axis="y")
    return model


def sand_mill() -> Assembly:
    model = Assembly("sand_mill")
    _frame(model, 1100, 700)
    model.cylinder("mill_chamber", (280, 350, 180), 140, 520, axis="x")
    model.cylinder("shaft", (240, 350, 180), 22, 600, axis="x")
    model.box("media_charge", (300, 250, 80), (400, 200, 80))
    model.cylinder("feed_tank", (860, 350, 80), 140, 360)
    return model


def nfpp_mixer() -> Assembly:
    model = Assembly("nfpp_mixer")
    _frame(model, 800, 700)
    model.cylinder("bowl", (400, 350, 80), 260, 360)
    model.cylinder("blade_shaft", (400, 350, 440), 20, 220)
    model.box("lid", (140, 90, 400), (520, 520, 30))
    return model


def nfpp_calciner() -> Assembly:
    model = Assembly("nfpp_calciner")
    radius = LFP_CALCINER_TUBE_ID_MM / 2.0
    _frame(model, LFP_CALCINER_LENGTH_MM + 400, 700)
    model.cylinder("tube", (200, 350, 280), radius, LFP_CALCINER_LENGTH_MM, axis="x")
    model.cylinder("shell", (160, 350, 280), radius + 80, LFP_CALCINER_LENGTH_MM + 80, axis="x")
    model.box("gas_inlet", (80, 320, 250), (80, 60, 60))
    model.box("gas_outlet", (LFP_CALCINER_LENGTH_MM + 200, 320, 250), (80, 60, 60))
    model.box("heater_zone_1", (300, 80, 80), (500, 540, 40))
    model.box("heater_zone_2", (900, 80, 80), (500, 540, 40))
    model.box("heater_zone_3", (1500, 80, 80), (500, 540, 40))
    return model


def hc_oxidizer() -> Assembly:
    model = Assembly("hc_oxidizer")
    _frame(model, 1400, 800)
    model.box("oven", (80, 80, 80), (1240, 640, 520))
    model.box("tray", (140, 140, 160), (1100, 520, 20))
    model.cylinder("air_inlet", (200, 400, 600), 40, 80)
    return model


def hc_carbonizer() -> Assembly:
    model = Assembly("hc_carbonizer")
    _frame(model, 2200, 800)
    model.cylinder("kiln", (200, 400, 320), 220, 1800, axis="x")
    model.box("feed", (40, 300, 200), (160, 200, 240))
    model.box("discharge", (2000, 300, 80), (160, 200, 200))
    model.box("gas_hood", (1800, 220, 520), (200, 360, 80))
    return model


def nmp_still() -> Assembly:
    model = Assembly("nmp_still")
    _frame(model, 1000, 700)
    model.cylinder("column", (280, 350, 80), 90, 900)
    model.cylinder("reboiler", (280, 350, 80), 140, 180)
    model.cylinder("condenser", (280, 350, 980), 70, 160)
    model.cylinder("receiver", (680, 350, 80), 110, 280)
    return model


BUILDERS = {
    "fepo4_reactor": fepo4_reactor,
    "filter_press": filter_press,
    "spray_dryer": spray_dryer,
    "lfp_mixer": lfp_mixer,
    "lfp_calciner": lfp_calciner,
    "jet_mill": jet_mill,
    "coke_calciner": coke_calciner,
    "graphitizer": graphitizer,
    "pitch_coater": pitch_coater,
    "carbonizer": carbonizer,
    "leach_tank": leach_tank,
    "graphite_dryer": graphite_dryer,
    "al_melt": al_melt,
    "twin_roll_caster": twin_roll_caster,
    "foil_mill": foil_mill,
    "al_anneal": al_anneal,
    "cu_drum": cu_drum,
    "cu_anneal": cu_anneal,
    "separator_extruder": separator_extruder,
    "separator_stretch": separator_stretch,
    "can_press": can_press,
    "electrolyte_blender": electrolyte_blender,
    "slurry_mixer": slurry_mixer,
    "coater": coater,
    "calender": calender,
    "slitter": slitter,
    "vacuum_oven": vacuum_oven,
    "dehumidifier": dehumidifier,
    "stacker": stacker,
    "ultrasonic_welder": ultrasonic_welder,
    "laser_welder": laser_welder,
    "filler": filler,
    "formation_rack": formation_rack,
    "leak_tester": leak_tester,
    "dust_collector": dust_collector,
    "nmp_still": nmp_still,
    "sand_mill": sand_mill,
    "nfpp_mixer": nfpp_mixer,
    "nfpp_calciner": nfpp_calciner,
    "hc_oxidizer": hc_oxidizer,
    "hc_carbonizer": hc_carbonizer,
}


def build_all() -> list[Path]:
    written = []
    for machine_id, builder in BUILDERS.items():
        path = OUT / f"{machine_id}.step"
        builder().save(path)
        written.append(path)
    return written


if __name__ == "__main__":
    paths = build_all()
    print(f"Wrote {len(paths)} STEP assemblies to {OUT}")
