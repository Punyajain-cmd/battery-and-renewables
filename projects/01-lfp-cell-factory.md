# 01 — LFP prismatic cell factory

Make lithium iron phosphate cells for stationary storage, two-wheelers, three-wheelers, and commercial vehicles. The cell bill of materials has iron, phosphate, lithium, and graphite. It has no nickel, cobalt, or rare earths.

## Gate

Do not add nameplate capacity until one prismatic line holds three numbers at the same time:

- Formation yield at or above 90% of started cells.
- Electrode coating thickness within the process window on both sides of the foil.
- Dew point at the dry-room exit inside the limit the electrolyte fill requires.

Ola’s November 2026 letter put cost parity with bought cells near 70% LFP yield, a 10–15% saving near 85%, and about 90% as the next yield step. Those are the ramp checkpoints for this project.

## Line model

`src/battery_mfg/line.py` rolls a started batch through mix, coat, dry, calender, slit, stack, weld, fill, form, age, and grade. Electrode scrap before stacking is recoat, with an 80% active-material credit back to slurry. Stack, weld, and fill scrap is black mass. Formation, age, and grade scrap is lost to this line. The baseline multiplies to 90% good kWh. `scale_to_yield` keeps the same defect shape at the 70% and 85% checkpoints.

These step yields are a planning split, not a measured week. Replace them with the line’s own counts before using the sheet to release capacity.

Run `python -m battery_mfg` and read `outputs/lfp_line_scrap.csv`.

## Process, parts, and machines

`src/battery_mfg/process.py` is the minimum line for one prismatic LFP cell. Twenty-one processes run from receiving through grade. Sixteen materials stay in the cell. Fourteen machine designs are built, seventeen units before extra formation channels.

The yield model still has eleven steps. Vacuum drying, the short test, and the leak test are on the process list and do not yet have yield numbers.

The cell line still starts from accepted powders, foil, separator, electrolyte, and cans. The plants that make those from traded feedstocks are in `src/battery_mfg/raw.py`. Heat treatments are in `src/battery_mfg/heat.py`. Starting heat temperatures, coat recipes, the electrolyte blend, the −50 °C fill hold, the formation start, and the planning masses per started kWh are in `src/battery_mfg/recipe.py`. Per started kWh the planning bill is 2.216 kg cathode coat, 0.974 kg anode coat, 0.183 kg aluminum foil, 0.391 kg copper foil, 0.117 kg separator, 0.406 kg electrolyte, and 0.301 kg geometric can shell. Tab and wrap masses are not on that bill. No heat setpoint is locked until a lot made on this line passes the receiving window. The stoichiometric precursor buy for a 10 GWh start is in `outputs/lfp_precursor_buy.csv` and `outputs/graphite_precursor_buy.csv`. The cell-material buy is in `outputs/lfp_cell_material_buy.csv`.

Editable machine assemblies are in `cad/step/`. Rebuild them with `python cad/build_machines.py`.

Run `python -m battery_mfg` and read `outputs/lfp_processes.csv`, `outputs/lfp_components.csv`, `outputs/lfp_machines.csv`, `outputs/raw_to_cell.csv`, and `outputs/heat_treatments.csv`.

## Out of scope

Permanent-magnet motors and wind-turbine generators. Those are project 04.
