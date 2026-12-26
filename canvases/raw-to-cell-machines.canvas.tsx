import { Callout, Divider, Grid, H1, H2, Stack, Stat, Table, Text } from "cursor/canvas";

const heat = [
  ["Iron phosphate precipitate", "60–80 °C", "aqueous", "fepo4_reactor"],
  ["Iron phosphate dry", "100–180 °C", "air", "spray_dryer"],
  ["LFP calcination", "600–750 °C", "nitrogen or argon", "lfp_calciner"],
  ["Coke calcination", "above 1000 °C", "low oxygen", "coke_calciner"],
  ["Graphitization", "about 3000 °C", "packed coke bed", "graphitizer"],
  ["Pitch carbonization", "1000–1200 °C", "inert", "carbonizer"],
  ["Graphite dry", "about 100 °C", "air", "graphite_dryer"],
  ["Aluminum melt", "700–740 °C", "covered melt", "al_melt"],
  ["Aluminum foil anneal", "380–460 °C", "protective", "al_anneal"],
  ["Copper foil plate", "35–55 °C", "acid sulfate bath", "cu_drum"],
  ["Copper foil anneal", "175–300 °C", "nitrogen", "cu_anneal"],
  ["Separator extrude", "about 170 °C", "air", "separator_extruder"],
  ["Separator anneal and stretch", "about 120 °C", "air", "separator_stretch"],
  ["Cathode coat dry", "80–100 °C", "air, NMP exhaust", "coater"],
  ["Anode coat dry", "55–110 °C", "air", "coater"],
  ["Electrode vacuum dry", "120 °C", "vacuum, then dry air", "vacuum_oven"],
  ["Calender rolls", "85 °C", "air", "calender"],
  ["Wet, form, age", "25 °C, then 30–60 °C", "sealed cell", "formation_rack"],
];

const raw = [
  ["1–3", "Iron sulfate and phosphoric acid to FePO4", "reactor, filter press, spray dryer"],
  ["4–6", "FePO4, Li2CO3, and glucose to cathode powder", "mixer, inert calciner, jet mill"],
  ["7–13", "Coke to anode powder", "calciner, mill, graphitizer, pitch coater, carbonizer, leach tank, dryer"],
  ["14–17", "Aluminum ingot to cathode foil and can sheet", "melt, twin-roll caster, foil mill, anneal"],
  ["18–19", "Copper cathode to anode foil", "drum plater, nitrogen anneal"],
  ["20–21", "Polyethylene to separator", "extruder, anneal and stretch"],
  ["22–23", "Sheet to can; salt and solvents to electrolyte", "can press, blend tank"],
];

const machines = [
  ["fepo4_reactor.step", "Jacketed precipitation vessel"],
  ["filter_press.step", "Eight-plate filter"],
  ["spray_dryer.step", "Chamber, heater, cyclone"],
  ["lfp_mixer.step", "Precursor bowl"],
  ["lfp_calciner.step", "Inert tube, three heater zones"],
  ["jet_mill.step", "Mill, classifier, cyclone"],
  ["coke_calciner.step", "Rotary kiln"],
  ["graphitizer.step", "Refractory bed, electrodes, crucible"],
  ["pitch_coater.step", "Heated bowl"],
  ["carbonizer.step", "Inert chamber"],
  ["leach_tank.step", "Purification vessel"],
  ["graphite_dryer.step", "Tray oven"],
  ["al_melt.step", "Covered melt furnace"],
  ["twin_roll_caster.step", "Two casting rolls"],
  ["foil_mill.step", "Work rolls and backup rolls"],
  ["al_anneal.step", "Foil anneal furnace"],
  ["cu_drum.step", "Titanium drum in a plating tank"],
  ["cu_anneal.step", "Nitrogen anneal furnace"],
  ["separator_extruder.step", "Barrel, die, chill roll"],
  ["separator_stretch.step", "Anneal oven and stretch oven"],
  ["can_press.step", "Punch and die"],
  ["electrolyte_blender.step", "Dry-air blend tank"],
  ["slurry_mixer.step", "Planetary vessel, 400 mm inside diameter"],
  ["coater.step", "Slot die and three 1 m oven zones"],
  ["calender.step", "300 mm rolls, 340 mm face"],
  ["slitter.step", "Shear shafts, 300 mm web"],
  ["vacuum_oven.step", "Chamber and shelf"],
  ["dehumidifier.step", "Desiccant wheel, fan, heater"],
  ["stacker.step", "Separator unwind and two magazines"],
  ["ultrasonic_welder.step", "Transducer, horn, anvil"],
  ["laser_welder.step", "Source, gantry, fixture"],
  ["filler.step", "Tank, dose piston, nest"],
  ["formation_rack.step", "Channel and three shelves"],
  ["leak_tester.step", "Pressure chamber"],
  ["dust_collector.step", "Filter house and fan"],
  ["nmp_still.step", "Column, reboiler, condenser, receiver"],
];

export default function RawToCellMachines() {
  return (
    <Stack gap={28}>
      <Stack gap={8}>
        <H1>Raw feedstock to a prismatic LFP cell</H1>
        <Text tone="secondary">
          Heat treatments, the feedstock path, and the 41 machine assemblies in cad/step. Planning basis, 26 Dec 2026. No heat setpoint is locked. Web width 300 mm is a planning choice.
        </Text>
      </Stack>

      <Grid columns={3} gap={16}>
        <Stat value="23" label="Feedstock steps before the cell line" />
        <Stat value="20" label="Heat treatments, none locked" />
        <Stat value="2.19 µm" label="Calender midspan deflection at the design load" />
      </Grid>

      <Callout tone="info" title="What the furnace is allowed to do">
        The LFP calciner is built to cover 600–750 °C under inert gas. A published 650 °C lot reached 151.2 mAh/g, under this line’s 154 mAh/g floor, so 650 °C is not the setpoint. The lot sets the temperature after it passes the powder window.
      </Callout>

      <Stack gap={12}>
        <H2>Heat treatments</H2>
        <Text tone="secondary">
          Published ranges. Atmosphere is part of the machine, not a later add-on. Sources are in outputs/heat_treatments.csv.
        </Text>
        <Table headers={["Step", "Temperature", "Atmosphere", "Machine"]} rows={heat} />
      </Stack>

      <Stack gap={12}>
        <H2>Feedstock path</H2>
        <Table headers={["Steps", "What changes", "Machines"]} rows={raw} />
        <Text size="small" tone="tertiary">
          LiPF6 salt is a bought feedstock. The blend tank is on the line. Salt synthesis is not.
        </Text>
      </Stack>

      <Divider />

      <Stack gap={12}>
        <H2>Calender sizing</H2>
        <Text>
          Design line load 1000 N/mm on a 340 mm face is 340 kN. A 300 mm steel roll, simply supported, deflects 2.19 µm at midspan under that uniform load. The load is a machine capability, not a load this electrode has been shown to need.
        </Text>
      </Stack>

      <Stack gap={12}>
        <H2>STEP assemblies</H2>
        <Text tone="secondary">
          Each file is a named solid assembly in cad/step. Rebuild with python cad/build_machines.py. These are mechanism models for editing.
        </Text>
        <Table headers={["File", "What the assembly contains"]} rows={machines} />
      </Stack>
    </Stack>
  );
}
