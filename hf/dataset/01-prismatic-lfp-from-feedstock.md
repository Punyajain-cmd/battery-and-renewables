# Prismatic LFP cells from traded feedstocks

Punya Malaiya Jain  
Design note, 28 December 2026

## Abstract

This note records a first-principles design for a prismatic lithium iron phosphate cell line that starts from traded feedstocks and uses no nickel, cobalt, or rare earths in the cell. The first line is prismatic LFP at the CellEst 3.0 China gigafactory cost of $56.1/kWh. NFPP is kept as the lithium-free storage alternative at $57.3/kWh. Motors stay off the cell line: an externally excited machine where the rotor can be cooled, otherwise induction. Planning recipes, heat starts, and the cell bill are labeled as planning. Measurement gates stay open because this line has not run.

## 1. Why this cell

CellEst 3.0 prices prismatic cells in its China gigafactory case at $56.1/kWh for LFP, $57.3/kWh for NFPP, $54.4/kWh for NaNFM, and $69.2/kWh for NMC811. NaNFM is cheaper than LFP in that table and still contains nickel, so it is not the first line. Powder-only arithmetic makes NFPP look cheaper than LFP. Once factory cost is included, LFP is the nickel-free cell to run first.

The electrode balance uses CellEst Table 1 capacities and prices, cell voltage equal to cathode potential minus anode potential, and an N/P ratio of 1.10. LFP is 150 mAh/g at 3.3 V and $6/kg. Graphite is 360 mAh/g at 0.1 V and $7.5/kg. The cell voltage is 3.20 V. Started cathode mass is 2.083 kg/kWh and started anode mass is 0.955 kg/kWh. Started lithium, iron, phosphorus, and anode carbon are 0.092, 0.737, 0.409, and 0.955 kg/kWh. Active-material cost is $19.66 per started kWh. Rare earths in the cell are zero.

A 1 GWh fleet of 60 kWh packs is 16,667 vehicles. A 100 kW permanent-magnet motor uses about 0.6 kg of rare-earth oxide, so that fleet would use 10.0 t if every motor were permanent-magnet. The cells use none. The 150 kW comparison keeps the permanent-magnet machine as the benchmark only: 33.2 kg, 2.05 kg NdFeB, 96.8% peak efficiency. With rotor cooling the program motor is externally excited, 36.7 kg and 0 kg magnet. Without rotor cooling it is induction, 47.0 kg and 0 kg magnet.

## 2. Feedstock path and cell line

Twenty-three feedstock steps turn iron sulfate, phosphoric acid, lithium carbonate, glucose, coke, pitch, aluminum, copper, polyethylene, and bought LiPF6 into the materials the cell line receives. LiPF6 salt synthesis stays off the line. Copper foil is plated on a drum. The cell line itself has 21 processes, 16 materials that stay in the cell, and 14 machine designs, 17 units before extra formation channels. Cathode and anode do not share a mixer, coater, or calender. One slitter runs both campaigns after a clean-down. The dry room runs from stack through fill. Formation, age, and grade share one channel design.

Forty-one editable STEP machine assemblies sit in `cad/step`, alongside twelve cell, system, and site models. They are mechanism models for editing. They are not tolerance drawings. The calender planning design is a 300 mm web, 300 mm rolls, 340 mm face, and a 1000 N/mm design line load, which is 340 kN at the nip. Midspan deflection of a simply supported steel roll is 2.19 µm. That load is machine capability. It is not a load this electrode has been shown to need.

## 3. Planning recipes and the cell bill

The cathode planning coat is 94 wt% LFP, 3 wt% carbon black, and 3 wt% PVDF, at 50 wt% solids in NMP. The anode planning coat is 98 wt% graphite, 1 wt% CMC, and 1 wt% SBR, with no carbon black, at 45 wt% solids in water. The electrolyte start is 1 M LiPF6 in EC/EMC 3:7 by weight, plus 2 wt% VC, with water at or below 20 ppm. The fill hold is −50 °C, the warm end of the published extra-dry fill band. Formation starts from the published industrial ranges at 25 °C, charge window 2.5–3.65 V.

Per started kWh the planning bill is:

| Material | kg per started kWh |
| --- | --- |
| LFP | 2.083 |
| Cathode coat | 2.216 |
| Graphite | 0.955 |
| Anode coat | 0.974 |
| Aluminum foil | 0.183 |
| Copper foil | 0.391 |
| Separator | 0.117 |
| Electrolyte | 0.406 |
| Can shell | 0.301 |

Foil area treats the blade-cell 3.0 mAh/cm² as one coated face, so the foil carries 6.0 mAh/cm². Aluminum foil is 13 µm at 2700 kg/m³. Copper foil is 8 µm at 8960 kg/m³, with anode area scaled by the blade sheet sizes. Separator mass uses 0.011 kg/m² on the anode foil area. Electrolyte mass uses a planning fill of 1.3 g/Ah.

The can shell uses the Yang and Wang blade-cell outer size of 118 × 905 × 13.5 mm and a 0.3 mm aluminum wall. That wall is the Blade case thickness cited from BYD patents in Cell Reports Physical Science, 2026, and the side-wall thickness measured on a different 135 Ah Blade cell in 2025. The shell treats lid and walls as the same thickness. It is a geometric estimate, not a weighed can from the 202 Ah cell. The same table gives a modeled cell weight of 3493.7 g, which is 5.405 kg per started kWh at 202 Ah and 3.2 V. Tab and wrap masses stay off the bill because no published mass is attached to those parts.

On a 10 GWh start at the 90% planning yield, the line ships 9.000 GWh. After an 80% recoat credit, the buy is 891 t lithium, 7,171 t iron, 3,977 t phosphorus, and 9,285 t anode carbon. Nickel, cobalt, and rare earths are 0 t. The 90% split is a planning model fitted to public yield statements. Counted cells replace it.

The same net cathode powder, scaled by the EES 2025 stoichiometric factors with no processing losses, buys 18,434 t FePO4, 4,457 t Li2CO3, and 2,633 t glucose. Making that FePO4 buys 18,434 t FeSO4, 11,982 t H3PO4, 2,028 t H2O2, and 4,977 t NaOH. Table S32 prints 0.91 kg of FePO4 output, but its inputs match the stoichiometry of 1 kg FePO4, so they are read per kilogram. Synthetic graphite buys 10,946 t green coke, from the EES factor of 1.179 kg green coke per kg graphite. The SI omitted the pitch coat, so no pitch-coat mass is added. Those figures are planning precursor masses. They are not a weighed plant inventory.

The 10 GWh LFP cell-material buy, with powders net of recoat, is 20,257 t LFP, 9,285 t graphite, 665 t carbon black, 665 t PVDF, 97 t CMC, 97 t SBR, 1,828 t aluminum foil, 3,911 t copper foil, 1,170 t separator, 4,063 t electrolyte, and 3,007 t geometric can shell. VC is 81 t, which is 2 wt% of that electrolyte mass. Tab and wrap stay off the buy. Copper foil includes the 39th anode sheet. Separator mass counts one layer on each of the 76 coated cathode faces.

## 4. Heat treatments

Twenty heat steps have published ranges. None is locked. LFP calcination stays inside 600–750 °C under inert gas. A published 650 °C lot reached 151.2 mAh/g, under the 154 mAh/g receiving floor, so 650 °C is not the setpoint. The lot sweep starts at 700 °C. Cathode coat dry starts at 90 °C, anode coat dry at 80 °C, vacuum dry at 120 °C, calender rolls at 85 °C, and formation at 25 °C. The lot locks each setpoint after it passes.

## 5. What remains measured

The LFP powder must pass the receiving window, including 154 mAh/g, at or below $6/kg. Graphite must pass D50 14–18 µm and 355–365 mAh/g, at or below $7.5/kg. The planning recipes still have to coat, fill, and cycle on this line. NFPP cold capacity and cycle life are not taken from a datasheet into a plant number. The IEA February 2026 statement that recent sodium-ion cells can retain about 90% of capacity at −40 °C is the comparison point for that test.

## Sources

- CellEst 3.0, Ruppert et al., Journal of Power Sources Advances 36 (2025) 100190, Table 1 and Fig. 3.
- Ola shareholder letter via Business Today, 13 November 2026, yield statements used only as ramp checkpoints.
- Gelon LFP-E80 and IBUvolt LFP402 datasheets for the LFP receiving window.
- Xingyao XYSM-2 standard column for the graphite receiving window.
- Warwick LFP formulation study, Batteries 2023, for the 94 wt% cathode floor.
- Yang and Wang blade LFP cell design table for foil thickness, areal capacity, sheet size, outer size, and modeled cell weight.
- BYD Blade 0.3 mm aluminum case, cited from patents in Cell Reports Physical Science, 2026; 0.3 mm side wall on a 135 Ah Blade teardown, Cell Reports Physical Science, 2025.
- Voß et al., Energy & Environmental Science, 2025, doi:10.1039/d5ee00415b, SI Tables S5, S31, and S32, green-coke, LFP, and FePO4 precursor factors.
- FBICRC formation and dry-room tables, 2021.
- Solvionic E061 water limit.
- HKUST Li & Fung supply-chain report, December 2025, for rare-earth oxide per 100 kW of permanent-magnet motor.
- 150 kW, 350 Nm, 400 V motor white paper for the three machine masses.
