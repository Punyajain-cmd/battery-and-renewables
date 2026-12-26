# Battery and renewables

Design closed: prismatic LFP cells made from traded feedstocks, with NFPP kept as the lithium-free storage alternative, and an externally excited motor wherever rotor cooling is available. Twenty-one design choices are closed. This is the finished design. The eight open gates need a running line. The LFP planning recipe and cell bill are in `outputs/lfp_planning_recipe.csv`. The NFPP planning coat and the modeled prismatic cell bill are in `outputs/nfpp_planning_recipe.csv`. Eight gates stay open until a lot is measured. They are listed in `outputs/project_gates.csv`. Design notes are in `papers/`. The public page is `docs/index.html`.

| Choice | Result |
| --- | --- |
| Cell | Prismatic LFP at $56.1/kWh. Rare earths in the cell: 0. |
| Storage alternative | Prismatic NFPP at $57.3/kWh. No lithium, nickel, or cobalt. |
| Rejected cheaper cell | Prismatic NaNFM at $54.4/kWh, because it still contains nickel. |
| Motor, rotor cooling available | Externally excited synchronous, 36.7 kg, 0 kg magnet. |
| Motor, no rotor cooling | Induction, 47.0 kg, 0 kg magnet. |
| Benchmark motor, not chosen | Permanent-magnet, 33.2 kg, 2.05 kg NdFeB, 96.8% peak efficiency. |

A 10 GWh LFP start ships 9 GWh. After powder from recoat scrap is returned to the slurry, that run buys 891 t of lithium, 7,171 t of iron, 3,977 t of phosphorus, and 9,285 t of anode carbon. The stoichiometric precursor buy for the same net LFP powder is 18,434 t FePO4, 4,457 t Li2CO3, 2,633 t glucose, 20,257 t FeSO4, 13,167 t H3PO4, 2,228 t H2O2, and 5,469 t NaOH. Graphite buys 10,946 t green coke. A 10 GWh NFPP start on the same planning yield buys 3,864 t of sodium, 7,040 t of iron, 5,206 t of phosphorus, and 11,348 t of anode carbon. The NFPP precursor buy is 18,074 t FePO4, 8,461 t Na2CO3, 3,903 t H3PO4, 3,274 t glucose, and 17,459 t pitch, plus 19,862 t FeSO4, 12,910 t H3PO4, 2,185 t H2O2, and 5,363 t NaOH. Nickel, cobalt, and rare earths are 0 t on both lines. The buy lists are `outputs/lfp_plant_buy.csv`, `outputs/nfpp_plant_buy.csv`, `outputs/lfp_precursor_buy.csv`, `outputs/nfpp_precursor_buy.csv`, and `outputs/graphite_precursor_buy.csv`. LFP-C and NFPP-C factors are EES 2025 masses per kilogram of carbon-coated powder. Table S32 lists FePO4 inputs against 0.91 kg of FePO4, so those inputs are scaled by 1/0.91. The factors do not include processing losses. The 10 GWh cell-material buys are `outputs/lfp_cell_material_buy.csv` and `outputs/nfpp_cell_material_buy.csv`. VC is 2 wt% of the LFP electrolyte mass, not an extra fill.

LFP powder still has to pass `outputs/lfp_powder_window.csv` at $6/kg or less. Graphite has to pass `outputs/graphite_powder_window.csv`: D50 14–18 µm, reversible capacity 355–365 mAh/g, and $7.5/kg or less. That window is the Xingyao XYSM-2 standard column. The electrode balance still sizes the anode at 360 mAh/g, which sits inside the band.

NFPP powder has to pass `outputs/nfpp_powder_window.csv`. The physical window is the Gelon NFPP-A2 listing. Capacity stays the CellEst floor of 128 mAh/g, so a Gelon 95 mAh/g lot still fails. Hard carbon has to pass `outputs/hard_carbon_window.csv`. The physical window is the NHC-B1 listing. Capacity stays the CellEst floor of 325 mAh/g, so a typical 324.6 mAh/g lot still fails.

NFPP cold capacity and cycle life are not closed with a plant number. The first NFPP lot still has to be measured. The IEA's 2026 note that recent sodium-ion cells can hold about 90% of capacity at −40°C is the comparison point for that test, not a result from this line.

## Run the baseline

From this directory:

```powershell
$env:PYTHONPATH = "src"
python -m battery_mfg
python -m unittest discover -s tests
python cad\build_machines.py
```

`outputs/lfp_planning_recipe.csv` is the starting coat, electrolyte, fill, formation plan, and planning masses, including a geometric 0.3 mm can shell. Tab and wrap masses are not on that bill. `outputs/nfpp_planning_recipe.csv` is the NFPP planning coat, aluminum collectors, electrolyte, −40 °C fill hold, and the EES 2025 modeled prismatic cell masses. `outputs/electrode_balance.csv` is kilograms and active-material dollars per started kWh. `outputs/yield_sensitivity.csv` is the same materials after scrap, plus a cost index fit to Ola’s November 2026 yield statements. `outputs/cellest_factory_cost.csv` is the CellEst 3.0 full-cell cost by format. `outputs/lfp_line_scrap.csv` is the 90% planning line: recoat, black mass, and lost scrap on 10 GWh started. `outputs/lfp_powder_window.csv` is the LFP receiving spec. `outputs/graphite_powder_window.csv` is the anode receiving spec. `outputs/nfpp_powder_window.csv` and `outputs/hard_carbon_window.csv` are the NFPP and hard-carbon receiving specs. `outputs/lfp_plant_buy.csv` and `outputs/nfpp_plant_buy.csv` are the net element purchases for a 10 GWh start. `outputs/lfp_precursor_buy.csv`, `outputs/nfpp_precursor_buy.csv`, and `outputs/graphite_precursor_buy.csv` are the stoichiometric precursor purchases. `outputs/lfp_cell_material_buy.csv` and `outputs/nfpp_cell_material_buy.csv` are the 10 GWh cell-material buys. `outputs/motor_comparison.csv` is the 150 kW motor comparison. `outputs/lfp_processes.csv`, `outputs/lfp_components.csv`, and `outputs/lfp_machines.csv` are the minimum LFP cell line: 21 processes, the cell bill, and 14 machine designs. `outputs/nfpp_processes.csv`, `outputs/nfpp_components.csv`, and `outputs/nfpp_machines.csv` are the NFPP cell line: 21 processes, aluminum on both electrodes, and the same 14 machine designs. `outputs/raw_to_cell.csv` is the LFP feedstock path. `outputs/nfpp_raw_to_cell.csv` is the NFPP feedstock path. `outputs/heat_treatments.csv` and `outputs/nfpp_heat_treatments.csv` are the heat steps, with published ranges and no setpoint locked. Machine assemblies are `cad/step/*.step`. `outputs/project_gates.csv` separates the closed design from the measurements this line has not made.

The balance uses CellEst 3.0 Table 1 capacities and prices, an N/P ratio of 1.10, and cathode-minus-anode voltage. It prices cathode and anode powders only. Labor and pack hardware are not priced.

## Projects

1. `projects/01-lfp-cell-factory.md` — prismatic LFP line and the 70 / 85 / 90% yield gates.
2. `projects/02-cathode-and-anode.md` — iron phosphate, LFP powder, and graphite.
3. `projects/03-sodium-ion-storage.md` — NFPP | hard carbon for stationary storage.
4. `projects/04-ree-free-motors.md` — induction or externally excited motors, kept off the cell line.
