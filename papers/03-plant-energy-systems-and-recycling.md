# Plant energy, battery systems, and scrap recovery

Punya Malaiya Jain  
Design note, 28 December 2026

## Abstract

This note extends the prismatic LFP and NFPP cell designs to the factory around them and the products made from them. It covers electrode geometry, electrolyte and solvent demand, yearly energy and carbon, machine counts, a vehicle pack, a storage container, the motor fleet, scrap recovery, renewable supply, and a quality plan. Every figure is a planning calculation for a 10 GWh start. Neither line has run.

## 1. Electrode stack

The LFP blade cell stacks 38 double-coated cathodes, 39 double-coated anodes, and 76 separator layers. At the published coat thicknesses that stack is 12.50 mm, inside a 12.9 mm inner can. The cathode carries 21.3 mg/cm² of coat per face and the anode 9.35 mg/cm². The calculated anode thickness is 57.5 µm against the published 56.8 µm. The calculated cathode thickness is 88.2 µm against the published 75.6 µm, so the published thickness stays the calender target. The cell is 185 Wh/kg and 448 Wh/L.

Reading the EES 2025 NFPP masses back into areas gives 66 cathode sheets, 68 anode sheets, and 136 separator layers, with 2.56 mAh/cm² per cathode face. That cell is 126 Wh/kg and 262 Wh/L.

## 2. Electrolyte and solvents

Interpolating the measured 25 °C density of LiPF6 in EMC:EC 7:3 gives 1.192 g/cm³ at 1.0 M. The finished LFP electrolyte is 12.5 wt% LiPF6, 25.7 wt% EC, 59.9 wt% EMC, and 2.0 wt% VC. A 10 GWh start needs 507 t LiPF6, 1,042 t EC, 2,432 t EMC, and 81 t VC.

| Line | Solvent | Circulating t/year | Makeup t/year |
| --- | --- | --- | --- |
| LFP cathode | NMP | 22,163 | 443 |
| LFP anode | water | 11,909 | 11,909 |
| NFPP cathode | NMP | 11,903 | 238 |
| NFPP anode | water | 12,285 | 12,285 |

NMP recovery is 98%. NFPP solids contents are the EES modeled values.

## 3. Energy and carbon

| Yearly energy, GWh | LFP | NFPP |
| --- | --- | --- |
| Feedstock electricity | 176.5 | 30.6 |
| Feedstock gas | 152.0 | 176.9 |
| Cell electricity | 201.1 | 201.1 |
| Cell gas | 213.8 | 213.8 |

Synthetic graphite takes 149 GWh of electricity. Pitch hard carbon needs no purchased energy and leaves 36.9 GWh of surplus heat. Cell energy is the Degen and Schütte reference of 41.48 kWh per kWh of cell, built for a cylindrical NMC622 cell.

The EES whole-cell footprint is 76.1 kg CO2-eq/kWh for LFP with synthetic graphite, 56.5 with natural graphite, and 73.4 for NFPP. On this project's buys, synthetic graphite contributes 25.9 kg/kWh to LFP, and aluminum contributes 27.3 kg/kWh to NFPP because of the modeled housing.

Pitch stays the hard-carbon feed. Coconut shell and lignin have similar or lower footprints, but they need acid washing and large water flows.

## 4. Throughput

On 300 days of round-the-clock operation, the LFP line starts 35.8 cells per minute and the NFPP line 98.3. With two coating passes at 35 m/min, LFP needs 65 coaters on the 300 mm web or 22 on a 750 mm industrial web. Stacking at 60 sheets per minute needs 45 LFP stackers or 212 NFPP stackers. Holding each cell for 1.5 to 3 weeks of formation and aging needs 0.51 to 1.03 million LFP positions.

## 5. Packs, storage, and motors

125 blade cells in series make a 400 V, 80.8 kWh pack. At the BYD Han cell-to-pack ratios it weighs 514 kg and occupies 291 L. One LFP year supplies 111,386 of these packs.

The NFPP storage container uses a 20 ft high-cube envelope. 483 cells in series reach 1,497 V at full charge, and 29 strings hold 3.30 MWh. At 85% round-trip efficiency each cycle delivers 2.81 MWh. One NFPP year supplies 2,727 containers.

Fitting each pack with a 150 kW permanent-magnet motor would use 100 t of rare-earth oxide a year. The externally excited fleet uses none and 947 t of copper.

## 6. Scrap recovery

LFP scrap holds 67.6 t of lithium and 383 t of copper a year. Reject cells are discharged, shredded, and separated. Lithium is leached selectively, leaving FePO4, and precipitated as Li2CO3. Both return to LFP synthesis and must pass the receiving window. At the EU 2031 target of 80% lithium recovery, scrap returns 54.0 t, close to the 55.0 t needed for 6% recycled lithium in the cathode.

## 7. Renewable supply

Matching the LFP line's yearly electricity takes 248 MW of solar PV or 127 MW of onshore wind. The NFPP line takes 152 MW of solar or 78 MW of wind. Four hours of firming storage for the LFP load is 247 MWh, or 75 NFPP containers.

## 8. Quality and limits

The control plan lists 22 checks across both lines. Tolerances for loading, thickness, leak rate, and grading stay open until this line measures them. Scale cases from 1 to 50 GWh and sensitivity to N/P ratio and cathode capacity are in the outputs.

## Sources

- Yang and Wang, Nature Energy 2021, doi:10.1038/s41560-020-00757-7, Supplementary Tables 1 and 2.
- Gorsch et al., Cell Reports Physical Science 2025, BYD Blade teardown.
- Voß et al., Energy & Environmental Science 2025, doi:10.1039/d5ee00415b.
- Jung, Wang, and Monroe, ACS Omega 2023, doi:10.1021/acsomega.3c02088.
- Degen and Schütte, Journal of Cleaner Production 2022, doi:10.1016/j.jclepro.2021.129798.
- Journal of Industrial Ecology 2023, doi:10.1111/jiec.13386, Table 1.
- Mauler et al., International Journal of Production Economics 2021, doi:10.1016/j.ijpe.2020.107982.
- Liu et al., iScience 2021, doi:10.1016/j.isci.2021.102332.
- IEEE Transactions on Engineering Management 2022, doi:10.1109/tem.2022.3144882.
- Trina Solar Elementa 2 Pro datasheet, 2025, and AceOn eTRON 5 MWh specifications.
- NREL Annual Technology Baseline 2025, utility-scale battery storage.
- IRENA, Renewable Power Generation Costs in 2024.
- Regulation (EU) 2023/1542, Article 8 and Annex XII.
- Van Beek et al., ChemSusChem 2025, doi:10.1002/cssc.202402699.
