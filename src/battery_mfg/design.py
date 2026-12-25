"""Planning dimensions for the machines this line builds.

Web width is a planning choice inside published coater bands
(200–680 mm coating width on one commercial slot-die sheet; 300 mm on
a pilot coater). It is not a measured cell design. Oven length stays
open until a drying trial on this coat. Calender line load is a design
capability used to size the rolls, not a load this electrode has been
shown to need.
"""

from __future__ import annotations

import math

WEB_WIDTH_MM = 300.0
COATER_FACE_MM = 360.0
CALENDER_ROLL_DIAMETER_MM = 300.0
CALENDER_FACE_MM = 340.0
CALENDER_DESIGN_LINE_LOAD_N_PER_MM = 1000.0
STEEL_E_PA = 200e9
OVEN_ZONE_LENGTH_MM = 1000.0
OVEN_ZONE_COUNT = 3
MIXER_VESSEL_ID_MM = 400.0
LFP_CALCINER_TUBE_ID_MM = 200.0
LFP_CALCINER_LENGTH_MM = 2000.0
GRAPHITIZER_BED_MM = (1200.0, 800.0, 600.0)
CU_DRUM_DIAMETER_MM = 1000.0
CU_DRUM_FACE_MM = 400.0


def calender_nip_force_n(
    line_load_n_per_mm: float = CALENDER_DESIGN_LINE_LOAD_N_PER_MM,
    face_mm: float = CALENDER_FACE_MM,
) -> float:
    return line_load_n_per_mm * face_mm


def calender_midspan_deflection_m(
    diameter_mm: float = CALENDER_ROLL_DIAMETER_MM,
    face_mm: float = CALENDER_FACE_MM,
    line_load_n_per_mm: float = CALENDER_DESIGN_LINE_LOAD_N_PER_MM,
    youngs_pa: float = STEEL_E_PA,
) -> float:
    """Simply supported roll, uniform nip load, midspan deflection.

    delta = 5 w L^4 / (384 E I), I = pi d^4 / 64.
    Line load is converted from N/mm to N/m, so the result does not
    depend on treating the face width as the loaded length twice.
    """
    diameter_m = diameter_mm / 1000.0
    face_m = face_mm / 1000.0
    load_n_per_m = line_load_n_per_mm * 1000.0
    inertia = math.pi * diameter_m**4 / 64.0
    return 5.0 * load_n_per_m * face_m**4 / (384.0 * youngs_pa * inertia)
