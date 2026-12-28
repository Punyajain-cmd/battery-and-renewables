# 07 — Scrap recovery

`src/battery_mfg/recycling.py` inventories the material left in electrode scrap, assembly scrap, and reject cells. A 10 GWh LFP start leaves 67.6 t of lithium and 383 t of copper. The recovery route discharges, shreds, and separates scrap, then leaches lithium and returns FePO4 and Li2CO3 to LFP synthesis.

Recovery figures are the Regulation (EU) 2023/1542 targets. They are not measured yields.

## Gate

Return recovered FePO4 and Li2CO3 to LFP synthesis and pass the receiving window.

## Outputs

`outputs/scrap_inventory.csv`, `outputs/recovery_targets.csv`, and `outputs/recycling_steps.csv`.
