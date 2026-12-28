# 04 — Rare-earth-free motors

Keep this off the cell-factory critical path. Lithium-ion and sodium-ion cells in this program contain no rare earths. The rare-earth load is the NdFeB magnet in a permanent-magnet traction motor, and in some direct-drive wind generators.

The HKUST Li & Fung supply-chain report (December 2025) puts demand at about 0.6 kg of rare-earth oxides per 100 kW of permanent-magnet motor capacity. One gigawatt-hour of 60 kWh packs is 16,667 vehicles. If each has a 100 kW permanent-magnet motor, that fleet uses 10 tonnes of rare-earth oxide. The cells use none.

## Choice

The vehicle class is the white paper's 150 kW, 350 Nm passenger-car design. `src/battery_mfg/motors.py` holds the three machines. With rotor cooling, the program uses the externally excited machine: 36.7 kg and 0 kg of magnet. Without rotor cooling, it uses the induction machine: 47.0 kg and 0 kg of magnet. The permanent-magnet machine is the benchmark at 33.2 kg, 2.05 kg of NdFeB, and 96.8% peak efficiency, and it is not the program motor. The cell paired with any of these motors still contains 0 kg of rare earths.

`outputs/motor_fleet.csv` pairs one 150 kW motor with each of the 111,386 packs a 10 GWh LFP start can supply. Permanent-magnet motors would use 100 t of rare-earth oxide. Externally excited motors use none and 947 t of copper.

## Gate

The comparison requested was one vehicle class, three motors, on efficiency, mass, and magnet mass:

- Permanent-magnet synchronous motor, the baseline.
- Induction motor.
- Externally excited synchronous motor.

Report rare-earth oxide kilograms per vehicle next to rare-earth kilograms per cell. The cell number is the check that the two projects have not been mixed.
