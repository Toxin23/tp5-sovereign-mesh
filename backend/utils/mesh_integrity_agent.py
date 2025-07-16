import json
import os
from datetime import datetime

# 🎯 Define key mesh files and their default contents
default_files = {
    "frontend/data/persona_export.json": {
        "metrics": {"pulse": 80, "tone": "neutral", "gaze": "center"},
        "identity_tokens": ["TP5_Operator"],
        "state": "Stable"
    },
    "frontend/data/diagnostic_log.json": [],
    "frontend/data/biometric_signals.json": [
        {
            "timestamp": datetime.utcnow().isoformat(),
            "pulse": 80,
            "tone": "neutral",
            "gaze": "center",
            "origin": "TP5_Node_1"
        }
    ],
    "frontend/data/orb_manifest.json": {
        "timestamp": "",
        "pulse": "",
        "tone": "",
        "gaze": "",
        "tokens": [],
        "override_state": "",
        "verdict_trace": "",
        "entropy_tag": 0,
        "signature": ""
    }
}

# 🧬 Patch logic: ensure existence + valid JSON structure
def patch_files():
    for path, content in default_files.items():
        if not os.path.exists(path):
            print(f"🛠️ Created missing file: {path}")
            with open(path, "w") as f:
                json.dump(content, f, indent=2)
        else:
            try:
                with open(path, "r") as f:
                    json.load(f)  # Validate structure
            except json.JSONDecodeError:
                print(f"⚠️ Corrupted file: {path} — resetting")
                with open(path, "w") as f:
                    json.dump(content, f, indent=2)

    print("✅ Mesh integrity scan and repair complete.")

if __name__ == "__main__":
    patch_files()
