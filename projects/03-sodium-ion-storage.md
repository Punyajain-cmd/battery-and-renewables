# 03 — NFPP sodium-ion for stationary storage

Use sodium iron phosphate pyrophosphate (NFPP, Na4Fe3(PO4)2(P2O7)) with a hard-carbon anode for grid and commercial storage. This cell drops lithium, nickel, cobalt, and graphite. Layered NaNFM111 is the comparison case, because it still uses nickel and manganese.

## Factory cost

CellEst 3.0 Fig. 3 prices a prismatic NFPP cell at $57.3/kWh and a prismatic LFP cell at $56.1/kWh in its China gigafactory case. Powder-only math makes NFPP look cheaper. Once production cost is included, LFP is the nickel-free cell to run first. NFPP remains the lithium-free storage candidate, $1.2/kWh above that LFP case. Prismatic NaNFM is $54.4/kWh and still contains nickel, so it stays a comparison, not the first line.

## Why storage first

CellEst 3.0 puts NFPP practical capacity at 128 mAh/g and 3.1 V versus 150 mAh/g and 3.3 V for LFP. The electrode balance here gives NFPP a lower active-material dollar per kWh than LFP at the published powder prices, and a heavier cell. Stationary racks can carry that mass. Passenger cars feel it as range.

CellEst also found that lower cell energy raises production cost per kWh enough to put NFPP about level with LFP once housing, separator, and electrolyte are counted. Active-material savings are not a full cell quote.

## Decision

The first factory line is prismatic LFP. NFPP is the second line for storage, $1.2/kWh higher in the CellEst prismatic case, with lithium, nickel, cobalt, graphite, and rare earths all at zero in the cell model.

## Planning recipe

`src/battery_mfg/nfpp.py` holds the planning coat from a published 1.03 Ah NFPP | hard-carbon pouch cell: cathode 97/1/0.1/1.9 NFPP, carbon black, CNT, PVDF; anode 95/2/3 hard carbon, CMC, SBR; both coats on aluminum foil; 1 M NaPF6 in EC/EMC 3:7 by weight plus 1 wt% FEC; dry-room hold −40 °C. Per started kWh the planning coat is 2.777 kg cathode and 1.229 kg anode. Foil, separator, and electrolyte masses stay off that bill. Read `outputs/nfpp_planning_recipe.csv`.

## Still measured on the first lot

Cold capacity and cycle life are not taken from a datasheet into the plant number. The comparison point for the cold test is the IEA's February 2026 statement that recent sodium-ion cells can retain about 90% of nominal capacity at −40°C.

## Gate

Before a pilot coater:

- Hard-carbon price and capacity against the CellEst reference of 325 mAh/g and $5.2/kg.
- A cycle-life target for daily storage, stated in cycles to 80% capacity.
- A cold-temperature capacity check, because sodium-ion’s practical advantage shows up there.

## Measure

Sodium, iron, and phosphorus kilograms per started kWh. Lithium, nickel, cobalt, graphite, and rare earths should all stay at zero for the NFPP cell.
