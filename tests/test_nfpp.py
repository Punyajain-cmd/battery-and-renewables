"""NFPP planning recipe stays on the published pouch-cell fractions."""

import unittest

from battery_mfg.balance import DESIGNS, element_kg_per_kwh
from battery_mfg.nfpp import (
    EES_HOUSING_G,
    EES_NFPP_BOM_G,
    EES_NFPP_MASS_G,
    EES_NFPP_WH,
    NFPP_ANODE_DRY,
    NFPP_CATHODE_DRY,
    NFPP_FILL_DEW_POINT_C,
    hard_carbon_lot_accepted,
    nfpp_coat_bill_kg_per_started_kwh,
    nfpp_lot_accepted,
    nfpp_modeled_cell_bill_kg_per_kwh,
)
from battery_mfg.nfpp_raw import NFPP_HEAT_STEPS, NFPP_RAW_STEPS, nfpp_machine_ids, unlocked_nfpp_heat_steps
from battery_mfg.finish import missing_step_files
from battery_mfg.plant import nfpp_annual_purchase


class NfppPlanningTests(unittest.TestCase):
    def test_dry_coats_sum_to_100(self):
        self.assertAlmostEqual(sum(line.wt_percent for line in NFPP_CATHODE_DRY), 100.0)
        self.assertAlmostEqual(sum(line.wt_percent for line in NFPP_ANODE_DRY), 100.0)

    def test_coat_mass_is_above_the_active_mass(self):
        bill = nfpp_coat_bill_kg_per_started_kwh()
        self.assertGreater(bill["cathode_coat_kg"], bill["nfpp_kg"])
        self.assertGreater(bill["anode_coat_kg"], bill["hard_carbon_kg"])
        self.assertAlmostEqual(bill["nfpp_kg"], 1000.0 / (128.0 * 2.9))

    def test_storage_cell_has_no_lithium_nickel_or_graphite(self):
        elements = element_kg_per_kwh(DESIGNS["nfpp"])
        self.assertEqual(elements["Li"], 0.0)
        self.assertEqual(elements["Ni"], 0.0)
        self.assertGreater(elements["Na"], 0.0)
        self.assertGreater(elements["anode_carbon"], 0.0)

    def test_fill_hold_is_the_published_pouch_assembly_limit(self):
        self.assertEqual(NFPP_FILL_DEW_POINT_C, -40.0)

    def test_reference_lots_pass_and_short_lots_fail(self):
        self.assertTrue(nfpp_lot_accepted(128.0, 4.13))
        self.assertFalse(nfpp_lot_accepted(127.9, 4.13))
        self.assertTrue(hard_carbon_lot_accepted(325.0, 5.2))
        self.assertFalse(hard_carbon_lot_accepted(325.0, 5.21))

    def test_modeled_prismatic_bill_matches_the_published_housing(self):
        self.assertAlmostEqual(sum(EES_NFPP_BOM_G.values()), EES_NFPP_MASS_G, delta=0.2)
        bill = nfpp_modeled_cell_bill_kg_per_kwh()
        self.assertAlmostEqual(bill["housing_kg"], EES_HOUSING_G / EES_NFPP_WH)
        self.assertAlmostEqual(bill["nfpp_kg"], 634.7 / EES_NFPP_WH)
        self.assertGreater(bill["electrolyte_kg"], 1.0)
        self.assertGreater(bill["separator_kg"], 0.0)
        self.assertGreater(bill["cathode_aluminum_foil_kg"], 0.0)
        self.assertGreater(bill["anode_aluminum_foil_kg"], 0.0)

    def test_nfpp_feedstock_path_is_ordered_and_modeled(self):
        orders = [step.order for step in NFPP_RAW_STEPS]
        self.assertEqual(orders, list(range(1, len(NFPP_RAW_STEPS) + 1)))
        self.assertEqual(missing_step_files(nfpp_machine_ids()), ())
        self.assertEqual(len(unlocked_nfpp_heat_steps()), len(NFPP_HEAT_STEPS))
        self.assertTrue(all(not step.locked for step in NFPP_HEAT_STEPS))

    def test_nfpp_plant_buy_has_sodium_and_no_lithium(self):
        rows = {row["material"]: row for row in nfpp_annual_purchase(10.0)}
        self.assertGreater(rows["Na"]["net_tonnes"], 0.0)
        self.assertEqual(rows["Li"]["net_tonnes"], 0.0)
        self.assertEqual(rows["Ni"]["net_tonnes"], 0.0)
        self.assertEqual(rows["rare_earth"]["net_tonnes"], 0.0)


if __name__ == "__main__":
    unittest.main()
