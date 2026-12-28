# 05 — Plant energy, carbon, and renewable supply

`src/battery_mfg/energy.py` adds feedstock utilities from the EES 2025 inventories to the Degen and Schütte cell-production reference. A 10 GWh LFP start uses 378 GWh of electricity and 366 GWh of gas. A 10 GWh NFPP start uses 232 GWh of electricity and 391 GWh of gas. Synthetic graphite accounts for most of the difference in electricity.

`src/battery_mfg/renewables.py` sizes solar PV and onshore wind to match that yearly electricity with IRENA 2024 capacity factors. LFP needs 248 MW of solar or 127 MW of wind.

## Gate

Meter electricity and gas on the first line and compare them with the planning inventory.

## Outputs

`outputs/feedstock_utilities.csv`, `outputs/cell_energy.csv`, `outputs/energy_totals.csv`, `outputs/carbon_footprint.csv`, `outputs/hard_carbon_options.csv`, `outputs/solvent_demand.csv`, and `outputs/renewable_supply.csv`.
