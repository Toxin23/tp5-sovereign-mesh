import json
from datetime import datetime

# Load persona snapshot
with open("frontend/data/persona_export.json") as f:
    persona = json.load(f)

# Generate orb content
orb = {
    "timestamp": datetime.utcnow().isoformat(),
    "pulse": persona["metrics"]["pulse"],
    "tone": persona["metrics"]["tone"],
    "gaze": persona["metrics"]["gaze"],
    "tokens": persona["identity_tokens"],
    "override_state": persona["state"],
    "verdict_trace": "Override Required",
    "entropy_tag": hash(str(persona)) % 9999999
}

# Save orb manifest
with open("frontend/data/orb_manifest.json", "w") as f:
    json.dump(orb, f, indent=2)

print("🟣 Orb minted successfully.")
