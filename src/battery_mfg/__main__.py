"""Write the baseline electrode-balance and yield tables."""

from __future__ import annotations

import csv
from pathlib import Path

from battery_mfg.balance import DESIGNS, all_rows, ree_oxide_tonnes_for_pm_motors
from battery_mfg.cellest import CASES, FORMATS, first_line
from battery_mfg.line import baseline_steps, rollup_totals, scale_to_yield, scrap_rollup
from battery_mfg.motors import MOTORS, recommend_motor
from battery_mfg.plant import (
    annual_purchase,
    graphite_precursor_purchase,
    lfp_cell_material_purchase,
    lfp_precursor_purchase,
    nfpp_annual_purchase,
    nfpp_cell_material_purchase,
    nfpp_precursor_purchase,
)
from battery_mfg.process import (
    COMPONENTS,
    MACHINES,
    PROCESSES,
    machine_design_count,
    machine_unit_count,
)
from battery_mfg.design import calender_midspan_deflection_m, calender_nip_force_n
from battery_mfg.finish import CLOSED, OPEN
from battery_mfg.heat import HEAT_STEPS
from battery_mfg.powder import GRAPHITE_LIMITS, HARD_CARBON_LIMITS, LFP_LIMITS, NFPP_LIMITS
from battery_mfg.raw import RAW_STEPS
from battery_mfg.nfpp import (
    EES_HOUSING_MM,
    EES_NFPP_WH,
    NFPP_ANODE_DRY,
    NFPP_CATHODE_DRY,
    NFPP_COLLECTOR,
    NFPP_ELECTROLYTE,
    NFPP_FILL_DEW_POINT_C,
    NFPP_FORMATION_START,
    nfpp_coat_bill_kg_per_started_kwh,
    nfpp_modeled_cell_bill_kg_per_kwh,
)
from battery_mfg.nfpp_line import NFPP_COMPONENTS, NFPP_MACHINES, NFPP_PROCESSES
from battery_mfg.nfpp_raw import NFPP_HEAT_STEPS, NFPP_RAW_STEPS
from battery_mfg.recipe import (
    ANODE_DRY,
    CATHODE_DRY,
    ELECTROLYTE,
    FILL_DEW_POINT_C,
    FORMATION_START,
    HEAT_STARTS,
    cell_bill_kg_per_started_kwh,
)
from battery_mfg.program import decision
from battery_mfg.projects import PROJECTS
from battery_mfg.yield_cost import active_usd_per_good_kwh, ola_cost_index, saleable_gwh

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "outputs"

BALANCE_FIELDS = [
    "label",
    "cell_voltage_v",
    "cathode_kg_per_kwh",
    "anode_kg_per_kwh",
    "Li",
    "Na",
    "Ni",
    "Co",
    "Mn",
    "Fe",
    "P",
    "anode_carbon",
    "rare_earth",
    "cathode_usd_per_kwh",
    "anode_usd_per_kwh",
    "active_usd_per_kwh",
]

YIELDS = (0.60, 0.70, 0.80, 0.85, 0.90, 0.95)
NAMEPLATE_GWH = 10.0
PACK_KWH = 60.0
MOTOR_KW = 100.0


def _write_csv(path: Path, fieldnames: list[str], rows: list[dict]) -> None:
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def main() -> None:
    OUT.mkdir(exist_ok=True)
    rows = all_rows()
    _write_csv(OUT / "electrode_balance.csv", BALANCE_FIELDS, rows)

    yield_rows = []
    for design in DESIGNS.values():
        for yield_fraction in YIELDS:
            yield_rows.append(
                {
                    "label": design.label,
                    "yield": yield_fraction,
                    "active_usd_per_good_kwh": round(
                        active_usd_per_good_kwh(design, yield_fraction), 2
                    ),
                    "ola_cost_index_vs_import": round(ola_cost_index(yield_fraction), 3),
                    "saleable_gwh_from_10gwh_nameplate": round(
                        saleable_gwh(NAMEPLATE_GWH, yield_fraction), 2
                    ),
                }
            )
    _write_csv(
        OUT / "yield_sensitivity.csv",
        [
            "label",
            "yield",
            "active_usd_per_good_kwh",
            "ola_cost_index_vs_import",
            "saleable_gwh_from_10gwh_nameplate",
        ],
        yield_rows,
    )

    vehicles_per_gwh = 1_000_000 / PACK_KWH
    ree_tonnes = ree_oxide_tonnes_for_pm_motors(vehicles_per_gwh, MOTOR_KW)
    print("Electrode balance, started-cell basis, N/P = 1.10")
    print(
        f"{'Chemistry':<24} {'V':>5} {'CAM':>7} {'AAM':>7} "
        f"{'Li':>7} {'Na':>7} {'Ni':>7} {'Co':>7} {'REE':>6} {'Active$':>8}"
    )
    for row in rows:
        print(
            f"{row['label']:<24} {row['cell_voltage_v']:5.2f} "
            f"{row['cathode_kg_per_kwh']:7.3f} {row['anode_kg_per_kwh']:7.3f} "
            f"{row['Li']:7.3f} {row['Na']:7.3f} {row['Ni']:7.3f} {row['Co']:7.3f} "
            f"{row['rare_earth']:6.1f} {row['active_usd_per_kwh']:8.2f}"
        )
    print()
    print("Masses are kg per started kWh. Active$ is cathode plus anode only.")
    print(
        f"A 1 GWh fleet of {PACK_KWH:.0f} kWh packs is {vehicles_per_gwh:,.0f} vehicles. "
        f"Permanent-magnet motors at {MOTOR_KW:.0f} kW use {ree_tonnes:.1f} t rare-earth oxide. "
        "The cells use 0 t."
    )
    cell_rows = []
    for case in CASES.values():
        for cell_format in FORMATS:
            cell_rows.append(
                {
                    "label": case.label,
                    "format": cell_format,
                    "usd_per_kwh": case.usd_per_kwh[cell_format],
                    "prismatic_wh_per_kg": case.prismatic_wh_per_kg,
                    "contains_nickel": case.contains_nickel,
                    "contains_lithium": case.contains_lithium,
                }
            )
    _write_csv(
        OUT / "cellest_factory_cost.csv",
        [
            "label",
            "format",
            "usd_per_kwh",
            "prismatic_wh_per_kg",
            "contains_nickel",
            "contains_lithium",
        ],
        cell_rows,
    )

    started_kwh = NAMEPLATE_GWH * 1_000_000
    line_rows = scrap_rollup(started_kwh, baseline_steps())
    _write_csv(
        OUT / "lfp_line_scrap.csv",
        [
            "step",
            "scrap_class",
            "step_yield",
            "entering_kwh",
            "scrap_kwh",
            "leaving_kwh",
            "cumulative_yield",
            "recovered_active_usd",
        ],
        line_rows,
    )
    totals = rollup_totals(line_rows)
    print()
    print("CellEst 3.0 prismatic cell cost, China gigafactory case")
    for case in CASES.values():
        nickel = "nickel" if case.contains_nickel else "no nickel"
        print(f"  {case.label:<24} ${case.usd_per_kwh['prismatic']:5.1f}/kWh  {nickel}")
    chosen = first_line()
    print(
        f"First line: {chosen.label} prismatic at "
        f"${chosen.usd_per_kwh['prismatic']:.1f}/kWh. "
        f"NFPP prismatic is ${CASES['nfpp'].usd_per_kwh['prismatic']:.1f}/kWh."
    )
    print()
    print(f"LFP line at 90% good output, {NAMEPLATE_GWH:.0f} GWh started")
    print(
        f"  recoat {totals['recoat'] / 1e6:.3f} GWh, "
        f"black mass {totals['black_mass'] / 1e6:.3f} GWh, "
        f"lost {totals['lost'] / 1e6:.3f} GWh, "
        f"good {totals['good_kwh'] / 1e6:.3f} GWh"
    )
    print(f"  recoat credit ${totals['recovered_active_usd']:,.0f} of active material")
    for checkpoint in (0.70, 0.85, 0.90):
        checkpoint_totals = rollup_totals(scrap_rollup(started_kwh, scale_to_yield(checkpoint)))
        print(
            f"  {checkpoint:.0%} checkpoint ships "
            f"{checkpoint_totals['good_kwh'] / 1e6:.2f} GWh"
        )
    _write_csv(
        OUT / "lfp_powder_window.csv",
        ["label", "unit", "minimum", "maximum", "source"],
        [
            {
                "label": limit.label,
                "unit": limit.unit,
                "minimum": "" if limit.minimum is None else limit.minimum,
                "maximum": "" if limit.maximum is None else limit.maximum,
                "source": limit.source,
            }
            for limit in LFP_LIMITS
        ],
    )
    _write_csv(
        OUT / "motor_comparison.csv",
        ["label", "mass_kg", "magnet_kg", "copper_kg", "steel_kg", "peak_efficiency_pct", "needs_rotor_cooling"],
        [
            {
                "label": motor.label,
                "mass_kg": motor.mass_kg,
                "magnet_kg": motor.magnet_kg,
                "copper_kg": motor.copper_kg,
                "steel_kg": motor.steel_kg,
                "peak_efficiency_pct": "" if motor.peak_efficiency_pct is None else motor.peak_efficiency_pct,
                "needs_rotor_cooling": motor.needs_rotor_cooling,
            }
            for motor in MOTORS.values()
        ],
    )
    finished = decision(True)
    print()
    print("Finished decision")
    print(
        f"  Cell: {finished['cell']} {finished['cell_format']} "
        f"at ${finished['cell_usd_per_kwh']}/kWh"
    )
    print(
        f"  Storage alternative: {finished['storage_alternative']} "
        f"at ${finished['storage_usd_per_kwh']}/kWh"
    )
    print(
        f"  Per good kWh at 90%: Li {finished['lithium_kg_per_good_kwh']:.3f} kg, "
        f"Fe {finished['iron_kg_per_good_kwh']:.3f} kg, "
        f"P {finished['phosphorus_kg_per_good_kwh']:.3f} kg, "
        f"anode carbon {finished['anode_carbon_kg_per_good_kwh']:.3f} kg, "
        f"rare earth {finished['cell_rare_earth_kg_per_kwh']:.1f} kg"
    )
    print(
        f"  Motor with rotor cooling: {finished['motor']}, "
        f"{finished['motor_mass_kg']} kg, {finished['motor_magnet_kg']} kg magnet"
    )
    print(
        f"  Motor without rotor cooling: {recommend_motor(False).label}, "
        f"{recommend_motor(False).mass_kg} kg"
    )
    print()
    print("Projects")
    for project in PROJECTS:
        print(f"- {project['id']}: {project['title']}")
    print(f"Wrote {OUT / 'electrode_balance.csv'}")
    print(f"Wrote {OUT / 'yield_sensitivity.csv'}")
    print(f"Wrote {OUT / 'cellest_factory_cost.csv'}")
    print(f"Wrote {OUT / 'lfp_line_scrap.csv'}")
    print(f"Wrote {OUT / 'lfp_powder_window.csv'}")
    _write_csv(
        OUT / "graphite_powder_window.csv",
        ["label", "unit", "minimum", "maximum", "source"],
        [
            {
                "label": limit.label,
                "unit": limit.unit,
                "minimum": "" if limit.minimum is None else limit.minimum,
                "maximum": "" if limit.maximum is None else limit.maximum,
                "source": limit.source,
            }
            for limit in GRAPHITE_LIMITS
        ],
    )
    buy_rows = annual_purchase(NAMEPLATE_GWH)
    _write_csv(
        OUT / "lfp_plant_buy.csv",
        ["material", "gross_tonnes", "recovered_tonnes", "net_tonnes", "net_kg_per_good_kwh"],
        buy_rows,
    )
    print(f"LFP buy for {NAMEPLATE_GWH:.0f} GWh started, net of recoat credit")
    for row in buy_rows:
        print(
            f"  {row['material']:<14} net {row['net_tonnes']:8.1f} t"
            f"  ({row['net_kg_per_good_kwh']:.3f} kg/good kWh)"
        )
    print(f"Wrote {OUT / 'graphite_powder_window.csv'}")
    print(f"Wrote {OUT / 'lfp_plant_buy.csv'}")
    print(f"Wrote {OUT / 'motor_comparison.csv'}")
    _write_csv(
        OUT / "lfp_processes.csv",
        ["order", "name", "line_step", "what", "machine_id", "in_dry_room"],
        [
            {
                "order": process.order,
                "name": process.name,
                "line_step": process.line_step,
                "what": process.what,
                "machine_id": process.machine_id,
                "in_dry_room": process.in_dry_room,
            }
            for process in PROCESSES
        ],
    )
    _write_csv(
        OUT / "lfp_components.csv",
        ["name", "kind", "keep", "why"],
        [
            {
                "name": component.name,
                "kind": component.kind,
                "keep": component.keep,
                "why": component.why,
            }
            for component in COMPONENTS
        ],
    )
    _write_csv(
        OUT / "lfp_machines.csv",
        ["id", "name", "keep", "copies", "must_have", "leave_off"],
        [
            {
                "id": machine.id,
                "name": machine.name,
                "keep": machine.keep,
                "copies": machine.copies,
                "must_have": machine.must_have,
                "leave_off": machine.leave_off,
            }
            for machine in MACHINES
        ],
    )
    print(
        f"Cell line: {len(PROCESSES)} processes, "
        f"{machine_design_count()} machine designs, "
        f"{machine_unit_count()} units before extra formation channels"
    )
    for machine in MACHINES:
        if machine.keep:
            print(f"  build {machine.copies} x {machine.name}")
    print(f"Wrote {OUT / 'lfp_processes.csv'}")
    print(f"Wrote {OUT / 'lfp_components.csv'}")
    print(f"Wrote {OUT / 'lfp_machines.csv'}")
    _write_csv(
        OUT / "heat_treatments.csv",
        ["order", "name", "temperature", "atmosphere", "purpose", "source", "locked", "machine_id"],
        [
            {
                "order": step.order,
                "name": step.name,
                "temperature": step.temperature,
                "atmosphere": step.atmosphere,
                "purpose": step.purpose,
                "source": step.source,
                "locked": step.locked,
                "machine_id": step.machine_id,
            }
            for step in HEAT_STEPS
        ],
    )
    _write_csv(
        OUT / "raw_to_cell.csv",
        ["order", "name", "machine_id", "feedstock", "product"],
        [
            {
                "order": step.order,
                "name": step.name,
                "machine_id": step.machine_id,
                "feedstock": step.feedstock,
                "product": step.product,
            }
            for step in RAW_STEPS
        ],
    )
    print(
        "Calender planning design: "
        f"{calender_nip_force_n() / 1000:.0f} kN nip, "
        f"{calender_midspan_deflection_m() * 1e6:.2f} um midspan deflection"
    )
    print(f"Wrote {OUT / 'heat_treatments.csv'}")
    print(f"Wrote {OUT / 'raw_to_cell.csv'}")
    _write_csv(
        OUT / "project_gates.csv",
        ["name", "status", "why"],
        [{"name": gate.name, "status": gate.status, "why": gate.why} for gate in CLOSED + OPEN],
    )
    print(f"Design gates: {len(CLOSED)} closed, {len(OPEN)} waiting on a measured lot")
    print(f"Wrote {OUT / 'project_gates.csv'}")
    bill = cell_bill_kg_per_started_kwh()
    _write_csv(
        OUT / "lfp_planning_recipe.csv",
        ["item", "value", "unit"],
        [
            *[{"item": f"cathode {line.name}", "value": line.wt_percent, "unit": "wt% of dry coat"} for line in CATHODE_DRY],
            *[{"item": f"anode {line.name}", "value": line.wt_percent, "unit": "wt% of dry coat"} for line in ANODE_DRY],
            {"item": "electrolyte", "value": ELECTROLYTE, "unit": ""},
            {"item": "fill dew point", "value": FILL_DEW_POINT_C, "unit": "°C"},
            {"item": "formation start", "value": FORMATION_START, "unit": ""},
            *[{"item": name, "value": round(mass, 4), "unit": "kg per started kWh"} for name, mass in bill.items()],
            *[{"item": f"heat start {name}", "value": temperature, "unit": note} for name, temperature, note in HEAT_STARTS],
        ],
    )
    print(
        "Planning bill per started kWh: "
        f"cathode coat {bill['cathode_coat_kg']:.3f} kg, "
        f"anode coat {bill['anode_coat_kg']:.3f} kg, "
        f"Al foil {bill['aluminum_foil_kg']:.3f} kg, "
        f"Cu foil {bill['copper_foil_kg']:.3f} kg, "
        f"separator {bill['separator_kg']:.3f} kg, "
        f"electrolyte {bill['electrolyte_kg']:.3f} kg, "
        f"can shell {bill['can_shell_kg']:.3f} kg"
    )
    print(f"Wrote {OUT / 'lfp_planning_recipe.csv'}")
    nfpp_bill = nfpp_coat_bill_kg_per_started_kwh()
    nfpp_modeled = nfpp_modeled_cell_bill_kg_per_kwh()
    _write_csv(
        OUT / "nfpp_planning_recipe.csv",
        ["item", "value", "unit"],
        [
            *[{"item": f"cathode {line.name}", "value": line.wt_percent, "unit": "wt% of dry coat"} for line in NFPP_CATHODE_DRY],
            *[{"item": f"anode {line.name}", "value": line.wt_percent, "unit": "wt% of dry coat"} for line in NFPP_ANODE_DRY],
            {"item": "collector", "value": NFPP_COLLECTOR, "unit": ""},
            {"item": "electrolyte", "value": NFPP_ELECTROLYTE, "unit": ""},
            {"item": "fill dew point", "value": NFPP_FILL_DEW_POINT_C, "unit": "°C"},
            {"item": "formation start", "value": NFPP_FORMATION_START, "unit": ""},
            *[{"item": name, "value": round(mass, 4), "unit": "kg per started kWh"} for name, mass in nfpp_bill.items()],
            {"item": "modeled housing", "value": f"{EES_HOUSING_MM[0]:.0f} x {EES_HOUSING_MM[1]:.0f} x {EES_HOUSING_MM[2]:.0f}", "unit": "mm"},
            {"item": "modeled cell energy", "value": EES_NFPP_WH, "unit": "Wh"},
            *[{"item": f"modeled {name}", "value": round(mass, 4), "unit": "kg per modeled kWh"} for name, mass in nfpp_modeled.items()],
        ],
    )
    print(
        "NFPP planning coat per started kWh: "
        f"cathode coat {nfpp_bill['cathode_coat_kg']:.3f} kg, "
        f"anode coat {nfpp_bill['anode_coat_kg']:.3f} kg"
    )
    print(
        "NFPP modeled prismatic cell per kWh: "
        f"housing {nfpp_modeled['housing_kg']:.3f} kg, "
        f"electrolyte {nfpp_modeled['electrolyte_kg']:.3f} kg, "
        f"separator {nfpp_modeled['separator_kg']:.3f} kg"
    )
    print(f"Wrote {OUT / 'nfpp_planning_recipe.csv'}")
    _write_csv(
        OUT / "nfpp_raw_to_cell.csv",
        ["order", "name", "machine_id", "feedstock", "product"],
        [
            {
                "order": step.order,
                "name": step.name,
                "machine_id": step.machine_id,
                "feedstock": step.feedstock,
                "product": step.product,
            }
            for step in NFPP_RAW_STEPS
        ],
    )
    _write_csv(
        OUT / "nfpp_heat_treatments.csv",
        ["order", "name", "temperature", "atmosphere", "purpose", "source", "locked", "machine_id"],
        [
            {
                "order": step.order,
                "name": step.name,
                "temperature": step.temperature,
                "atmosphere": step.atmosphere,
                "purpose": step.purpose,
                "source": step.source,
                "locked": step.locked,
                "machine_id": step.machine_id,
            }
            for step in NFPP_HEAT_STEPS
        ],
    )
    nfpp_buy = nfpp_annual_purchase(NAMEPLATE_GWH)
    _write_csv(
        OUT / "nfpp_plant_buy.csv",
        ["material", "gross_tonnes", "recovered_tonnes", "net_tonnes", "net_kg_per_good_kwh"],
        nfpp_buy,
    )
    print(f"NFPP buy for {NAMEPLATE_GWH:.0f} GWh started, net of recoat credit")
    for row in nfpp_buy:
        print(
            f"  {row['material']:<14} net {row['net_tonnes']:8.1f} t"
            f"  ({row['net_kg_per_good_kwh']:.3f} kg/good kWh)"
        )
    print(f"Wrote {OUT / 'nfpp_raw_to_cell.csv'}")
    print(f"Wrote {OUT / 'nfpp_heat_treatments.csv'}")
    print(f"Wrote {OUT / 'nfpp_plant_buy.csv'}")
    _write_csv(
        OUT / "nfpp_processes.csv",
        ["order", "name", "line_step", "what", "machine_id", "in_dry_room"],
        [
            {
                "order": process.order,
                "name": process.name,
                "line_step": process.line_step,
                "what": process.what,
                "machine_id": process.machine_id,
                "in_dry_room": process.in_dry_room,
            }
            for process in NFPP_PROCESSES
        ],
    )
    _write_csv(
        OUT / "nfpp_components.csv",
        ["name", "kind", "keep", "why"],
        [
            {
                "name": component.name,
                "kind": component.kind,
                "keep": component.keep,
                "why": component.why,
            }
            for component in NFPP_COMPONENTS
        ],
    )
    _write_csv(
        OUT / "nfpp_machines.csv",
        ["id", "name", "keep", "copies", "must_have", "leave_off"],
        [
            {
                "id": machine.id,
                "name": machine.name,
                "keep": machine.keep,
                "copies": machine.copies,
                "must_have": machine.must_have,
                "leave_off": machine.leave_off,
            }
            for machine in NFPP_MACHINES
        ],
    )
    _write_csv(
        OUT / "nfpp_powder_window.csv",
        ["label", "unit", "minimum", "maximum", "source"],
        [
            {
                "label": limit.label,
                "unit": limit.unit,
                "minimum": "" if limit.minimum is None else limit.minimum,
                "maximum": "" if limit.maximum is None else limit.maximum,
                "source": limit.source,
            }
            for limit in NFPP_LIMITS
        ],
    )
    _write_csv(
        OUT / "hard_carbon_window.csv",
        ["label", "unit", "minimum", "maximum", "source"],
        [
            {
                "label": limit.label,
                "unit": limit.unit,
                "minimum": "" if limit.minimum is None else limit.minimum,
                "maximum": "" if limit.maximum is None else limit.maximum,
                "source": limit.source,
            }
            for limit in HARD_CARBON_LIMITS
        ],
    )
    lfp_precursors = lfp_precursor_purchase(NAMEPLATE_GWH)
    nfpp_precursors = nfpp_precursor_purchase(NAMEPLATE_GWH)
    _write_csv(
        OUT / "lfp_precursor_buy.csv",
        ["material", "gross_tonnes", "recovered_tonnes", "net_tonnes", "net_kg_per_good_kwh"],
        lfp_precursors,
    )
    _write_csv(
        OUT / "nfpp_precursor_buy.csv",
        ["material", "gross_tonnes", "recovered_tonnes", "net_tonnes", "net_kg_per_good_kwh"],
        nfpp_precursors,
    )
    print(f"NFPP cell line: {len(NFPP_PROCESSES)} processes, aluminum on both electrodes")
    print("LFP precursor buy, net of recoat")
    for row in lfp_precursors:
        print(f"  {row['material']:<14} net {row['net_tonnes']:8.1f} t")
    print("NFPP precursor buy, net of recoat")
    for row in nfpp_precursors:
        print(f"  {row['material']:<14} net {row['net_tonnes']:8.1f} t")
    print(f"Wrote {OUT / 'nfpp_processes.csv'}")
    print(f"Wrote {OUT / 'nfpp_components.csv'}")
    print(f"Wrote {OUT / 'nfpp_machines.csv'}")
    print(f"Wrote {OUT / 'nfpp_powder_window.csv'}")
    print(f"Wrote {OUT / 'hard_carbon_window.csv'}")
    print(f"Wrote {OUT / 'lfp_precursor_buy.csv'}")
    print(f"Wrote {OUT / 'nfpp_precursor_buy.csv'}")
    graphite_precursors = graphite_precursor_purchase(NAMEPLATE_GWH)
    lfp_materials = lfp_cell_material_purchase(NAMEPLATE_GWH)
    nfpp_materials = nfpp_cell_material_purchase(NAMEPLATE_GWH)
    _write_csv(
        OUT / "graphite_precursor_buy.csv",
        ["material", "gross_tonnes", "recovered_tonnes", "net_tonnes", "net_kg_per_good_kwh"],
        graphite_precursors,
    )
    _write_csv(
        OUT / "lfp_cell_material_buy.csv",
        ["material", "gross_tonnes", "recovered_tonnes", "net_tonnes", "net_kg_per_good_kwh"],
        lfp_materials,
    )
    _write_csv(
        OUT / "nfpp_cell_material_buy.csv",
        ["material", "gross_tonnes", "recovered_tonnes", "net_tonnes", "net_kg_per_good_kwh"],
        nfpp_materials,
    )
    print("Graphite precursor buy, net of recoat")
    for row in graphite_precursors:
        print(f"  {row['material']:<14} net {row['net_tonnes']:8.1f} t")
    print("LFP cell-material buy")
    for row in lfp_materials:
        print(f"  {row['material']:<22} net {row['net_tonnes']:8.1f} t")
    print("NFPP cell-material buy")
    for row in nfpp_materials:
        print(f"  {row['material']:<22} net {row['net_tonnes']:8.1f} t")
    print(f"Wrote {OUT / 'graphite_precursor_buy.csv'}")
    print(f"Wrote {OUT / 'lfp_cell_material_buy.csv'}")
    print(f"Wrote {OUT / 'nfpp_cell_material_buy.csv'}")
    write_expansion()


def _dump(name: str, rows: list[dict]) -> None:
    _write_csv(OUT / f"{name}.csv", list(rows[0]), rows)
    print(f"Wrote {OUT / f'{name}.csv'}")


def write_expansion() -> None:
    """Write the plant, system, recycling, and energy tables."""
    from dataclasses import asdict

    from battery_mfg.energy import carbon_rows, cell_energy, energy_totals, feedstock_utilities, hard_carbon_options
    from battery_mfg.fluids import lfp_electrolyte_split, solvent_demand
    from battery_mfg.quality import CHECKS
    from battery_mfg.recycling import RECYCLING_STEPS, recovery_targets, scrap_inventory
    from battery_mfg.renewables import renewable_supply
    from battery_mfg.scenarios import scale_rows, sensitivity_rows
    from battery_mfg.stack import stack_rows
    from battery_mfg.systems import ASSEMBLY_PROCESSES, motor_fleet, system_rows
    from battery_mfg.throughput import throughput

    gwh = NAMEPLATE_GWH
    lines = ("lfp", "nfpp")
    _dump("cell_stack", stack_rows())
    _dump("lfp_electrolyte_split", lfp_electrolyte_split(gwh))
    _dump("solvent_demand", solvent_demand(gwh))
    _dump("feedstock_utilities", [r for k in lines for r in feedstock_utilities(k, gwh)])
    _dump("cell_energy", cell_energy(gwh))
    _dump("energy_totals", [{"line": k.upper(), **energy_totals(k, gwh)} for k in lines])
    _dump("carbon_footprint", [r for k in lines for r in carbon_rows(k, gwh)])
    _dump("hard_carbon_options", hard_carbon_options(gwh))
    _dump("throughput", [r for k in lines for r in throughput(k, gwh)])
    _dump("systems", system_rows(gwh))
    _dump("assembly_processes", [asdict(p) for p in ASSEMBLY_PROCESSES])
    _dump("motor_fleet", motor_fleet(gwh))
    _dump("scrap_inventory", [r for k in lines for r in scrap_inventory(k, gwh)])
    _dump("recovery_targets", recovery_targets(gwh))
    _dump("recycling_steps", [asdict(s) for s in RECYCLING_STEPS])
    _dump("renewable_supply", [r for k in lines for r in renewable_supply(k, gwh)])
    _dump("quality_plan", [asdict(c) for c in CHECKS])
    _dump("scale_scenarios", scale_rows())
    _dump("design_sensitivity", sensitivity_rows())


if __name__ == "__main__":
    main()
