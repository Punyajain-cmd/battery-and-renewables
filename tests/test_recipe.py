"""Planning recipes stay inside the published bands and sum to 100 wt%."""

import unittest

from battery_mfg.recipe import (
    ANODE_AREAL_MAH_CM2,
    ANODE_DRY,
    CATHODE_AREAL_MAH_CM2,
    CATHODE_DRY,
    FILL_DEW_POINT_C,
    cathode_foil_m2_per_started_kwh,
    cell_bill_kg_per_started_kwh,
)


class RecipeTests(unittest.TestCase):
    def test_dry_coats_sum_to_100(self):
        self.assertAlmostEqual(sum(line.wt_percent for line in CATHODE_DRY), 100.0)
        self.assertAlmostEqual(sum(line.wt_percent for line in ANODE_DRY), 100.0)

    def test_cathode_active_is_at_the_industrial_floor(self):
        active = next(line.wt_percent for line in CATHODE_DRY if line.name == "LFP")
        self.assertGreaterEqual(active, 94.0)

    def test_anode_has_no_carbon_black(self):
        names = {line.name for line in ANODE_DRY}
        self.assertEqual(names, {"graphite", "CMC", "SBR"})

    def test_fill_hold_is_the_warm_end_of_the_extra_dry_band(self):
        self.assertEqual(FILL_DEW_POINT_C, -50.0)

    def test_coat_mass_is_above_the_active_mass(self):
        bill = cell_bill_kg_per_started_kwh()
        self.assertGreater(bill["cathode_coat_kg"], bill["lfp_kg"])
        self.assertGreater(bill["anode_coat_kg"], bill["graphite_kg"])
        self.assertAlmostEqual(bill["lfp_kg"], 2.0833333333333335)

    def test_areal_capacities_match_the_np_ratio(self):
        self.assertAlmostEqual(ANODE_AREAL_MAH_CM2 / CATHODE_AREAL_MAH_CM2, 1.10)

    def test_foil_separator_and_electrolyte_are_on_the_bill(self):
        bill = cell_bill_kg_per_started_kwh()
        self.assertAlmostEqual(cathode_foil_m2_per_started_kwh(), (1000.0 / 3.2) / 60.0)
        self.assertGreater(bill["copper_foil_kg"], bill["aluminum_foil_kg"])
        self.assertGreater(bill["separator_kg"], 0.0)
        self.assertAlmostEqual(bill["electrolyte_kg"], (1000.0 / 3.2) * 1.3 / 1000.0)
        self.assertGreater(bill["can_shell_kg"], 0.0)
        self.assertLess(bill["can_shell_kg"], bill["modeled_cell_kg"])


if __name__ == "__main__":
    unittest.main()
