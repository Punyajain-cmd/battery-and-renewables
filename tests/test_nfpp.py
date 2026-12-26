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
from battery_mfg.nfpp_line import (
    NFPP_COMPONENTS,
    NFPP_MACHINES,
    NFPP_PROCESSES,
    nfpp_cell_components,
    nfpp_machine_design_count,
)
from battery_mfg.plant import (
    graphite_precursor_purchase,
    lfp_cell_material_purchase,
    lfp_precursor_purchase,
    nfpp_annual_purchase,
    nfpp_cell_material_purchase,
    nfpp_precursor_purchase,
)
from battery_mfg.powder import hard_carbon_window_accepted, nfpp_window_accepted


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

    def test_nfpp_cell_line_drops_copper(self):
        self.assertEqual(len(NFPP_PROCESSES), 21)
        self.assertEqual(nfpp_machine_design_count(), 14)
        names = {component.name for component in nfpp_cell_components()}
        self.assertIn("aluminum anode tab", names)
        self.assertNotIn("copper foil", names)
        dropped = {component.name for component in NFPP_COMPONENTS if not component.keep}
        self.assertIn("copper foil", dropped)
        fill = next(process for process in NFPP_PROCESSES if process.name == "fill")
        self.assertIn("−40", fill.what)
        self.assertEqual(len(nfpp_cell_components()), 16)
        notes = " ".join(machine.leave_off for machine in NFPP_MACHINES)
        self.assertIn("−40", notes)
        self.assertNotIn("copper check", notes)
        self.assertNotIn("−50", notes)

    def test_receiving_windows_keep_the_cellest_floors(self):
        nfpp_lot = {
            "discharge_mah_per_g": 128.0,
            "first_cycle_efficiency_pct": 87.0,
            "d50_um": 6.0,
            "d90_um": 12.0,
            "moisture_ppm": 1000.0,
            "magnetic_ppm": 1.5,
            "sodium_wt_pct": 14.5,
            "iron_wt_pct": 25.0,
            "phosphorus_wt_pct": 19.0,
            "carbon_wt_pct": 1.3,
        }
        self.assertTrue(nfpp_window_accepted(nfpp_lot, 4.13))
        short = dict(nfpp_lot)
        short["discharge_mah_per_g"] = 95.0
        self.assertFalse(nfpp_window_accepted(short, 4.13))
        carbon_lot = {
            "reversible_mah_per_g": 325.0,
            "first_cycle_efficiency_pct": 92.0,
            "d50_um": 8.5,
            "d90_um": 15.0,
            "moisture_pct": 0.2,
            "ash_pct": 1.0,
            "tap_density_g_per_cm3": 0.75,
            "ssa_m2_per_g": 5.0,
        }
        self.assertTrue(hard_carbon_window_accepted(carbon_lot, 5.2))
        typical = dict(carbon_lot)
        typical["reversible_mah_per_g"] = 324.6
        self.assertFalse(hard_carbon_window_accepted(typical, 5.2))

    def test_precursor_buy_includes_soda_ash_and_pitch(self):
        rows = {row["material"]: row for row in nfpp_precursor_purchase(10.0)}
        self.assertGreater(rows["Na2CO3"]["net_tonnes"], 0.0)
        self.assertGreater(rows["pitch"]["net_tonnes"], 0.0)
        self.assertGreater(rows["FeSO4"]["net_tonnes"], 0.0)
        lfp_rows = {row["material"]: row for row in lfp_precursor_purchase(10.0)}
        self.assertGreater(lfp_rows["Li2CO3"]["net_tonnes"], 0.0)
        self.assertGreater(lfp_rows["FeSO4"]["net_tonnes"], lfp_rows["FePO4"]["net_tonnes"])
        self.assertGreater(lfp_rows["NaOH"]["net_tonnes"], 0.0)
        self.assertAlmostEqual(lfp_rows["FeSO4"]["net_tonnes"] / lfp_rows["FePO4"]["net_tonnes"], 1.00 / 0.91)
        coke = graphite_precursor_purchase(10.0)[0]
        self.assertGreater(coke["net_tonnes"], 9000.0)
        lfp_buy = {row["material"]: row for row in lfp_cell_material_purchase(10.0)}
        self.assertGreater(lfp_buy["copper_foil"]["net_tonnes"], lfp_buy["aluminum_foil"]["net_tonnes"])
        self.assertAlmostEqual(lfp_buy["VC"]["net_tonnes"], lfp_buy["electrolyte"]["net_tonnes"] * 0.02)
        self.assertNotIn("tab", lfp_buy)
        nfpp_buy = {row["material"]: row for row in nfpp_cell_material_purchase(10.0)}
        self.assertGreater(nfpp_buy["modeled_housing"]["net_tonnes"], 0.0)
        self.assertNotIn("copper_foil", nfpp_buy)


if __name__ == "__main__":
    unittest.main()
