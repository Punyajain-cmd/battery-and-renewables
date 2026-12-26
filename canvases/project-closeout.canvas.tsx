import { Callout, Divider, Grid, H1, H2, Stack, Stat, Table, Text } from "cursor/canvas";

const closed = [
  ["Cell", "Prismatic LFP at $56.1/kWh. Nickel, cobalt, and rare earths are 0."],
  ["Storage alternative", "NFPP second line at $57.3/kWh. No lithium."],
  ["Motor", "Externally excited with rotor cooling, otherwise induction. Magnet mass 0."],
  ["Cell line", "21 processes, 16 materials in the cell, 14 machine designs."],
  ["LFP feedstock path", "23 steps from traded feedstocks to the materials the cell line receives."],
  ["NFPP feedstock path", "18 steps from iron phosphate, soda ash, phosphoric acid, glucose, and pitch. NaPF6 is bought."],
  ["Machine models", "41 editable STEP assemblies in cad/step."],
  ["LFP coats and fill", "Cathode 94/3/3. Anode 98/1/1. Electrolyte 1 M LiPF6 EC/EMC 3:7 plus 2 wt% VC. Fill hold −50 °C."],
  ["LFP cell bill", "Coat, foil, separator, electrolyte, and a geometric 0.3 mm can shell. Tab and wrap stay off the bill."],
  ["NFPP planning recipe", "Cathode 97/1/0.1/1.9. Anode 95/2/3. Both coats on aluminum foil. Fill hold −40 °C."],
  ["NFPP coat bill", "Cathode coat 2.777 kg and anode coat 1.229 kg per started kWh."],
  ["NFPP modeled cell bill", "EES 2025 Table 3 masses, including housing 1.401 kg per modeled kWh."],
];

const open = [
  ["Line yield", "The 90% split is a planning model. Counted cells replace it."],
  ["LFP lot", "On-site powder must reach 154 mAh/g and the rest of the receiving window."],
  ["Graphite lot", "On-site graphite must pass D50 14–18 µm and 355–365 mAh/g."],
  ["Heat setpoints", "Starting temperatures are set. The lot locks each one after it passes."],
  ["Recipe confirmation", "The planning recipes still have to coat, fill, and cycle on this line."],
  ["NFPP powder lot", "On-site NFPP must reach 128 mAh/g at or below $4.13/kg."],
  ["Hard carbon lot", "Hard carbon must reach 325 mAh/g at or below $5.2/kg."],
  ["NFPP cold and cycle", "The first NFPP lot still has to be measured."],
];

const bill = [
  ["LFP cathode coat", "2.216", "LFP plus 3 wt% carbon black and 3 wt% PVDF"],
  ["LFP anode coat", "0.974", "Graphite plus 1 wt% CMC and 1 wt% SBR"],
  ["LFP aluminum foil", "0.183", "13 µm foil on the LFP cathode"],
  ["LFP copper foil", "0.381", "8 µm foil on the LFP anode"],
  ["LFP separator", "0.058", "Anode foil area at 0.011 kg/m²"],
  ["LFP electrolyte", "0.406", "Planning fill 1.3 g/Ah"],
  ["LFP can shell", "0.301", "Geometric 0.3 mm shell on the 202 Ah blade-cell outer size"],
  ["NFPP cathode coat", "2.777", "ChemSusChem planning coat"],
  ["NFPP anode coat", "1.229", "Hard carbon plus CMC and SBR"],
  ["NFPP housing", "1.401", "EES modeled 330 g housing on 235.6 Wh"],
  ["NFPP electrolyte", "1.835", "EES modeled prismatic fill"],
  ["NFPP separator", "0.188", "EES modeled prismatic separator"],
];

export default function ProjectCloseout() {
  return (
    <Stack gap={28}>
      <Stack gap={8}>
        <H1>Battery manufacturing project close-out</H1>
        <Text tone="secondary">
          Design status on 26 Dec 2026. Recipes and bills are planning starts from published formulations and modeled cells. Open items need a measured lot from this line.
        </Text>
      </Stack>

      <Grid columns={3} gap={16}>
        <Stat value="16" label="Design choices closed" />
        <Stat value="8" label="Gates waiting on a measured lot" />
        <Stat value="41" label="STEP machine assemblies" />
      </Grid>

      <Callout tone="info" title="What finished means here">
        Chemistry, both feedstock paths, cell line, machine models, LFP recipes, the LFP cell bill, the NFPP planning coat, and the modeled NFPP prismatic bill are specified. Yield, powder acceptance, heat-setpoint lock, recipe confirmation, and the NFPP lot stay open because this line has not run.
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
        <H2>Still measured</H2>
        <Table headers={["Gate", "Why it stays open"]} rows={open} />
      </Stack>

      <Divider />

      <Text size="small" tone="tertiary">
        Sources: CellEst 3.0; Yang and Wang blade LFP cell; ChemSusChem 2025 NFPP pouch cell, doi:10.1002/cssc.202500389; Voß et al., EES 2025, doi:10.1039/d5ee00415b.
      </Text>
    </Stack>
  );
}
