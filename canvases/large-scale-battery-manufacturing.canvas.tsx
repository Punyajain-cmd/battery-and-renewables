import {
  BarChart,
  Callout,
  Card,
  CardBody,
  CardHeader,
  Divider,
  Grid,
  H1,
  H2,
  H3,
  Stack,
  Stat,
  Table,
  Text,
  useHostTheme,
} from "cursor/canvas";

export default function LargeScaleBatteryManufacturing() {
  const theme = useHostTheme();

  return (
    <Stack gap={28}>
      <Stack gap={8}>
        <H1>Large-scale battery manufacturing</H1>
        <Text tone="secondary">
          Finished 17 Dec 2026. Prismatic LFP cells, NFPP as the lithium-free
          storage alternative, and a zero-magnet motor off the cell line.
        </Text>
      </Stack>

      <Callout tone="success" title="Build prismatic LFP, and keep the magnets out of the motor">
        The cell is prismatic LFP at $56.1/kWh, with no rare earths. NFPP at $57.3/kWh is the storage alternative that also drops lithium. NaNFM at $54.4/kWh stays off the line because it contains nickel. Where the rotor can be cooled, the motor is externally excited: 36.7 kg and 0 kg of magnet, against a 33.2 kg permanent-magnet benchmark that carries 2.05 kg of NdFeB.
      </Callout>

      <Callout tone="info" title="Cell chemistry and rare earths are separate problems">
        Lithium-ion and sodium-ion cells are built from lithium or sodium,
        iron, phosphate, nickel, manganese, graphite or hard carbon, copper,
        and aluminum. Rare-earth magnets sit in EV traction motors and some
        wind-turbine generators. A factory that makes LFP or sodium-ion cells
        is already off the rare-earth magnet chain. The scale constraints
        that remain are cathode powder, anode material, lithium price,
        process yield, and China-concentrated midstream equipment.
      </Callout>

      <Grid columns={4} gap={16}>
        <Stat value=">4 TWh" label="Li-ion cell nameplate capacity, end-2025" />
        <Stat value=">55%" label="LFP share of EV batteries deployed, 2025" tone="success" />
        <Stat value="$81/kWh" label="Average LFP pack price, 2025" />
        <Stat value="~1%" label="Sodium-ion capacity vs lithium-ion, 2025" tone="warning" />
      </Grid>
      <Text size="small" tone="tertiary">
        Sources: IEA Global EV Outlook 2026; BloombergNEF battery price survey, Dec 2025.
      </Text>

      <Stack gap={12}>
        <H2>Where rare earths sit in the battery and renewables stack</H2>
        <Table
          headers={["Component", "Rare-earth content", "Scale materials that actually bind"]}
          rows={[
            [
              "LFP / LMFP cell",
              "None in the cell",
              "Lithium, iron phosphate cathode, graphite anode, copper, aluminum",
            ],
            [
              "NMC / NCA cell",
              "None in the cell",
              "Lithium, nickel, cobalt, manganese, graphite",
            ],
            [
              "Sodium-ion cell",
              "None in the cell",
              "Sodium, iron/manganese/nickel cathode, hard carbon anode",
            ],
            [
              "EV traction motor",
              "Nd, Pr, Dy, Tb in NdFeB magnets",
              "About 1–2 kg NdFeB per motor on typical PMSM designs",
            ],
            [
              "Direct-drive wind turbine",
              "NdFeB magnets in some generators",
              "Copper, steel, plus rare earths if a permanent-magnet generator is used",
            ],
          ]}
          rowTone={["success", "success", "success", "warning", "warning"]}
        />
        <Text size="small" tone="tertiary">
          Sources: BatteryTechOnline critical-minerals note, Oct 2025; HKUST Li & Fung EV supply-chain report, Dec 2025; IEA Global Critical Minerals Outlook 2025.
        </Text>
      </Stack>

      <Stack gap={12}>
        <H2>Chemistry fit for factory scale</H2>
        <Text>
          LFP is the chemistry that already runs at gigafactory volume. It
          uses iron and phosphate instead of nickel and cobalt, costs less
          per kWh, and dominates stationary storage. Sodium-ion is the next
          hedge: it drops lithium and graphite, but 2025 cell capacity was
          only just over 1% of lithium-ion, and announced 2030 projects were
          about 7% of committed lithium-ion capacity.
        </Text>
        <Table
          headers={[
            "Chemistry",
            "Cell energy density",
            "Factory status",
            "Best first markets",
            "Material exposure",
          ]}
          columnAlign={["left", "left", "left", "left", "left"]}
          rows={[
            [
              "LFP / LMFP",
              "Up to ~205 Wh/kg",
              "Mature; >55% of 2025 EV batteries",
              "Grid storage, 2W/3W, commercial vehicles, cost-sensitive cars",
              "Lithium, graphite, LFP cathode powder",
            ],
            [
              "NMC / NCA",
              "Up to ~265 Wh/kg",
              "Mature; still dominant in EU and US cars",
              "Long-range passenger cars",
              "Lithium, nickel, cobalt, graphite",
            ],
            [
              "Sodium-ion",
              "Up to ~175 Wh/kg",
              "Scale-up; CATL Naxtra, BYD plants",
              "Cold-climate storage, small EVs, 2W/3W, hybrid packs",
              "Hard carbon; layered oxides still use nickel/manganese",
            ],
            [
              "Solid-state",
              "Higher range claimed",
              "Prototype to early premium, 2027–2030 plans",
              "Premium cars later; robots as an early niche",
              "Still lithium-based; manufacturing yield unproven at scale",
            ],
          ]}
          rowTone={["success", "neutral", "info", "warning"]}
        />
        <Text size="small" tone="tertiary">
          Sources: IEA Global EV Outlook 2026. LFP accounted for over 90% of global stationary storage installations in 2025.
        </Text>
      </Stack>

      <Grid columns="1.2fr 1fr" gap={20}>
        <Stack gap={8}>
          <H3>EV battery chemistry share by region, 2025</H3>
          <BarChart
            categories={["China", "Other EMDEs", "European Union", "United States"]}
            series={[
              { name: "LFP / LMFP", data: [81, 66, 13, 4], tone: "success" },
              { name: "Mid- and high-nickel", data: [19, 30, 76, 96], tone: "info" },
              { name: "Low-nickel NMC", data: [0, 4, 11, 0], tone: "neutral" },
            ]}
            stacked
            normalized
            height={240}
            valueSuffix="%"
          />
          <Text size="small" tone="tertiary">
            Share of EV battery capacity, percent. Two- and three-wheelers excluded. Source: IEA Global EV Outlook 2026, Figure 5.5 (~ chart reads).
          </Text>
        </Stack>
        <Stack gap={8}>
          <H3>Average battery pack price, 2025</H3>
          <BarChart
            categories={["LFP packs", "All chemistries", "NMC packs"]}
            series={[{ name: "Pack price", data: [81, 108, 128] }]}
            height={240}
            valuePrefix="$"
            valueSuffix="/kWh"
            showValues
          />
          <Text size="small" tone="tertiary">
            Volume-weighted average pack price, USD per kWh. Source: BloombergNEF, 9 Dec 2025. LFP packs were more than 40% cheaper than NMC per kWh.
          </Text>
        </Stack>
      </Grid>

      <Stack gap={12}>
        <H2>The real scale bottleneck is midstream, especially for LFP</H2>
        <Text>
          Choosing LFP removes nickel and cobalt. It does not remove
          geographic concentration. In 2024 China produced about 98% of LFP
          cathode material and LFP cells, and about 93% of battery anode
          material. Graphite mining was about 85% China. Announced LFP
          cathode projects still leave China near 94% of capacity in 2030.
        </Text>
        <BarChart
          categories={[
            "LFP cathode, 2024",
            "LFP cells, 2024",
            "Anode material, 2024",
            "Graphite mining, 2024",
            "LFP cathode, 2030 announced",
          ]}
          series={[{ name: "China share of production", data: [98, 98, 93, 85, 94], tone: "warning" }]}
          horizontal
          height={220}
          valueSuffix="%"
          yMax={100}
          showValues
        />
        <Text size="small" tone="tertiary">
          China share of global production, percent. Sources: IEA Global Critical Minerals Outlook 2025. 2030 LFP cathode figure is announced-project capacity.
        </Text>
        <Callout tone="warning" title="LFP is cheap because the Chinese midstream is already built">
          Cathode active material is 25–30% of LFP cell cost in China.
          Many LFP cathode producers have been running at a loss while
          expanding. A new factory outside China that only assembles cells
          from imported powder is still exposed to that supply chain.
        </Callout>
      </Stack>

      <Stack gap={12}>
        <H2>What a gigafactory actually has to get right</H2>
        <Grid columns={2} gap={16}>
          <Card>
            <CardHeader>Process sequence</CardHeader>
            <CardBody>
              <Stack gap={8}>
                <Text>1. Cathode and anode powders, binders, solvents, foil.</Text>
                <Text>2. Slurry mix, coat, dry, calender into electrodes.</Text>
                <Text>3. Slit, stack or wind, weld, fill electrolyte, seal.</Text>
                <Text>4. Formation and aging: the slow, yield-critical step.</Text>
                <Text>5. Module, pack, or cell-to-pack for storage racks.</Text>
              </Stack>
            </CardBody>
          </Card>
          <Card>
            <CardHeader>Ramp constraints</CardHeader>
            <CardBody>
              <Stack gap={8}>
                <Text>Nameplate capacity is not output. Many plants take more than five years to approach nominal production.</Text>
                <Text>Competitive lines need yields above 90%. New lines often start far below that.</Text>
                <Text>Dry rooms, coating uniformity, and contamination control decide scrap rate.</Text>
                <Text>Equipment, especially coating and formation, is concentrated in China, Korea, and Japan.</Text>
                <Text>A 50 GWh plant can make millions of cylindrical cells or hundreds of thousands of prismatic cells per day once it is running.</Text>
              </Stack>
            </CardBody>
          </Card>
        </Grid>
        <Text size="small" tone="tertiary">
          Sources: IEA Global EV Outlook 2025 and 2026.
        </Text>
      </Stack>

      <Stack gap={12}>
        <H2>Sodium-ion as the lithium and graphite hedge</H2>
        <Text>
          Sodium-ion keeps the same factory skeleton: coating, stacking,
          electrolyte fill, formation. It swaps lithium for sodium and
          graphite for hard carbon. Latest cells reach about 175 Wh/kg,
          against about 205 Wh/kg for LFP. That favors storage, small
          vehicles, and cold-climate duty more than long-range cars.
          Layered-oxide sodium cells can still use nickel and manganese.
          Polyanionic and Prussian-blue cathodes cut that exposure further.
        </Text>
        <Grid columns={3} gap={16}>
          <Stat value="10 → 30 GWh" label="CATL sodium-ion, 2025 to 2026 plan" />
          <Stat value="30 GWh" label="BYD Xuzhou sodium-ion plant, 2026 target" />
          <Stat value="¥0.6 vs ¥0.4" label="Sodium-ion vs LFP cell price per Wh, China 2026" tone="warning" />
        </Grid>
        <Text size="small" tone="tertiary">
          Sources: Chalmers sodium-ion production update, 2025; China Daily, 23 Mar 2026; IEA commentary, 17 Feb 2026. CATL 2030 sodium-ion plan cited at 100 GWh. BYD has also been reported near 50 GWh annual sodium-ion capability.
        </Text>
      </Stack>

      <Stack gap={12}>
        <H2>India cell manufacturing, late 2026</H2>
        <Text>
          Domestic demand is still mostly imported cells. The plants that
          are actually making or qualifying cells are LFP-heavy, which
          matches stationary storage, two- and three-wheelers, and
          commercial vehicles. Yield, not groundbreaking, is the current
          test.
        </Text>
        <Table
          headers={["Plant", "Chemistry", "Capacity signal", "Status as of late 2026"]}
          rows={[
            [
              "Exide, Bengaluru",
              "LFP and NMC",
              "6 GWh phase 1",
              "Commissioned 23 Sep 2026. LFP revenue from October. 102 Ah LFP cells in e-rickshaw packs and telecom validation.",
            ],
            [
              "Ola Cell, Tamil Nadu",
              "NMC now, LFP ramping",
              "6 GWh claimed by Sep 2026",
              "NMC yield mid-70%. LFP yield target ~70% by Mar 2027 and ~90% by Jun 2027. Vehicle LFP integration planned around then.",
            ],
            [
              "Reliance, Jamnagar",
              "LFP",
              "40 GWh phase 1 target",
              "Advanced construction. No confirmed commercial commissioning in the Nov 2026 sources used here.",
            ],
            [
              "Agratas, Sanand",
              "LFP and NMC",
              "20 GWh phase 1",
              "Equipment installation. First cells targeted for 2027.",
            ],
            [
              "Amara Raja, Telangana",
              "LFP",
              "Pilot, then cell plant",
              "Pilot samples. Nov 2026 approval to build an LFP cell plant over about 30 months.",
            ],
          ]}
          rowTone={["success", "info", "warning", "neutral", "neutral"]}
        />
        <Text size="small" tone="tertiary">
          Sources: Exide Q2 FY27 commentary and presentation, Nov 2026; Ola shareholder letter via Business Today, 13 Nov 2026; DMRK Insights, 15 Nov 2026; Halovolt plant tracker, 1 Nov 2026. ACC PLI target remains 50 GWh; awarded capacity 40 GWh; commissioned output lagged awards through 2026.
        </Text>
      </Stack>

      <Stack gap={12}>
        <H2>Electrode balance from the local model</H2>
        <Text>
          The workspace model prices cathode and anode powders only. Capacity
          and price are CellEst 3.0 Table 1. Cell voltage is cathode potential
          minus anode potential. The anode is sized at an N/P ratio of 1.10.
          The LFP planning bill in outputs/lfp_planning_recipe.csv also carries
          foil, separator, and electrolyte masses. Labor and pack hardware stay
          outside. Every cell chemistry below has zero rare earths.
        </Text>
        <Grid columns="1.15fr 0.85fr" gap={20}>
          <Stack gap={8}>
            <H3>Nickel, cobalt, lithium, and sodium per started kWh</H3>
            <BarChart
              categories={["LFP | graphite", "NMC811 | graphite", "NaNFM111 | hard carbon", "NFPP | hard carbon"]}
              series={[
                { name: "Lithium", data: [0.092, 0.099, 0, 0], tone: "info" },
                { name: "Sodium", data: [0, 0, 0.416, 0.397], tone: "success" },
                { name: "Nickel", data: [0, 0.670, 0.354, 0], tone: "warning" },
                { name: "Cobalt", data: [0, 0.084, 0, 0], tone: "danger" },
              ]}
              height={260}
              valueSuffix=" kg/kWh"
            />
            <Text size="small" tone="tertiary">
              Kilograms of element per started kWh. Source: local electrode balance, CellEst 3.0 Table 1 parameters, N/P = 1.10.
            </Text>
          </Stack>
          <Stack gap={8}>
            <H3>Cathode plus anode powder cost</H3>
            <BarChart
              categories={["NFPP", "LFP", "NaNFM111", "NMC811"]}
              series={[{ name: "Active-material cost", data: [17.2, 19.66, 20.4, 37.75] }]}
              height={260}
              valuePrefix="$"
              valueSuffix="/kWh"
              showValues
            />
            <Text size="small" tone="tertiary">
              USD per started kWh for cathode and anode powders only. NFPP is cheapest on powder and heaviest on Wh/kg. Full cell cost still rises when energy density falls.
            </Text>
          </Stack>
        </Grid>
        <H3>LFP active-material cost after scrap</H3>
        <BarChart
          categories={["60% yield", "70% yield", "80% yield", "85% yield", "90% yield", "95% yield"]}
          series={[{ name: "LFP cathode + anode", data: [32.77, 28.09, 24.58, 23.13, 21.85, 20.7], tone: "success" }]}
          height={220}
          valuePrefix="$"
          valueSuffix="/good kWh"
          showValues
        />
        <Text size="small" tone="tertiary">
          Dollars per good kWh. Scrap throws away the started-cell powder cost of $19.66/kWh. A fit to Ola’s November 2026 letter puts in-house cost equal to bought cells at 70% yield, about 12.5% below that price at 85%, and about 16% below it at 90%.
        </Text>
        <Callout tone="info" title="One gigawatt-hour of packs, two material accounts">
          1 GWh of 60 kWh packs is 16,667 vehicles. If each vehicle has a 100 kW permanent-magnet motor, those motors use 10 tonnes of rare-earth oxide. The cells in the same fleet use none.
        </Callout>
      </Stack>

      <Stack gap={12}>
        <H2>Full cell cost, then the first LFP line</H2>
        <Text>
          CellEst 3.0 prices a finished cell in a China gigafactory, including
          inactive materials and production. On that bill, prismatic NaNFM is
          the cheapest cell at $54.4/kWh and still uses nickel. Among
          nickel-free cells, prismatic LFP is $56.1/kWh and prismatic NFPP is
          $57.3/kWh. The first line is LFP. NFPP stays the lithium-free
          storage candidate, $1.2/kWh above LFP in this case.
        </Text>
        <Grid columns="1fr 1.15fr" gap={20}>
          <Stack gap={8}>
            <H3>CellEst prismatic cell cost</H3>
            <BarChart
              categories={["NaNFM111", "LFP", "NFPP", "NMC811"]}
              series={[{ name: "Prismatic cell", data: [54.4, 56.1, 57.3, 69.2] }]}
              height={240}
              valuePrefix="$"
              valueSuffix="/kWh"
              showValues
            />
            <Text size="small" tone="tertiary">
              USD per kWh, CellEst 3.0 Fig. 3, prismatic format. Gravimetric energy on the same figure is about 170 Wh/kg for LFP and NaNFM, about 130 Wh/kg for NFPP, and about 250 Wh/kg for NMC811.
            </Text>
          </Stack>
          <Stack gap={8}>
            <H3>Scrap on 10 GWh started, 90% planning line</H3>
            <BarChart
              categories={["Mix", "Coat", "Dry", "Calender", "Slit", "Stack", "Weld", "Fill", "Form", "Age", "Grade"]}
              series={[{ name: "Scrap", data: [20, 150, 98, 49, 29, 77, 38, 57, 326, 18, 137], tone: "warning" }]}
              height={240}
              valueSuffix=" MWh"
            />
            <Text size="small" tone="tertiary">
              Megawatt-hours of scrap by step. Planning split, not a measured week. Electrode scrap before stacking is recoat. Stack, weld, and fill are black mass. Formation, age, and grade are lost to this line. Good output is 9.00 GWh.
            </Text>
          </Stack>
        </Grid>
        <Callout tone="success" title="The 90% line returns $5.4 million of LFP powder">
          On 10 GWh started, recoat scrap is 0.35 GWh, black mass is 0.17 GWh, and lost scrap is 0.48 GWh. An 80% credit on recoat scrap returns about $5.4 million of cathode and anode powder to the slurry. Black mass and lost scrap do not.
        </Callout>
      </Stack>

      <Stack gap={12}>
        <H2>Powder window and the 150 kW motor</H2>
        <Grid columns="1fr 1fr" gap={20}>
          <Stack gap={8}>
            <H3>LFP lot the coater will accept</H3>
            <Table
              headers={["Limit", "Window"]}
              rows={[
                ["0.1C discharge", "≥ 154 mAh/g"],
                ["D50", "0.8–1.5 µm"],
                ["D90", "≤ 8 µm"],
                ["Moisture", "≤ 1000 ppm"],
                ["Magnetic material", "≤ 1 ppm"],
                ["Ni, Cr, Cu, Zn", "≤ 50 ppm each"],
                ["Delivered price", "≤ $6/kg"],
              ]}
            />
            <Text size="small" tone="tertiary">
              Gelon LFP-E80 and IBUvolt LFP402 limits, with D50 inside the overlap of those bands and the DY17 band. Graphite must reach 360 mAh/g at ≤ $7.5/kg. CellEst 3.0 Table 1.
            </Text>
          </Stack>
          <Stack gap={8}>
            <H3>Motor mass at 150 kW and 350 Nm</H3>
            <BarChart
              categories={["Permanent-magnet", "Externally excited", "Induction"]}
              series={[{ name: "Machine mass", data: [33.2, 36.7, 47.0] }]}
              height={220}
              valueSuffix=" kg"
              showValues
            />
            <Text size="small" tone="tertiary">
              Kilograms for designs with the same peak torque and power. Magnet mass is 2.05 kg, 0 kg, and 0 kg. Peak efficiency is 96.8% for the permanent-magnet machine and 95.5% for induction. Source: powertrain motor white paper.
            </Text>
          </Stack>
        </Grid>
        <H3>Net purchase for a 10 GWh LFP start</H3>
        <BarChart
          horizontal
          categories={["Lithium", "Phosphorus", "Iron", "Anode carbon"]}
          series={[{ name: "Net tonnes", data: [891.3, 3977.3, 7170.9, 9284.5], tone: "info" }]}
          height={220}
          valueSuffix=" t"
          showValues
        />
        <Text size="small" tone="tertiary">
          Tonnes bought after an 80% credit on recoat scrap. The start ships 9.00 GWh. Nickel, cobalt, and rare earths are 0 t. Graphite receiving window is D50 14–18 µm and 355–365 mAh/g, from the Xingyao XYSM-2 standard column.
        </Text>
      </Stack>

      <Divider />

      <Stack gap={12}>
        <H2>Four projects now in the workspace</H2>
        <Table
          headers={["Project", "Closed as"]}
          rows={[
            [
              "01 LFP prismatic cell factory",
              "Planning line at 90% good output. Fill hold −50 °C. Release capacity only after measured yield, coating window, and counted cells.",
            ],
            [
              "02 LFP cathode powder and graphite",
              "LFP and graphite windows are both live. Graphite D50 is 14–18 µm. A 10 GWh start buys 891 t of lithium and 0 t of rare earths.",
            ],
            [
              "03 NFPP sodium-ion for storage",
              "Second line, not the first. $57.3/kWh against $56.1/kWh for LFP. Cold capacity and cycle life are lot tests, not yet a plant number.",
            ],
            [
              "04 Rare-earth-free motors",
              "150 kW class. Externally excited if the rotor is cooled, induction if it is not. Cell rare earths stay at zero either way.",
            ],
          ]}
          rowTone={["success", "info", "info", "warning"]}
        />
      </Stack>

      <Text size="small" tone="tertiary" style={{ color: theme.text.tertiary }}>
        Closed 17 Dec 2026. Market figures from IEA, BloombergNEF, and company disclosures. Cell costs from CellEst 3.0. Powder limits from Gelon LFP-E80 and IBUvolt LFP402. Motor masses from the 150 kW powertrain white paper. Electrode balance is the local model.
      </Text>
    </Stack>
  );
}
