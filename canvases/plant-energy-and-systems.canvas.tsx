import { BarChart, Callout, Divider, Grid, H1, H2, Stack, Stat, Table, Text } from "cursor/canvas";

export default function PlantEnergyAndSystems() {
  return (
    <Stack gap={28}>
      <Stack gap={8}>
        <H1>Plant energy, systems, and scrap recovery</H1>
        <Text tone="secondary">
          Planning figures for a 10 GWh start on each line, 28 Dec 2026. This line has not run.
        </Text>
      </Stack>

      <Grid columns={3} gap={16}>
        <Stat value="378 GWh" label="LFP line electricity per year" />
        <Stat value="232 GWh" label="NFPP line electricity per year" />
        <Stat value="111,386" label="80.8 kWh packs per LFP year" />
      </Grid>

      <Stack gap={12}>
        <H2>Yearly energy by stage (GWh)</H2>
        <BarChart
          categories={["Feedstock electricity", "Feedstock gas", "Cell electricity", "Cell gas"]}
          series={[
            { name: "LFP", data: [176.5, 152.0, 201.1, 213.8] },
            { name: "NFPP", data: [30.6, 176.9, 201.1, 213.8] },
          ]}
          valueSuffix=" GWh"
          showValues
          height={260}
        />
        <Text size="small" tone="tertiary">
          Source: Voß et al., EES 2025 feedstock inventories; Degen and Schütte 2022 cell-production reference. Synthetic graphite uses 149 GWh of the LFP feedstock electricity.
        </Text>
      </Stack>

      <Stack gap={12}>
        <H2>Material carbon footprint (kg CO2-eq per good kWh)</H2>
        <BarChart
          categories={["Cathode powder", "Anode powder", "Aluminum", "PVDF", "Separator"]}
          series={[
            { name: "LFP", data: [17.1, 25.9, 7.4, 4.5, 0.7] },
            { name: "NFPP", data: [16.9, 4.0, 27.3, 3.6, 1.1] },
          ]}
          horizontal
          showValues
          height={280}
        />
        <Text size="small" tone="tertiary">
          Source: EES 2025 material factors applied to this project's buys. NFPP aluminum includes the 330 g modeled housing. EES whole-cell references are 76.1 for LFP with synthetic graphite and 73.4 for NFPP.
        </Text>
      </Stack>

      <Divider />

      <Stack gap={12}>
        <H2>Factory and products</H2>
        <Table
          headers={["Item", "LFP", "NFPP"]}
          rows={[
            ["Cells started per minute", "35.8", "98.3"],
            ["Coaters on a 300 mm web", "65", "72"],
            ["Coaters on a 750 mm web", "22", "27"],
            ["Stackers at 60 sheets/min", "45", "212"],
            ["NMP makeup per year", "443 t", "238 t"],
            ["Solar PV to match electricity", "248 MW", "152 MW"],
            ["Onshore wind to match electricity", "127 MW", "78 MW"],
            ["Product", "400 V, 80.8 kWh pack", "3.3 MWh container"],
            ["Products per year", "111,386", "2,727"],
          ]}
        />
      </Stack>

      <Callout tone="info" title="Scrap recovery">
        A 10 GWh LFP start leaves 67.6 t of lithium in scrap. At the 2031 EU recovery target of 80%, that returns 54.0 t, close to the 55.0 t needed for the 6% recycled-lithium content required from August 2031.
      </Callout>
    </Stack>
  );
}
