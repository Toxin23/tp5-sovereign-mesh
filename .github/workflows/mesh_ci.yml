import json, os
from datetime import datetime

SOURCE = "telemetry_log.json"
EMIT_PATH = "frontend/trust_mesh/trust_stream.json"

def transform_verdicts(verdicts):
    return [
        {
            "layer": layer,
            "status": status,
            "timestamp": datetime.utcnow().isoformat() + "Z"
        }
        for layer, status in verdicts.items()
    ]

def emit_trust_stream():
    if not os.path.exists(SOURCE):
        print("⚠️ Telemetry log not found — skipping trust emission")
        return

    with open(SOURCE, "r") as f:
        verdicts = json.load(f)

    stream = transform_verdicts(verdicts)

    os.makedirs(os.path.dirname(EMIT_PATH), exist_ok=True)
    with open(EMIT_PATH, "w") as f:
        json.dump(stream, f, indent=2)

    print(f"📡 Trust mesh stream updated at {EMIT_PATH}")

if __name__ == "__main__":
    emit_trust_stream()
