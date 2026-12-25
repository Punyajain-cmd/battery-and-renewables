import unittest

from battery_mfg.balance import DESIGNS, all_rows, element_kg_per_kwh, ree_oxide_tonnes_for_pm_motors
from battery_mfg.yield_cost import active_usd_per_good_kwh, ola_cost_index


class ElectrodeBalanceTest(unittest.TestCase):
    def test_every_cell_chemistry_has_zero_rare_earth(self) -> None:
        for row in all_rows():
            self.assertEqual(row["rare_earth"], 0.0)

    def test_lfp_drops_nickel_and_cobalt(self) -> None:
        elements = element_kg_per_kwh(DESIGNS["lfp"])
        self.assertEqual(elements["Ni"], 0.0)
        self.assertEqual(elements["Co"], 0.0)
        self.assertGreater(elements["Li"], 0.08)
        self.assertLess(elements["Li"], 0.12)
        self.assertGreater(elements["Fe"], 0.6)
        self.assertGreater(elements["P"], 0.3)

    def test_nfpp_drops_lithium_nickel_and_cobalt(self) -> None:
        elements = element_kg_per_kwh(DESIGNS["nfpp"])
        self.assertEqual(elements["Li"], 0.0)
        self.assertEqual(elements["Ni"], 0.0)
        self.assertEqual(elements["Co"], 0.0)
        self.assertGreater(elements["Na"], 0.3)
        self.assertGreater(elements["anode_carbon"], elements["Li"])

    def test_nmc811_still_uses_nickel_and_cobalt(self) -> None:
        elements = element_kg_per_kwh(DESIGNS["nmc811"])
        self.assertGreater(elements["Ni"], 0.5)
        self.assertGreater(elements["Co"], 0.05)

    def test_active_material_cost_order(self) -> None:
        rows = {row["key"]: row for row in all_rows()}
        self.assertLess(rows["nfpp"]["active_usd_per_kwh"], rows["lfp"]["active_usd_per_kwh"])
        self.assertLess(rows["lfp"]["active_usd_per_kwh"], rows["nmc811"]["active_usd_per_kwh"])

    def test_yield_raises_active_material_cost(self) -> None:
        lfp = DESIGNS["lfp"]
        at_70 = active_usd_per_good_kwh(lfp, 0.70)
        at_90 = active_usd_per_good_kwh(lfp, 0.90)
        self.assertAlmostEqual(at_70 / at_90, 0.90 / 0.70, places=6)

    def test_ola_fit_matches_the_two_stated_points(self) -> None:
        self.assertAlmostEqual(ola_cost_index(0.70), 1.0, places=6)
        self.assertAlmostEqual(ola_cost_index(0.85), 0.875, places=6)
        self.assertLess(ola_cost_index(0.90), ola_cost_index(0.85))

    def test_motor_rare_earth_is_separate_from_the_cell(self) -> None:
        vehicles = 1_000_000 / 60
        tonnes = ree_oxide_tonnes_for_pm_motors(vehicles, 100)
        self.assertAlmostEqual(tonnes, 10.0, places=6)


if __name__ == "__main__":
    unittest.main()
