# 06 — Vehicle packs and storage containers

`src/battery_mfg/systems.py` turns shipped cells into products. The LFP pack is 125 blade cells in series: 400 V, 80.8 kWh, and 514 kg at the BYD Han cell-to-pack ratios. The NFPP container is 483 cells in series and 29 strings in a 20 ft high-cube enclosure, holding 3.30 MWh.

Six assembly steps sort cells, load the tray, weld busbars, fit sensing and cooling, close the enclosure, and test the finished system.

## Gate

Build one string and check isolation, balance, and temperature.

## Outputs

`outputs/systems.csv`, `outputs/assembly_processes.csv`, `outputs/motor_fleet.csv`, `cad/step/vehicle_pack.step`, and `cad/step/storage_container.step`.
