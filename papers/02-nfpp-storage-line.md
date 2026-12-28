# NFPP and hard carbon as the lithium-free storage line

Punya Malaiya Jain  
Design note, 28 December 2026

## Abstract

NFPP, Na4Fe3(PO4)2(P2O7), with a hard-carbon anode is the second cell line. It drops lithium, nickel, cobalt, and graphite. CellEst 3.0 prices a prismatic NFPP cell at $57.3/kWh, $1.2/kWh above prismatic LFP in the same China gigafactory case. This note adds a planning coat from a published NFPP pouch cell, a modeled prismatic cell bill, the cell line, the receiving windows, the precursor buy, and the feedstock path that makes NFPP and hard carbon. Cold capacity and cycle life stay unmeasured on this line.

## 1. Electrode balance

CellEst Table 1 gives NFPP 128 mAh/g at 3.1 V and $4.13/kg, and hard carbon 325 mAh/g at 0.2 V and $5.2/kg. Cell voltage is 2.90 V. At N/P = 1.10 the started cathode is 2.694 kg/kWh and the started anode is 1.167 kg/kWh. Sodium, iron, phosphorus, and anode carbon are 0.397, 0.724, 0.535, and 1.167 kg/kWh. Lithium, nickel, cobalt, and rare earths are zero. Active-material cost is $17.20 per started kWh. That powder figure is not a cell quote. CellEst already found that lower cell energy raises production cost per kWh enough to put NFPP about level with LFP once housing, separator, and electrolyte are counted.

The EES 2025 modeled cell uses NFPP at 127.8 mAh/g and 3.2 V. The electrode balance here stays on the CellEst figures.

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

## 4. Modeled prismatic cell bill

Voß et al., Energy & Environmental Science, 2025, doi:10.1039/d5ee00415b, Table 3, modeled a prismatic NFPP | hard-carbon cell of 235.6 Wh and 1870.4 g, 126.0 Wh/kg. The housing is 300 × 100 × 30 mm and 330 g. Dividing those published gram masses by 0.2356 kWh gives:

| Material | kg per modeled kWh |
| --- | --- |
| NFPP | 2.694 |
| Cathode aluminum foil | 0.181 |
| Hard carbon | 1.277 |
| Anode aluminum foil | 0.198 |
| Separator | 0.188 |
| Electrolyte | 1.835 |
| Housing | 1.401 |
| Modeled cell | 7.939 |

That modeled cell uses a 96/2/2 cathode and a hard-carbon anode that includes carbon black. Those fractions stay on the modeled bill. They do not replace the ChemSusChem planning coat. The masses are from a modeled cell, not from a cell made on this line. The EES LFP housing of the same 330 g is a different cell and is not mixed into the LFP blade bill.

## 5. Cell line

The NFPP cell line has the same 21 processes and the same 14 machine designs as the LFP line. Both electrodes coat aluminum foil. Copper foil, the copper drum, and the copper anode tab stay off this line. Both tabs are aluminum. The slitter does not need a copper clean-down. The dry-room fill hold is −40 °C. Formation starts from the conventional ChemSusChem protocol: rest 24 h, charge at 0.1C to 1.80 V, then at 0.2C to 3.10 V. Sixteen materials stay in the cell. The lists are `outputs/nfpp_processes.csv`, `outputs/nfpp_components.csv`, and `outputs/nfpp_machines.csv`.

## 6. Receiving windows

NFPP capacity stays the CellEst floor of 128 mAh/g, at or below $4.13/kg. The physical window is the Gelon NFPP-A2 listing: first-cycle efficiency at least 87%, D50 at most 6.0 µm, D90 at most 12 µm, moisture at most 1000 ppm, magnetic material at most 1.5 ppm, sodium 13.5–15.5 wt%, iron 23–27 wt%, phosphorus 17.5–20.5 wt%, and carbon coat 1.1–1.5 wt%. Gelon's own discharge floor is 95 mAh/g, so a lot that only meets the Gelon sheet still fails this line.

Hard-carbon capacity stays the CellEst floor of 325 mAh/g, at or below $5.2/kg. The physical window is the NHC-B1 listing: first-cycle efficiency at least 92%, D50 8.0–11.0 µm, D90 14.0–22.0 µm, moisture at most 0.2%, ash at most 1.0%, tap density at least 0.75 g/cm³, and specific surface area 2–6 m²/g. The NHC-B1 typical capacity is 324.6 mAh/g, so a typical lot of that grade still fails. Kuraray Type 2 sodium discharge near 298 mAh/g also fails. Retail prices are not the CellEst gates.

## 7. Feedstock path

Eighteen steps make the NFPP cell-line materials. Iron phosphate reuses the LFP precipitation, filtration, and spray dry. NFPP slurry is sand-milled from FePO4, Na2CO3, H3PO4, glucose, and water, then spray-dried and calcined. The sand mill is the mixer on that path. The `nfpp_mixer` STEP assembly is an unused alternative and is not on the path. Hard carbon starts from pitch: pre-oxidation, then carbonization, then milling. Aluminum foil, separator, and cans reuse the LFP plants. Copper foil is not on this line. NaPF6 is bought.

Spray-dry examples sit at inlet 180 °C or 250 °C, with outlet about 80 °C. NFPP calcination sits in 500–700 °C. The lot sweep starts at 550 °C. Pitch pre-oxidation is 100–300 °C. Hard-carbon carbonization is 1000–1500 °C. None of these setpoints is locked.

On a 10 GWh start at the same 90% planning yield and 80% recoat credit, the NFPP buy is 3,864 t sodium, 7,040 t iron, 5,206 t phosphorus, and 11,348 t anode carbon. Lithium, nickel, cobalt, and rare earths are 0 t.

The same net powders, scaled by the EES 2025 stoichiometric factors with no processing losses, buy 18,074 t FePO4, 8,461 t Na2CO3, 3,903 t H3PO4, and 3,274 t glucose for the cathode, plus 18,074 t FeSO4, 11,748 t H3PO4, 1,988 t H2O2, and 4,880 t NaOH to make the FePO4. Table S32 prints 0.91 kg of FePO4 output, but its inputs match the stoichiometry of 1 kg FePO4, so they are read per kilogram. Pitch hard carbon uses a 65% yield, so the net hard-carbon mass buys 17,459 t pitch. Those figures are planning precursor masses.

The 10 GWh NFPP coat buy, with powders net of recoat, is 26,195 t NFPP, 11,348 t hard carbon, 278 t carbon black, 28 t CNT, 528 t PVDF, 246 t CMC, and 369 t SBR. The EES modeled inactive buy, kept separate from the ChemSusChem coat, is 3,786 t aluminum foil, 1,885 t separator, 18,353 t electrolyte, and 14,007 t housing.

## 8. What the second line still has to measure

An NFPP lot must pass the receiving window, including 128 mAh/g at or below $4.13/kg. A hard-carbon lot must pass the receiving window, including 325 mAh/g at or below $5.2/kg. Cold capacity and cycle life are measured on the first NFPP lot. The comparison point for the cold test is the IEA February 2026 statement that recent sodium-ion cells can retain about 90% of nominal capacity at −40 °C. That statement is not a plant number.

## Sources

- CellEst 3.0 Table 1 and Fig. 3.
- ChemSusChem, 2025, doi:10.1002/cssc.202500389, electrode recipe, electrolyte, dry-room dew point, and conventional formation start.
- Voß et al., Energy & Environmental Science, 2025, doi:10.1039/d5ee00415b, Table 3 and SI, modeled prismatic NFPP bill, NFPP synthesis path, and pitch hard-carbon path.
- Patent CN118083938A spray-dry and 550 °C calcination example, used only as a published route, not a locked setpoint.
- Gelon NFPP-A2 listing, December 2026, for the NFPP physical receiving window. Capacity stays the CellEst floor.
- NHC-B1 listing for the hard-carbon physical receiving window. Capacity stays the CellEst floor.
- IEA sodium-ion note, February 2026, used only as the cold-test comparison point.
