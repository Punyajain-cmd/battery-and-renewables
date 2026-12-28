# 02 — LFP cathode powder and graphite anode

A cell factory that coats imported powder still depends on the midstream. In 2024, China produced about 98% of LFP cathode material and about 93% of battery anode material (IEA Global Critical Minerals Outlook 2025). Cathode active material is 25–30% of LFP cell production cost in China (IEA Global EV Outlook 2026).

## Receiving spec

`src/battery_mfg/powder.py` is the coater window. An LFP lot is accepted only when every limit in `outputs/lfp_powder_window.csv` passes and the delivered price is at or below $6/kg. A graphite lot is accepted only when every limit in `outputs/graphite_powder_window.csv` passes and the price is at or below $7.5/kg. The graphite particle-size band is D50 14–18 µm, from the Xingyao XYSM-2 standard column.

## Gate

The original request was a powder specification a coater can run:

- Iron phosphate precursor route, impurity limits, and particle-size window.
- LFP cathode capacity target, consistent with about 150 mAh/g practical discharge capacity.
- Anode carbon: synthetic graphite or a blend, capacity near 360 mAh/g, and the price per kilogram against the CellEst reference of $7.5/kg.

Price the on-site powder against imported LFP at the CellEst reference of $6/kg. If the local powder misses the impurity window, the cell line in project 01 cannot use it.

## On-site route

`src/battery_mfg/raw.py` makes the cathode from iron sulfate, phosphoric acid, lithium carbonate, and glucose, and makes the anode from coke and pitch. `src/battery_mfg/heat.py` holds the heat steps. No calcination or graphitization setpoint is locked until the powder passes the receiving spec above.

## Measure

Kilograms of lithium, iron, phosphorus, and anode carbon per good kWh, and the share of each kilogram made on site. The electrode-balance model in `src/battery_mfg` is the starting bill. The stoichiometric precursor buy for a 10 GWh start is in `outputs/lfp_precursor_buy.csv`: 18,434 t FePO4, 4,457 t Li2CO3, 2,633 t glucose, 18,434 t FeSO4, 11,982 t H3PO4, 2,028 t H2O2, and 4,977 t NaOH, net of recoat. Graphite buys 10,946 t green coke, in `outputs/graphite_precursor_buy.csv`. Those factors are EES 2025 SI Tables S5, S31, and S32. Table S32 prints 0.91 kg of FePO4 output, but its inputs match the stoichiometry of 1 kg FePO4, so they are read per kilogram. The factors have no processing losses.
