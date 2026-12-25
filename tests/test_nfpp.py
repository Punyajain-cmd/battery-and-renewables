"""NFPP planning recipe stays on the published pouch-cell fractions."""

import unittest

from battery_mfg.balance import DESIGNS, element_kg_per_kwh
from battery_mfg.nfpp import (
    NFPP_ANODE_DRY,
    NFPP_CATHODE_DRY,
    NFPP_FILL_DEW_POINT_C,
    hard_carbon_lot_accepted,
    nfpp_coat_bill_kg_per_started_kwh,
    nfpp_lot_accepted,
)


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


if __name__ == "__main__":
    unittest.main()
