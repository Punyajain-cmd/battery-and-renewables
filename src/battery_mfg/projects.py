"""The workstreams that follow from the manufacturing focus."""

from __future__ import annotations

PROJECTS = (
    {
        "id": "01-lfp-cell-factory",
        "title": "LFP prismatic cell factory",
        "why": (
            "LFP is already more than half of global EV batteries and more than "
            "90% of stationary storage. The cell contains no nickel, cobalt, or rare earths."
        ),
        "first_gate": (
            "Hold formation yield, coating-defect rate, and moisture at the dry-room "
            "exit on one prismatic LFP line before adding nameplate capacity."
        ),
        "measure": (
            "Good kWh per started kWh, electrode thickness variation, and days from "
            "slurry to a cell that passes the capacity check."
        ),
    },
    {
        "id": "02-cathode-and-anode",
        "title": "LFP cathode powder and graphite anode",
        "why": (
            "Cell assembly still imports the materials that set cost and supply risk. "
            "In 2024 China made about 98% of LFP cathode and about 93% of anode material."
        ),
        "first_gate": (
            "Specify an iron-phosphate to LFP route and a graphite route with impurity "
            "limits a cell line can actually coat, then price them against imported powder."
        ),
        "measure": (
            "Kilograms of Li, Fe, P, and anode carbon per good kWh, plus the share of "
            "those kilograms made on site."
        ),
    },
    {
        "id": "03-sodium-ion-storage",
        "title": "NFPP sodium-ion for stationary storage",
        "why": (
            "NFPP with a hard-carbon anode drops lithium, nickel, cobalt, and graphite. "
            "Lower Wh/kg is acceptable in a container that does not have to move."
        ),
        "first_gate": (
            "Compare NFPP | hard carbon against LFP | graphite on active-material "
            "dollars per kWh, cycle life, and cold-temperature capacity before a pilot line."
        ),
        "measure": (
            "Sodium, iron, and phosphorus kilograms per kWh, hard-carbon cost, and "
            "Wh/kg at the cell, not just the cathode."
        ),
    },
    {
        "id": "04-ree-free-motors",
        "title": "Rare-earth-free motors, kept separate from the cell plant",
        "why": (
            "A 100 kW permanent-magnet motor uses about 0.6 kg of rare-earth oxides. "
            "The cells paired with that motor use none. Induction and externally "
            "excited motors are the rare-earth lever."
        ),
        "first_gate": (
            "Pick one vehicle class and compare a permanent-magnet motor with an "
            "induction or externally excited motor on efficiency, mass, and magnet mass."
        ),
        "measure": (
            "Rare-earth oxide kilograms per vehicle, and cell rare-earth kilograms, "
            "reported as two numbers."
        ),
    },
    {
        "id": "05-plant-energy-and-carbon",
        "title": "Plant energy, carbon, and renewable supply",
        "why": "Graphitization, formation, drying, and dry rooms set most of the energy the plant uses.",
        "first_gate": "Meter electricity and gas on the first line and compare them with the planning inventory.",
        "measure": "kWh of electricity and gas, and kg CO2-eq, per good kWh.",
    },
    {
        "id": "06-packs-and-storage",
        "title": "Vehicle packs and storage containers",
        "why": "Shipped cells become a 400 V vehicle pack or a 1500 V storage container.",
        "first_gate": "Build one string and check isolation, balance, and temperature.",
        "measure": "Pack Wh/kg, container kWh, and round-trip efficiency.",
    },
    {
        "id": "07-scrap-recycling",
        "title": "Scrap recovery",
        "why": "Reject cells and assembly scrap hold lithium, iron phosphate, copper, and aluminum.",
        "first_gate": "Return recovered FePO4 and Li2CO3 to LFP synthesis and pass the receiving window.",
        "measure": "Share of lithium and copper recovered from scrap.",
    },
)
