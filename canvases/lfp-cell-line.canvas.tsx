import { Callout, Divider, Grid, H1, H2, Stack, Stat, Table, Text } from "cursor/canvas";

const processes = [
  ["1", "Receive", "Outside", "Accept powder, foil, separator, electrolyte, and cans from the feedstock plants"],
  ["2", "Mix cathode", "Mixer 1", "LFP, carbon black, PVDF, NMP, by mass"],
  ["3", "Mix anode", "Mixer 2", "Graphite, CMC, SBR, water, by mass"],
  ["4–5", "Coat and dry cathode", "Coater 1", "One slot die, two passes, NMP condensed"],
  ["6–7", "Coat and dry anode", "Coater 2", "One slot die, two passes, water exhausted"],
  ["8", "Calender cathode", "Calender 1", "Two heated rolls"],
  ["9", "Calender anode", "Calender 2", "Own rolls, no copper on the cathode"],
  ["10", "Slit", "One slitter", "Campaigns, with a clean-down and a copper check"],
  ["11", "Vacuum dry", "Vacuum oven", "Moisture out. No yield number yet"],
  ["12", "Stack", "Dry room", "Z-fold. Anode larger than cathode. Separator largest"],
  ["13", "Weld tabs", "Dry room", "Ultrasonic, aluminum and copper only"],
  ["14–15", "Insert and weld cap", "Dry room", "One wrap, then the gantry laser"],
  ["16", "Short test", "Dry room", "A shorted cell is not filled"],
  ["17", "Fill and plug", "Dry room", "Vacuum dose at the −50 °C hold, plug welded by the same laser"],
  ["18", "Leak test", "Pressure decay", "Before formation. No yield number yet"],
  ["19–21", "Form, age, grade", "One channel", "Same board. Discharge into a resistor"],
];

const inCell = [
  ["Carbon-coated LFP", "Cathode host", "2.083 kg per started kWh, from the electrode balance"],
  ["Carbon black", "Cathode conductor", "0.066 kg per started kWh, 3 wt% of the dry coat"],
  ["PVDF", "Cathode binder", "0.066 kg per started kWh, 3 wt% of the dry coat"],
  ["Aluminum foil", "Cathode collector", "0.183 kg per started kWh, 13 µm"],
  ["Graphite", "Anode host", "0.955 kg per started kWh at 360 mAh/g"],
  ["CMC and SBR", "Anode binders", "0.010 kg each per started kWh, water-based"],
  ["Copper foil", "Anode collector", "0.381 kg per started kWh, 8 µm"],
  ["Polyethylene separator", "Ion barrier", "0.058 kg per started kWh, plain 20 µm film"],
  ["LiPF6 electrolyte", "Ion path", "0.406 kg per started kWh, 1 M EC/EMC 3:7 plus 2 wt% VC"],
  ["Aluminum can", "Body", "Headspace replaces a degas punch. Mass not on the bill"],
  ["Cap, seal, and vent", "Closure", "A sealed can needs a vent. Mass not on the bill"],
  ["Aluminum tab", "Cathode lead", "Foil margin to the aluminum terminal. Mass not on the bill"],
  ["Copper tab", "Anode lead", "No nickel. Mass not on the bill"],
  ["Polymer wrap", "Isolation", "One wrap between stack and can. Mass not on the bill"],
  ["Fill plug", "Port closure", "Welded by the cap laser. Mass not on the bill"],
];

const build = [
  ["Planetary mixer", "2", "Separate NMP and water vessels. Same drawings"],
  ["Slot-die coater with oven", "2", "Cathode unit adds an exhaust condenser"],
  ["Two-roll calender", "2", "Rolls do not cross between electrodes"],
  ["Shear slitter", "1", "One machine, two campaigns"],
  ["Vacuum oven", "1", "Dry-air backfill"],
  ["Desiccant dehumidifier", "1", "One room from stack through fill, hold −50 °C"],
  ["Z-fold stacker", "1", "Mechanical stops, no camera"],
  ["Ultrasonic welder", "1", "Two nests, one generator"],
  ["Gantry laser welder", "1", "Cap seam and fill plug"],
  ["Vacuum filler", "1", "One nozzle"],
  ["Formation channel", "1 design", "Grade and age use the same board"],
  ["Pressure-decay tester", "1", "No helium system"],
  ["Dust collector", "1", "Powder and laser fume. Not the NMP exhaust"],
  ["NMP still", "1", "Fed by the cathode condenser"],
];

const cut = [
  ["LFP kiln and jet mill", "On the feedstock path, not on the cell floor"],
  ["Graphitization furnace", "On the feedstock path, not on the cell floor"],
  ["Foil mill", "On the feedstock path, not on the cell floor"],
  ["Separator line", "On the feedstock path, not on the cell floor"],
  ["LiPF6 synthesis", "Salt is bought. The blend tank is on the feedstock path"],
  ["Can press", "On the feedstock path, not on the cell floor"],
  ["Nitrogen generator", "Dry air is the blanket. Argon comes in cylinders"],
  ["Winder, pouch former, degas punch", "The cell is a stacked can"],
  ["Notcher, ball mill, glovebox", "Stacker cuts sheets. Powder is already sized. One dry room"],
  ["Helium tester, second cycler, CT, AGV", "Pressure decay, one channel design, carts and racks"],
];

export default function LfpCellLine() {
  return (
    <Stack gap={28}>
      <Stack gap={8}>
        <H1>Prismatic LFP line, stripped to the cell</H1>
        <Text tone="secondary">
          Machines to build from scratch for one sealed prismatic LFP cell. The cell floor receives materials from the feedstock plants. Planning inventory, 23 Dec 2026. Fill hold −50 °C. Formation starts from the published 25 °C protocol.
        </Text>
      </Stack>

      <Grid columns={3} gap={16}>
        <Stat value="21" label="Processes, receive through grade" />
        <Stat value="16" label="Materials that stay in the cell" />
        <Stat value="14" label="Machine designs, 17 units" />
      </Grid>

      <Callout tone="info" title="What this line is allowed to contain">
        Two wet paths that must not share a vessel or a roll: NMP cathode and water anode. One dry room. One welder of each kind. One cycler design. Powder, foil, separator, electrolyte, and can plants sit on the feedstock path, off this floor.
      </Callout>

      <Stack gap={12}>
        <H2>Processes in order</H2>
        <Text tone="secondary">
          Coat and dry share a machine. Form, age, and grade share a channel. Vacuum dry, the short test, and the leak test have no yield number in the 90% planning model yet.
        </Text>
        <Table
          headers={["Step", "Process", "Where", "What is required"]}
          rows={processes}
        />
      </Stack>

      <Stack gap={12}>
        <H2>What stays in the cell</H2>
        <Text tone="secondary">
          NMP, water, and argon are used and do not remain in the product. Anode carbon black, a nickel tab, a ceramic-coated separator, and a nitrogen supply were cut.
        </Text>
        <Table headers={["Component", "Role", "Planning note"]} rows={inCell} />
        <Text size="small" tone="tertiary">
          Masses are kilograms per started kWh. Coat, foil, separator, and electrolyte figures are planning calculations. Can, tab, wrap, and plug masses stay off the bill.
        </Text>
      </Stack>

      <Divider />

      <Stack gap={12}>
        <H2>Machines to build</H2>
        <Text tone="secondary">
          Seventeen units, fourteen drawings. Extra formation channels are copies of one board. The copy count is not set.
        </Text>
        <Table headers={["Design", "Units", "Constraint"]} rows={build} />
      </Stack>

      <Stack gap={12}>
        <H2>Machines left off the cell floor</H2>
        <Table headers={["Left off", "Reason"]} rows={cut} />
      </Stack>
    </Stack>
  );
}
