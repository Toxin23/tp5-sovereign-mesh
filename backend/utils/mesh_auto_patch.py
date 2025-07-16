import json
import os

# Define critical mesh files and their default contents
default_files = {
    "frontend/data/persona_export.json": {
        "metrics": {"pulse": 80, "tone": "neutral", "gaze": "center"},
        "identity_tokens": ["TP5_Operator"],
        "state": "Stable"
    },
    "frontend/data/diagnostic_log.json": [],
    "frontend/data/biometric_signals.json": [
        {
            "timestamp": "2025-07-16T15:00:00Z",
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

def patch_files():
    for path, content in default_files.items():
        if not os.path.exists(path):
            print(f"🔧 Missing: {path} — creating default.")
            with open(path, "w") as f:
                json.dump(content, f, indent=2)
        else:
            try:
                with open(path, "r") as f:
                    json.load(f)  # Just verify it's valid
            except json.JSONDecodeError:
                print(f"⚠️ Corrupted: {path} — resetting.")
                with open(path, "w") as f:
                    json.dump(content, f, indent=2)

    print("✅ Mesh self-healing complete.")

if __name__ == "__main__":
    patch_files()
