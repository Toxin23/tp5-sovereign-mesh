import json, subprocess
from health_beacon import check_health
from generate_requirements_from_optimizer import extract_imports

LAYERS = [
    "backend/ai/mesh_optimizer.py",
    "scripts/generate_requirements_from_optimizer.py",
    "integrity_scanner.py"
]

def evaluate_layers():
    verdicts = {}
    for layer in LAYERS:
        verdicts[layer] = check_health(layer)
    return verdicts

def record_telemetry(verdicts):
    with open("telemetry_log.json", "w") as f:
        json.dump(verdicts, f, indent=2)

def initiate_override():
    print("🧠 Triggering override fallback...")
    subprocess.run(["python", "scripts/generate_requirements_from_optimizer.py"])

if __name__ == "__main__":
    verdicts = evaluate_layers()
    record_telemetry(verdicts)

    if any("❌" in status for status in verdicts.values()):
        initiate_override()
    else:
        print("✅ All layers mesh-ready. Proceeding.")
