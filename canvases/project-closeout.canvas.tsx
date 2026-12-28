import { Callout, Divider, Grid, H1, H2, Stack, Stat, Table, Text } from "cursor/canvas";

const closed = [
  ["Cell", "Prismatic LFP at $56.1/kWh. Nickel, cobalt, and rare earths are 0."],
  ["Storage alternative", "NFPP second line at $57.3/kWh. No lithium."],
  ["Motor", "Externally excited with rotor cooling, otherwise induction. Magnet mass 0."],
  ["Cell line", "21 processes, 16 materials in the cell, 14 machine designs."],
  ["LFP feedstock path", "23 steps from traded feedstocks to the materials the cell line receives."],
  ["NFPP feedstock path", "18 steps from iron phosphate, soda ash, phosphoric acid, glucose, and pitch. NaPF6 is bought."],
  ["Machine models", "53 editable STEP assemblies in cad/step: 41 machines and 12 cell, system, and site models."],
  ["LFP coats and fill", "Cathode 94/3/3. Anode 98/1/1. Electrolyte 1 M LiPF6 EC/EMC 3:7 plus 2 wt% VC. Fill hold −50 °C."],
  ["LFP cell bill", "Coat, foil, separator, electrolyte, and a geometric 0.3 mm can shell. Tab and wrap stay off the bill."],
  ["NFPP planning recipe", "Cathode 97/1/0.1/1.9. Anode 95/2/3. Both coats on aluminum foil. Fill hold −40 °C."],
  ["NFPP coat bill", "Cathode coat 2.777 kg and anode coat 1.229 kg per started kWh."],
  ["NFPP modeled cell bill", "EES 2025 Table 3 masses, including housing 1.401 kg per modeled kWh."],
  ["NFPP cell line", "21 processes on the same 14 machine designs. Aluminum foil and aluminum tabs on both electrodes."],
  ["NFPP receiving window", "CellEst 128 mAh/g and $4.13/kg, plus the Gelon NFPP-A2 physical window."],
  ["Hard carbon receiving window", "CellEst 325 mAh/g and $5.2/kg, plus the NHC-B1 physical window."],
  ["Precursor buy", "EES 2025 stoichiometric masses for LFP, FePO4, NFPP, pitch hard carbon, and green coke, net of recoat."],
  ["Cell material buy", "10 GWh planning buy of coats, foils, separator, electrolyte, and cans. Tab and wrap stay off."],
  ["Plant energy", "378 GWh electricity for a 10 GWh LFP start and 232 GWh for NFPP."],
  ["Packs and storage", "400 V, 80.8 kWh LFP pack and a 3.3 MWh NFPP container."],
  ["Scrap recovery", "Scrap inventory with EU 2023/1542 recovery targets."]
];

const open = [
  ["Line yield", "The 90% split is a planning model. Counted cells replace it."],
  ["LFP lot", "On-site powder must reach 154 mAh/g and the rest of the receiving window."],
  ["Graphite lot", "On-site graphite must pass D50 14–18 µm and 355–365 mAh/g."],
  ["Heat setpoints", "Starting temperatures are set. The lot locks each one after it passes."],
  ["Recipe confirmation", "The planning recipes still have to coat, fill, and cycle on this line."],
  ["NFPP powder lot", "On-site NFPP must pass the receiving window, including 128 mAh/g."],
  ["Hard carbon lot", "Hard carbon must pass the receiving window, including 325 mAh/g."],
  ["NFPP cold and cycle", "The first NFPP lot still has to be measured."],
];

const bill = [
  ["LFP cathode coat", "2.216", "LFP plus 3 wt% carbon black and 3 wt% PVDF"],
  ["LFP anode coat", "0.974", "Graphite plus 1 wt% CMC and 1 wt% SBR"],
  ["LFP aluminum foil", "0.183", "13 µm foil on the LFP cathode"],
  ["LFP copper foil", "0.391", "8 µm foil on 39 anode sheets"],
  ["LFP separator", "0.117", "76 layers at 0.011 kg/m²"],
  ["LFP electrolyte", "0.406", "Planning fill 1.3 g/Ah"],
  ["LFP can shell", "0.301", "Geometric 0.3 mm shell on the 202 Ah blade-cell outer size"],
  ["NFPP cathode coat", "2.777", "ChemSusChem planning coat"],
  ["NFPP anode coat", "1.229", "Hard carbon plus CMC and SBR"],
  ["NFPP housing", "1.401", "EES modeled 330 g housing on 235.6 Wh"],
  ["NFPP electrolyte", "1.835", "EES modeled prismatic fill"],
  ["NFPP separator", "0.188", "EES modeled prismatic separator"],
];

const precursors = [
  ["LFP FePO4", "18,434", "0.91 kg per kg carbon-coated LFP"],
  ["LFP Li2CO3", "4,457", "0.22 kg per kg carbon-coated LFP"],
  ["LFP glucose", "2,633", "0.13 kg per kg carbon-coated LFP"],
  ["LFP FeSO4", "18,434", "1.00 kg per kg FePO4"],
  ["LFP H3PO4", "11,982", "0.65 kg per kg FePO4"],
  ["LFP H2O2", "2,028", "0.11 kg per kg FePO4"],
  ["LFP NaOH", "4,977", "0.27 kg per kg FePO4"],
  ["Graphite green coke", "10,946", "1.179 kg per kg synthetic graphite"],
  ["NFPP FePO4", "18,074", "0.690 kg per kg carbon-coated NFPP"],
  ["NFPP Na2CO3", "8,461", "0.323 kg per kg carbon-coated NFPP"],
  ["NFPP H3PO4", "3,903", "0.149 kg per kg carbon-coated NFPP"],
  ["NFPP glucose", "3,274", "0.125 kg per kg carbon-coated NFPP"],
  ["NFPP pitch", "17,459", "Hard-carbon mass divided by 65% pitch yield"],
];

export default function ProjectCloseout() {
  return (
    <Stack gap={28}>
      <Stack gap={8}>
        <H1>Battery manufacturing design status</H1>
        <Text tone="secondary">
          Design status on 28 Dec 2026. Recipes, bills, and precursor masses are planning starts from published formulations, modeled cells, and stoichiometric factors. Open items need a measured lot from this line.
        </Text>
      </Stack>

      <Grid columns={3} gap={16}>
        <Stat value="33" label="Design choices closed" />
        <Stat value="8" label="Gates waiting on a measured lot" />
        <Stat value="53" label="STEP assemblies" />
      </Grid>

      <Callout tone="info" title="What is closed here">
        Chemistry, both feedstock paths, both cell lines, machine models, recipes, bills, receiving windows, precursor buys, cell-material buys, plant energy, packs, storage, and scrap recovery are specified. Yield, powder acceptance, heat-setpoint lock, recipe confirmation, and the NFPP lot stay open because this line has not run. Tab and wrap masses stay off because no published gram mass is attached.
      </Callout>

      <Stack gap={12}>
        <H2>Closed design</H2>
        <Table headers={["Item", "Result"]} rows={closed} />
      </Stack>

      <Stack gap={12}>
        <H2>Planning masses per kWh</H2>
        <Text tone="secondary">
          LFP foil area treats 3.0 mAh/cm² as one coated face. The LFP can mass is a geometric shell, not a weighed can. NFPP housing, separator, and electrolyte masses come from the EES 2025 modeled prismatic cell. Tab and wrap masses stay off both bills.
        </Text>
        <Table headers={["Material", "kg per kWh", "Basis"]} rows={bill} />
      </Stack>

      <Stack gap={12}>
        <H2>Precursor buy for a 10 GWh start</H2>
        <Text tone="secondary">
          Net of the 80% recoat credit. Factors are EES 2025 SI Tables S27, S31, and S32, stoichiometric, with no processing losses. Tonnes are rounded.
        </Text>
        <Table headers={["Precursor", "Net tonnes", "Basis"]} rows={precursors} />
      </Stack>

      <Stack gap={12}>
        <H2>Still measured</H2>
        <Table headers={["Gate", "Why it stays open"]} rows={open} />
      </Stack>

      <Divider />

      <Text size="small" tone="tertiary">
        Sources: CellEst 3.0; Yang and Wang blade LFP cell; ChemSusChem 2025 NFPP pouch cell, doi:10.1002/cssc.202500389; Voß et al., EES 2025, doi:10.1039/d5ee00415b; Gelon NFPP-A2; NHC-B1.
      </Text>
    </Stack>
  );
}
