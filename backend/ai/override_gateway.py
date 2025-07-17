import json, os
from datetime import datetime

OVERRIDE_PATH = "frontend/data/override_packets.json"

def emit_override(reason):
    payload = {
        "timestamp": datetime.utcnow().isoformat(),
        "triggered_by": "copilot_module",
        "reason": reason,
        "status": "pending"
    }
    if not os.path.exists(OVERRIDE_PATH):
        with open(OVERRIDE_PATH, "w") as f:
            json.dump([], f)

    with open(OVERRIDE_PATH, "r") as f:
        packets = json.load(f)

    packets.append(payload)
    with open(OVERRIDE_PATH, "w") as f:
        json.dump(packets, f, indent=2)
    print("🚨 Override packet created.")
