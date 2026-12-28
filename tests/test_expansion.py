"""Plant, system, recycling, and energy models stay consistent."""

import unittest

from battery_mfg.energy import CELL_ENERGY, carbon_rows, energy_totals, feedstock_utilities, hard_carbon_options
from battery_mfg.finish import missing_step_files
from battery_mfg.fluids import lfp_electrolyte_density_g_cm3, lfp_electrolyte_fractions, lfp_electrolyte_split, solvent_demand
from battery_mfg.plant import FEPO4_PRECURSOR_PER_KG, nfpp_precursor_purchase
from battery_mfg.quality import CHECKS
from battery_mfg.recipe import ANODE_COAT_UM, CATHODE_COAT_UM, cathode_foil_m2_per_started_kwh, cell_bill_kg_per_started_kwh, separator_m2_per_started_kwh
from battery_mfg.recycling import RECYCLING_STEPS, recovery_targets, scrap_inventory
from battery_mfg.renewables import renewable_supply
from battery_mfg.scenarios import scale_rows, sensitivity_rows
from battery_mfg.stack import lfp_stack, nfpp_stack
from battery_mfg.systems import ASSEMBLY_PROCESSES, motor_fleet, pack_cases, storage_container
from battery_mfg.throughput import lanes, throughput


class ExpansionTests(unittest.TestCase):
    def test_fepo4_inputs_match_stoichiometry(self):
        fepo4 = 150.815
        self.assertAlmostEqual(FEPO4_PRECURSOR_PER_KG["FeSO4"], 151.9 / fepo4, delta=0.02)
        self.assertAlmostEqual(FEPO4_PRECURSOR_PER_KG["H3PO4_fepo4"], 97.99 / fepo4, delta=0.01)
        self.assertAlmostEqual(FEPO4_PRECURSOR_PER_KG["H2O2"], 0.5 * 34.01 / fepo4, delta=0.01)

    def test_separator_covers_both_cathode_faces(self):
        ratio = separator_m2_per_started_kwh() / cathode_foil_m2_per_started_kwh()
        self.assertGreater(ratio, 2.0)
        self.assertLess(ratio, 2.1)

    def test_lfp_stack_fits_the_can(self):
        stack = lfp_stack()
        self.assertGreater(stack["clearance_mm"], 0.0)
        self.assertLess(stack["clearance_mm"], 1.0)
        self.assertAlmostEqual(stack["geometric_ah"], stack["published_ah"], delta=20.0)
        self.assertAlmostEqual(stack["anode_calculated_um"], ANODE_COAT_UM, delta=2.0)

    def test_nfpp_stack_reads_back_whole_layers(self):
        stack = nfpp_stack()
        self.assertAlmostEqual(stack["cathode_layers"], 66, delta=0.5)
        self.assertAlmostEqual(stack["anode_layers"], 68, delta=0.5)
        self.assertAlmostEqual(stack["separator_layers"] / stack["cathode_layers"], 2.0, delta=0.15)
        self.assertAlmostEqual(stack["wh_per_l"], 261.8, delta=0.1)

    def test_electrolyte_split_sums_to_the_fill(self):
        fractions = lfp_electrolyte_fractions()
        self.assertAlmostEqual(sum(fractions.values()), 1.0)
        self.assertAlmostEqual(fractions["EC"] / fractions["EMC"], 3 / 7)
        self.assertTrue(1.18 < lfp_electrolyte_density_g_cm3() < 1.22)
        total = sum(r["kg_per_started_kwh"] for r in lfp_electrolyte_split())
        self.assertAlmostEqual(total, cell_bill_kg_per_started_kwh()["electrolyte_kg"])

    def test_nmp_makeup_is_two_percent(self):
        nmp = solvent_demand()[0]
        self.assertAlmostEqual(nmp["makeup_tonnes"], 0.02 * nmp["circulating_tonnes"])

    def test_energy_inventory(self):
        self.assertAlmostEqual(sum(e for _, e, _ in CELL_ENERGY), 20.11, delta=0.02)
        self.assertAlmostEqual(sum(g for _, _, g in CELL_ENERGY), 21.37, delta=0.02)
        lfp = energy_totals("lfp")
        nfpp = energy_totals("nfpp")
        self.assertGreater(lfp["electricity_gwh"], nfpp["electricity_gwh"])
        graphite = feedstock_utilities("lfp")[2]
        self.assertAlmostEqual(graphite["electricity_gwh"], graphite["product_tonnes"] * 16 / 1000)

    def test_carbon_rows_carry_the_reference(self):
        refs = [r for r in carbon_rows("nfpp") if r["kind"] == "EES whole-cell reference"]
        self.assertAlmostEqual(refs[0]["kg_co2e_per_good_kwh"], 73.4)

    def test_pitch_option_matches_the_precursor_buy(self):
        pitch = next(r for r in hard_carbon_options() if r["chosen"])
        buy = next(r for r in nfpp_precursor_purchase() if r["material"] == "pitch")
        self.assertAlmostEqual(pitch["precursor_tonnes"], buy["net_tonnes"])

    def test_throughput_scales(self):
        self.assertEqual(lanes(108.0), 2)
        small = {r["item"]: r["value"] for r in throughput("lfp", 1.0)}
        large = {r["item"]: r["value"] for r in throughput("lfp", 10.0)}
        self.assertAlmostEqual(large["cell rate"] / small["cell rate"], 10.0, delta=0.01)
        self.assertLess(large["cathode coaters on a 750 mm web"], large["cathode coaters"])
        self.assertLess(large["cells shipped"], large["cells started"])

    def test_pack_and_container(self):
        pack = pack_cases()["400 V motor bus"]
        self.assertAlmostEqual(pack["nominal_v"], 400.0)
        self.assertGreater(pack["pack_mass_kg"], pack["cell_mass_kg"])
        box = storage_container()
        self.assertLessEqual(box["max_v"], 1500.0)
        self.assertEqual(box["cells"], box["series_cells"] * box["parallel_strings"])

    def test_motor_fleet_rare_earths(self):
        fleet = {r["motor"]: r for r in motor_fleet()}
        self.assertGreater(fleet["Permanent-magnet synchronous"]["ree_oxide_tonnes"], 0.0)
        self.assertEqual(fleet["Externally excited synchronous"]["ree_oxide_tonnes"], 0.0)

    def test_scrap_and_recovery(self):
        rows = {r["material"]: r for r in scrap_inventory("lfp")}
        self.assertEqual(rows["Al can"]["electrode_scrap_tonnes"], 0.0)
        for row in rows.values():
            parts = row["electrode_scrap_tonnes"] + row["assembly_scrap_tonnes"] + row["reject_cell_tonnes"]
            self.assertAlmostEqual(parts, row["total_tonnes"])
        self.assertEqual(len(recovery_targets()), 6)
        self.assertNotIn("Cu", {r["material"] for r in scrap_inventory("nfpp")})

    def test_renewables_match_yearly_energy(self):
        for row in renewable_supply("lfp"):
            yearly = row["installed_mw"] * 8760 * row["capacity_factor"] / 1000
            self.assertAlmostEqual(yearly, row["electricity_gwh"])

    def test_quality_targets_follow_the_stack(self):
        targets = {c.process: c.target for c in CHECKS if c.line == "LFP"}
        stack = lfp_stack()
        self.assertIn(f"{stack['cathode_coat_mg_cm2']:.1f}", targets["coat cathode"])
        self.assertIn(f"{stack['anode_coat_mg_cm2']:.2f}", targets["coat anode"])
        self.assertIn(f"{CATHODE_COAT_UM}", targets["calender cathode"])

    def test_scenarios(self):
        self.assertEqual(len(scale_rows()), 10)
        base = [r for r in sensitivity_rows() if r["line"] == "LFP" and r["value"] == 1.10 and r["case"] == "N/P ratio"]
        self.assertAlmostEqual(base[0]["active_usd_per_kwh"], 19.66, delta=0.01)

    def test_new_machines_have_step_files(self):
        ids = tuple({s.machine_id for s in RECYCLING_STEPS} | {p.machine_id for p in ASSEMBLY_PROCESSES})
        self.assertEqual(missing_step_files(ids + ("blade_cell", "nfpp_cell", "vehicle_pack", "storage_container")), ())


if __name__ == "__main__":
    unittest.main()
