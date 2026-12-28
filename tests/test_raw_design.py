"""Raw-to-cell heat steps, roll sizing, and STEP assemblies."""

import unittest
from pathlib import Path

from battery_mfg.design import calender_midspan_deflection_m, calender_nip_force_n
from battery_mfg.heat import HEAT_STEPS, unlocked_heat_steps
from battery_mfg.finish import CLOSED, OPEN, missing_step_files
from battery_mfg.raw import RAW_STEPS, machine_ids

ROOT = Path(__file__).resolve().parents[1]
STEP = ROOT / "cad" / "step"


class RawDesignTests(unittest.TestCase):
    def test_heat_setpoints_are_not_locked(self):
        self.assertEqual(len(unlocked_heat_steps()), len(HEAT_STEPS))
        self.assertGreaterEqual(len(HEAT_STEPS), 20)

    def test_lfp_calcination_stays_inside_the_published_band(self):
        step = next(item for item in HEAT_STEPS if item.name == "LFP calcination")
        self.assertIn("600", step.temperature)
        self.assertIn("750", step.temperature)
        self.assertIn("154", step.purpose)

    def test_calender_design_load_and_deflection(self):
        self.assertEqual(calender_nip_force_n(), 340_000.0)
        deflection_um = calender_midspan_deflection_m() * 1e6
        self.assertGreater(deflection_um, 1.0)
        self.assertLess(deflection_um, 5.0)

    def test_raw_steps_are_ordered(self):
        orders = [step.order for step in RAW_STEPS]
        self.assertEqual(orders, list(range(1, len(RAW_STEPS) + 1)))

    def test_every_raw_machine_has_a_step_file(self):
        self.assertEqual(missing_step_files(machine_ids()), ())

    def test_measured_gates_stay_open(self):
        self.assertEqual(len(OPEN), 8)
        self.assertEqual(len(CLOSED), 33)
        self.assertTrue(all(gate.status == "open" for gate in OPEN))

    def test_step_files_are_closed_assemblies(self):
        files = sorted(STEP.glob("*.step"))
        self.assertGreaterEqual(len(files), 41)
        for path in files:
            text = path.read_text(encoding="utf-8", errors="ignore")
            self.assertTrue(text.startswith("ISO-10303-21;"))
            self.assertIn("MANIFOLD_SOLID_BREP", text)
            self.assertTrue(text.rstrip().endswith("END-ISO-10303-21;"))

    def test_calender_step_imports_as_a_solid(self):
        import cadquery as cq

        imported = cq.importers.importStep(str(STEP / "calender.step"))
        solids = imported.solids().vals()
        self.assertGreaterEqual(len(solids), 6)
        self.assertGreater(sum(solid.Volume() for solid in solids), 0.0)


if __name__ == "__main__":
    unittest.main()
