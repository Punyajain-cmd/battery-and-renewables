"""The cell line keeps only the machines a prismatic LFP cell requires."""

import unittest

from battery_mfg.finish import missing_step_files
from battery_mfg.line import baseline_steps
from battery_mfg.process import (
    COMPONENTS,
    MACHINES,
    PROCESSES,
    cell_components,
    machine_design_count,
    machine_unit_count,
    machines_to_build,
    uncovered_line_steps,
)


class ProcessTests(unittest.TestCase):
    def test_line_steps_are_covered(self):
        self.assertEqual(uncovered_line_steps(), ())
        covered = {process.line_step for process in PROCESSES}
        for step in baseline_steps():
            self.assertIn(step.name, covered)

    def test_process_order_is_unique_and_sorted(self):
        orders = [process.order for process in PROCESSES]
        self.assertEqual(orders, sorted(orders))
        self.assertEqual(len(orders), len(set(orders)))

    def test_dry_room_starts_at_stack_and_stops_after_fill(self):
        by_name = {process.name: process for process in PROCESSES}
        for name in ("stack", "weld tabs", "insert", "weld cap", "short test", "fill"):
            self.assertTrue(by_name[name].in_dry_room)
        for name in ("coat cathode", "dry cathode", "vacuum dry", "form"):
            self.assertFalse(by_name[name].in_dry_room)

    def test_cell_contains_the_electrochemical_set(self):
        names = {component.name for component in cell_components()}
        for required in (
            "carbon-coated LFP",
            "carbon black",
            "PVDF",
            "aluminum foil",
            "graphite",
            "CMC",
            "SBR",
            "copper foil",
            "polyethylene separator",
            "LiPF6 electrolyte",
            "aluminum can",
            "cap, polymer seal, and vent",
            "aluminum cathode tab",
            "copper anode tab",
            "polymer wrap",
            "fill plug",
        ):
            self.assertIn(required, names)
        self.assertNotIn("nickel tab", names)
        self.assertNotIn("NMP", names)
        self.assertNotIn("anode carbon black", names)

    def test_cut_parts_stay_out(self):
        dropped = {component.name for component in COMPONENTS if not component.keep}
        self.assertEqual(
            dropped,
            {
                "anode carbon black",
                "nickel tab",
                "ceramic-coated separator",
                "nitrogen supply",
            },
        )

    def test_fourteen_designs_and_seventeen_units(self):
        self.assertEqual(machine_design_count(), 14)
        self.assertEqual(machine_unit_count(), 17)
        built = {machine.id for machine in machines_to_build()}
        self.assertEqual(built, {machine.id for machine in MACHINES if machine.keep})
        for machine in machines_to_build():
            self.assertGreaterEqual(machine.copies, 1)
            self.assertTrue(machine.must_have)

    def test_shared_paths_are_the_ones_that_cannot_cross(self):
        copies = {machine.id: machine.copies for machine in MACHINES}
        self.assertEqual(copies["mixer"], 2)
        self.assertEqual(copies["coater"], 2)
        self.assertEqual(copies["calender"], 2)
        self.assertEqual(copies["slitter"], 1)
        self.assertEqual(copies["formation_channel"], 1)

    def test_every_kept_cell_machine_has_a_step_file(self):
        kept = tuple(machine.id for machine in MACHINES if machine.keep)
        self.assertEqual(missing_step_files(kept), ())

    def test_cell_floor_does_not_say_the_feedstocks_are_bought(self):
        dehumidifier = next(machine for machine in MACHINES if machine.id == "dehumidifier")
        self.assertIn("−50 °C", dehumidifier.leave_off)
        for machine_id in ("lfp_kiln", "graphitization_furnace", "foil_mill", "separator_line", "can_press"):
            reason = next(machine.leave_off for machine in MACHINES if machine.id == machine_id)
            self.assertNotIn("Buy ", reason)
            self.assertIn("feedstock path", reason)

    def test_upstream_plants_and_duplicate_machines_are_cut(self):
        cut = {machine.id for machine in MACHINES if not machine.keep}
        for machine_id in (
            "lfp_kiln",
            "graphitization_furnace",
            "foil_mill",
            "separator_line",
            "electrolyte_plant",
            "can_press",
            "nitrogen_generator",
            "winder",
            "pouch_former",
            "notcher",
            "ball_mill",
            "glovebox",
            "helium_tester",
            "grading_cycler",
            "agv",
            "ct_scanner",
        ):
            self.assertIn(machine_id, cut)
            self.assertEqual(
                next(machine.copies for machine in MACHINES if machine.id == machine_id),
                0,
            )


if __name__ == "__main__":
    unittest.main()
