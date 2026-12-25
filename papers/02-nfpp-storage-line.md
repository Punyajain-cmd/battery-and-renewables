# NFPP and hard carbon as the lithium-free storage line

Punya Malaiya Jain  
Design note, 25 December 2026

## Abstract

NFPP, Na4Fe3(PO4)2(P2O7), with a hard-carbon anode is the second cell line. It drops lithium, nickel, cobalt, and graphite. CellEst 3.0 prices a prismatic NFPP cell at $57.3/kWh, $1.2/kWh above prismatic LFP in the same China gigafactory case. This note adds a planning coat recipe, collector choice, electrolyte, fill hold, and coat bill from a published NFPP pouch cell. Cold capacity and cycle life stay unmeasured on this line.

## 1. Electrode balance

CellEst Table 1 gives NFPP 128 mAh/g at 3.1 V and $4.13/kg, and hard carbon 325 mAh/g at 0.2 V and $5.2/kg. Cell voltage is 2.90 V. At N/P = 1.10 the started cathode is 2.694 kg/kWh and the started anode is 1.167 kg/kWh. Sodium, iron, phosphorus, and anode carbon are 0.397, 0.724, 0.535, and 1.167 kg/kWh. Lithium, nickel, cobalt, and rare earths are zero. Active-material cost is $17.20 per started kWh. That powder figure is not a cell quote. CellEst already found that lower cell energy raises production cost per kWh enough to put NFPP about level with LFP once housing, separator, and electrolyte are counted.

## 2. Planning recipe

The planning coat follows a published 1.03 Ah NFPP | hard-carbon pouch cell (ChemSusChem, 2025, doi:10.1002/cssc.202500389):

- Cathode: 97 wt% NFPP, 1 wt% carbon black, 0.1 wt% CNT, 1.9 wt% PVDF, in NMP, dried at 80 °C.
- Anode: 95 wt% hard carbon, 2 wt% CMC, 3 wt% SBR, in water, dried at 80 °C.
- Both coats sit on aluminum foil. Sodium does not require the copper anode foil that the LFP line uses.
- Electrolyte: 1 M NaPF6 in EC/EMC 3:7 by weight, plus 1 wt% FEC. The salt is bought.
- The published cells were assembled in a dry room below −40 °C. That is the planning fill hold.
- Formation start is the conventional protocol from the same study: rest 24 h, charge at 0.1C to 1.80 V, then at 0.2C to 3.10 V, then age at least 24 h.

The faster formation protocols and the cycle-retention figures in that paper are results from those pouch cells. They are not results from this line.

## 3. Planning coat bill

Per started kWh:

| Material | kg per started kWh |
| --- | --- |
| NFPP | 2.694 |
| Carbon black | 0.028 |
| CNT | 0.003 |
| PVDF | 0.053 |
| Cathode coat | 2.777 |
| Hard carbon | 1.167 |
| CMC | 0.025 |
| SBR | 0.037 |
| Anode coat | 1.229 |

Foil, separator, electrolyte, can, tab, and wrap masses stay off this bill. No NFPP cell geometry is attached to the design, so those masses cannot be calculated from sheet area the way the LFP bill calculates foil area.

## 4. What the second line still has to measure

An NFPP lot must reach 128 mAh/g at or below $4.13/kg. A hard-carbon lot must reach 325 mAh/g at or below $5.2/kg. Cold capacity and cycle life are measured on the first NFPP lot. The comparison point for the cold test is the IEA February 2026 statement that recent sodium-ion cells can retain about 90% of nominal capacity at −40 °C. That statement is not a plant number.

An on-site NFPP powder route is not closed. The second line starts from powder that passes the capacity and price gate above.

## Sources

- CellEst 3.0 Table 1 and Fig. 3.
- ChemSusChem, 2025, doi:10.1002/cssc.202500389, electrode recipe, electrolyte, dry-room dew point, and conventional formation start.
- IEA sodium-ion note, February 2026, used only as the cold-test comparison point.
