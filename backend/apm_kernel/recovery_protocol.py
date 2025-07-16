import json
from datetime import datetime

with open("frontend/data/persona_export.json") as f:
    persona = json.load(f)

# Simulated telemetry reactivation
restored_state = {
    "timestamp": datetime.utcnow().isoformat(),
    "status": "Reintegration Complete",
    "metrics": persona["metrics"],
    "tokens": persona["identity_tokens"]
}

with open("frontend/data/diagnostic_log.json", "r") as f:
    log = json.load(f)

log.append({
    "timestamp": restored_state["timestamp"],
    "message": "🔁 Persona reintegrated with restored metrics and token state"
})

with open("frontend/data/diagnostic_log.json", "w") as f:
    json.dump(log, f, indent=2)

print("✅ Recovery protocol executed.")
