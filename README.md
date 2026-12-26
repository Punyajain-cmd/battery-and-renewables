# Battery and renewables

Design closed: prismatic LFP cells made from traded feedstocks, with NFPP kept as the lithium-free storage alternative, and an externally excited motor wherever rotor cooling is available. Sixteen design choices are closed. The LFP planning recipe and cell bill are in `outputs/lfp_planning_recipe.csv`. The NFPP planning coat and the modeled prismatic cell bill are in `outputs/nfpp_planning_recipe.csv`. Eight gates stay open until a lot is measured. They are listed in `outputs/project_gates.csv`. Design notes are in `papers/`. The public page is `docs/index.html`.

| Choice | Result |
| --- | --- |
| Cell | Prismatic LFP at $56.1/kWh. Rare earths in the cell: 0. |
| Storage alternative | Prismatic NFPP at $57.3/kWh. No lithium, nickel, or cobalt. |
| Rejected cheaper cell | Prismatic NaNFM at $54.4/kWh, because it still contains nickel. |
| Motor, rotor cooling available | Externally excited synchronous, 36.7 kg, 0 kg magnet. |
| Motor, no rotor cooling | Induction, 47.0 kg, 0 kg magnet. |
| Benchmark motor, not chosen | Permanent-magnet, 33.2 kg, 2.05 kg NdFeB, 96.8% peak efficiency. |

A 10 GWh LFP start ships 9 GWh. After powder from recoat scrap is returned to the slurry, that run buys 891 t of lithium, 7,171 t of iron, 3,977 t of phosphorus, and 9,285 t of anode carbon. A 10 GWh NFPP start on the same planning yield buys 3,864 t of sodium, 7,040 t of iron, 5,206 t of phosphorus, and 11,348 t of anode carbon. Nickel, cobalt, and rare earths are 0 t on both lines. The buy lists are `outputs/lfp_plant_buy.csv` and `outputs/nfpp_plant_buy.csv`.

LFP powder still has to pass `outputs/lfp_powder_window.csv` at $6/kg or less. Graphite has to pass `outputs/graphite_powder_window.csv`: D50 14–18 µm, reversible capacity 355–365 mAh/g, and $7.5/kg or less. That window is the Xingyao XYSM-2 standard column. The electrode balance still sizes the anode at 360 mAh/g, which sits inside the band.

NFPP cold capacity and cycle life are not closed with a plant number. The first NFPP lot still has to be measured. The IEA's 2026 note that recent sodium-ion cells can hold about 90% of capacity at −40°C is the comparison point for that test, not a result from this line.

## Run the baseline

From this directory:

```powershell
$env:PYTHONPATH = "src"
python -m battery_mfg
python -m unittest discover -s tests
python cad\build_machines.py
```

`outputs/lfp_planning_recipe.csv` is the starting coat, electrolyte, fill, formation plan, and planning masses, including a geometric 0.3 mm can shell. Tab and wrap masses are not on that bill. `outputs/nfpp_planning_recipe.csv` is the NFPP planning coat, aluminum collectors, electrolyte, −40 °C fill hold, and the EES 2025 modeled prismatic cell masses. `outputs/electrode_balance.csv` is kilograms and active-material dollars per started kWh. `outputs/yield_sensitivity.csv` is the same materials after scrap, plus a cost index fit to Ola’s November 2026 yield statements. `outputs/cellest_factory_cost.csv` is the CellEst 3.0 full-cell cost by format. `outputs/lfp_line_scrap.csv` is the 90% planning line: recoat, black mass, and lost scrap on 10 GWh started. `outputs/lfp_powder_window.csv` is the LFP receiving spec. `outputs/graphite_powder_window.csv` is the anode receiving spec. `outputs/lfp_plant_buy.csv` and `outputs/nfpp_plant_buy.csv` are the net purchases for a 10 GWh start. `outputs/motor_comparison.csv` is the 150 kW motor comparison. `outputs/lfp_processes.csv`, `outputs/lfp_components.csv`, and `outputs/lfp_machines.csv` are the minimum cell line: 21 processes, the cell bill, and 14 machine designs. `outputs/raw_to_cell.csv` is the LFP feedstock path. `outputs/nfpp_raw_to_cell.csv` is the NFPP feedstock path. `outputs/heat_treatments.csv` and `outputs/nfpp_heat_treatments.csv` are the heat steps, with published ranges and no setpoint locked. Machine assemblies are `cad/step/*.step`. `outputs/project_gates.csv` separates the closed design from the measurements this line has not made.

The balance uses CellEst 3.0 Table 1 capacities and prices, an N/P ratio of 1.10, and cathode-minus-anode voltage. It prices cathode and anode powders only. Labor and pack hardware are not priced.

## Projects

1. `projects/01-lfp-cell-factory.md` — prismatic LFP line and the 70 / 85 / 90% yield gates.
2. `projects/02-cathode-and-anode.md` — iron phosphate, LFP powder, and graphite.
3. `projects/03-sodium-ion-storage.md` — NFPP | hard carbon for stationary storage.
4. `projects/04-ree-free-motors.md` — induction or externally excited motors, kept off the cell line.
