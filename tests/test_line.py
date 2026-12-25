import unittest

from battery_mfg.cellest import CASES, first_line, prismatic_rows
from battery_mfg.line import (
    LINE_YIELD_TARGET,
    baseline_steps,
    line_yield,
    passes_line_gate,
    rollup_totals,
    scale_to_yield,
    scrap_rollup,
)


class CellEstCostTest(unittest.TestCase):
    def test_prismatic_is_the_cheapest_format_in_every_chemistry(self) -> None:
        for case in CASES.values():
            self.assertLess(case.usd_per_kwh["prismatic"], case.usd_per_kwh["cylindrical"])
            self.assertLess(case.usd_per_kwh["cylindrical"], case.usd_per_kwh["pouch"])

    def test_nickel_free_prismatic_choice_is_lfp(self) -> None:
        nickel_free = [row for row in prismatic_rows() if not row["contains_nickel"]]
        cheapest = min(nickel_free, key=lambda row: row["usd_per_kwh"])
        self.assertEqual(cheapest["key"], "lfp")
        self.assertEqual(first_line().key, "lfp")
        self.assertAlmostEqual(CASES["nfpp"].usd_per_kwh["prismatic"] - CASES["lfp"].usd_per_kwh["prismatic"], 1.2)

    def test_nanfm_is_cheaper_and_still_contains_nickel(self) -> None:
        self.assertLess(CASES["nanfm"].usd_per_kwh["prismatic"], CASES["lfp"].usd_per_kwh["prismatic"])
        self.assertTrue(CASES["nanfm"].contains_nickel)
        self.assertFalse(CASES["nfpp"].contains_lithium)
        for case in CASES.values():
            self.assertEqual(case.rare_earth_kg_per_kwh, 0.0)


class LineYieldTest(unittest.TestCase):
    def test_baseline_line_is_90_percent(self) -> None:
        self.assertAlmostEqual(line_yield(), LINE_YIELD_TARGET, places=12)

    def test_recoat_stops_before_stacking(self) -> None:
        seen_stack = False
        for step in baseline_steps():
            if step.name == "stack":
                seen_stack = True
            if seen_stack:
                self.assertNotEqual(step.scrap_class, "recoat")
            else:
                self.assertEqual(step.scrap_class, "recoat")

    def test_scrap_plus_good_equals_started(self) -> None:
        rows = scrap_rollup(10_000_000)
        totals = rollup_totals(rows)
        accounted = totals["recoat"] + totals["black_mass"] + totals["lost"] + totals["good_kwh"]
        self.assertAlmostEqual(accounted, 10_000_000, places=6)
        self.assertGreater(totals["recovered_active_usd"], 0)

    def test_recovery_is_only_on_recoat_scrap(self) -> None:
        for row in scrap_rollup(1_000):
            if row["scrap_class"] == "recoat":
                self.assertGreater(float(row["recovered_active_usd"]), 0)
            else:
                self.assertEqual(row["recovered_active_usd"], 0.0)

    def test_scaled_yields_hit_the_ramp_checkpoints(self) -> None:
        for target in (0.70, 0.85, 0.90):
            self.assertAlmostEqual(line_yield(scale_to_yield(target)), target, places=6)

    def test_gate_requires_yield_coating_and_dew_point(self) -> None:
        self.assertTrue(passes_line_gate(0.90, True, True))
        self.assertFalse(passes_line_gate(0.89, True, True))
        self.assertFalse(passes_line_gate(0.95, False, True))
        self.assertFalse(passes_line_gate(0.95, True, False))


if __name__ == "__main__":
    unittest.main()
