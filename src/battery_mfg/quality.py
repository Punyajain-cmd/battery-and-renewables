"""Control plan for the two cell lines.

Each check names the target this design already uses. Where no tolerance
has been measured on this line, the check says so and leaves it open.
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class Check:
    line: str
    process: str
    characteristic: str
    target: str
    action: str


CHECKS: tuple[Check, ...] = (
    Check("LFP", "receive", "LFP powder lot", "LFP receiving window, including at least 154 mAh/g", "Reject the lot"),
    Check("LFP", "receive", "graphite powder lot", "Xingyao XYSM-2 window, 355–365 mAh/g", "Reject the lot"),
    Check("LFP", "receive", "electrolyte water", "At or below 20 ppm", "Reject the batch"),
    Check("LFP", "mix cathode", "solids content", "50 wt%, tolerance open", "Hold the batch"),
    Check("LFP", "mix anode", "solids content", "45 wt%, tolerance open", "Hold the batch"),
    Check("LFP", "coat cathode", "coat loading per face", "21.3 mg/cm², tolerance open", "Send to recoat"),
    Check("LFP", "coat anode", "coat loading per face", "9.35 mg/cm², tolerance open", "Send to recoat"),
    Check("LFP", "calender cathode", "single-side thickness", "75.6 µm, tolerance open", "Send to recoat"),
    Check("LFP", "calender anode", "single-side thickness", "56.8 µm, tolerance open", "Send to recoat"),
    Check("LFP", "slit", "copper on cathode edge", "No copper after a campaign change", "Clean down and recheck"),
    Check("LFP", "stack", "sheet count", "38 cathode and 39 anode sheets", "Send to scrap"),
    Check("LFP", "short test", "isolation", "No short between terminals or to the can", "Do not fill"),
    Check("LFP", "fill", "dry-room dew point", "At or below −50 °C", "Stop filling"),
    Check("LFP", "fill", "electrolyte dose", "1.3 g/Ah, about 263 g per 202 Ah cell", "Send to scrap"),
    Check("LFP", "leak test", "pressure decay", "Limit open", "Send to scrap"),
    Check("LFP", "form", "voltage window", "2.5–3.65 V at 25 °C", "Reject the cell"),
    Check("LFP", "grade", "capacity and resistance", "Grade window open", "Reject the cell"),
    Check("NFPP", "receive", "NFPP powder lot", "NFPP receiving window, including at least 128 mAh/g", "Reject the lot"),
    Check("NFPP", "receive", "hard-carbon lot", "Hard-carbon window, including at least 325 mAh/g", "Reject the lot"),
    Check("NFPP", "fill", "dry-room dew point", "At or below −40 °C", "Stop filling"),
    Check("NFPP", "form", "charge steps", "0.1C to 1.80 V, then 0.2C to 3.10 V", "Reject the cell"),
    Check("NFPP", "age", "rest time", "At least 24 h", "Keep aging"),
)
