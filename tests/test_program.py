import unittest

from battery_mfg.balance import DESIGNS, element_kg_per_kwh
from battery_mfg.motors import DESIGN_PEAK_KW, MOTORS, magnet_alloy_tonnes, recommend_motor, ree_oxide_kg
from battery_mfg.plant import annual_purchase
from battery_mfg.powder import failing_limits, graphite_lot_accepted, lfp_lot_accepted
from battery_mfg.program import decision, materials_per_good_kwh


PASSING_LFP_LOT = {
    "discharge_mah_per_g": 156.0,
    "first_cycle_efficiency_pct": 96.0,
    "d50_um": 1.1,
    "d90_um": 4.0,
    "moisture_ppm": 500.0,
    "magnetic_ppm": 0.2,
    "iron_wt_pct": 34.0,
    "lithium_wt_pct": 4.4,
    "phosphorus_wt_pct": 19.5,
    "carbon_wt_pct": 1.3,
    "nickel_ppm": 20.0,
    "chromium_ppm": 20.0,
    "copper_ppm": 20.0,
    "zinc_ppm": 20.0,
}


class PowderWindowTest(unittest.TestCase):
    def test_reference_lot_is_accepted_at_the_import_price(self) -> None:
        self.assertEqual(failing_limits(PASSING_LFP_LOT), [])
        self.assertTrue(lfp_lot_accepted(PASSING_LFP_LOT, 6.0))

    def test_high_copper_or_high_price_rejects_the_lot(self) -> None:
        dirty = dict(PASSING_LFP_LOT)
        dirty["copper_ppm"] = 80.0
        self.assertIn("copper_ppm", failing_limits(dirty))
        self.assertFalse(lfp_lot_accepted(PASSING_LFP_LOT, 6.01))

    def test_graphite_must_meet_the_xingyao_window_and_price(self) -> None:
        lot = {
            "reversible_mah_per_g": 358.3,
            "d50_um": 15.40,
            "d90_um": 28.58,
            "tap_density_g_per_cm3": 1.10,
            "carbon_wt_pct": 99.983,
            "first_cycle_efficiency_pct": 93.1,
            "iron_ppm": 8.21,
        }
        self.assertTrue(graphite_lot_accepted(lot, 7.5))
        self.assertFalse(graphite_lot_accepted(lot, 7.51))
        short = dict(lot)
        short["reversible_mah_per_g"] = 354.0
        self.assertFalse(graphite_lot_accepted(short, 7.5))
        coarse = dict(lot)
        coarse["d50_um"] = 20.0
        self.assertFalse(graphite_lot_accepted(coarse, 7.5))


class MotorChoiceTest(unittest.TestCase):
    def test_zero_magnet_choice_depends_on_rotor_cooling(self) -> None:
        cooled = recommend_motor(True)
        uncooled = recommend_motor(False)
        self.assertEqual(cooled.key, "eesm")
        self.assertEqual(uncooled.key, "induction")
        self.assertEqual(cooled.magnet_kg, 0.0)
        self.assertEqual(uncooled.magnet_kg, 0.0)
        self.assertLess(cooled.mass_kg, uncooled.mass_kg)

    def test_permanent_magnet_machine_is_lighter_and_uses_neodymium_magnets(self) -> None:
        pmsm = MOTORS["pmsm"]
        self.assertLess(pmsm.mass_kg, MOTORS["eesm"].mass_kg)
        self.assertEqual(pmsm.magnet_kg, 2.05)
        self.assertEqual(pmsm.peak_efficiency_pct, 96.8)
        self.assertAlmostEqual(ree_oxide_kg(pmsm), 0.6 * DESIGN_PEAK_KW / 100.0)
        self.assertEqual(ree_oxide_kg(MOTORS["eesm"]), 0.0)

    def test_magnet_alloy_for_the_design_study_motor(self) -> None:
        vehicles = 1_000_000 / 60
        tonnes = magnet_alloy_tonnes(vehicles, MOTORS["pmsm"])
        self.assertAlmostEqual(tonnes, vehicles * 2.05 / 1000.0)


class ProgramDecisionTest(unittest.TestCase):
    def test_finished_decision_is_lfp_cells_and_a_zero_magnet_motor(self) -> None:
        result = decision(rotor_cooling_available=True)
        self.assertEqual(result["cell"], "LFP | graphite")
        self.assertEqual(result["cell_usd_per_kwh"], 56.1)
        self.assertEqual(result["storage_usd_per_kwh"], 57.3)
        self.assertEqual(result["cell_rare_earth_kg_per_kwh"], 0.0)
        self.assertEqual(result["motor"], "Externally excited synchronous")
        self.assertEqual(result["motor_magnet_kg"], 0.0)
        materials = materials_per_good_kwh()
        started = element_kg_per_kwh(DESIGNS["lfp"])
        self.assertAlmostEqual(materials["Li"], started["Li"] / 0.90)
        self.assertGreater(materials["Fe"], 0.7)
        self.assertEqual(materials["Ni"], 0.0)
        self.assertEqual(materials["rare_earth"], 0.0)


class PlantBuyTest(unittest.TestCase):
    def test_ten_gwh_start_buys_iron_and_no_rare_earth(self) -> None:
        rows = {row["material"]: row for row in annual_purchase(10.0)}
        self.assertEqual(rows["rare_earth"]["net_tonnes"], 0.0)
        self.assertEqual(rows["Ni"]["net_tonnes"], 0.0)
        self.assertEqual(rows["Co"]["net_tonnes"], 0.0)
        self.assertGreater(rows["Li"]["recovered_tonnes"], 0.0)
        self.assertLess(rows["Li"]["net_tonnes"], rows["Li"]["gross_tonnes"])
        self.assertGreater(rows["Fe"]["net_tonnes"], rows["Li"]["net_tonnes"])
        self.assertGreater(rows["anode_carbon"]["net_tonnes"], rows["P"]["net_tonnes"])


if __name__ == "__main__":
    unittest.main()
