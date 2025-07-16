import json

def export_snapshot(persona_data, file="persona_snapshot.json"):
    with open(file, "w") as f:
        json.dump(persona_data, f, indent=2)
    print(f"[APM] Snapshot exported to {file}")

if __name__ == "__main__":
    persona = {
        "persona_id": "CivicOptimizer",
        "consistency_score": 94.2,
        "drift": [22.1, 25.7, 31.4]
    }
    export_snapshot(persona)
