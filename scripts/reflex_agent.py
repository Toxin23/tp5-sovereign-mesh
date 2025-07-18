import json, subprocess, os
from health_beacon import check_health
from generate_requirements_from_optimizer import extract_imports

SOURCE = "backend/ai/mesh_optimizer.py"
TARGET = "requirements.txt"
EXCLUDED = {"frontend", "tp5", "orb"}
LAYERS = [
    SOURCE,
    "scripts/generate_requirements_from_optimizer.py",
    "scripts/health_beacon.py",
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
    print("🔁 Regenerating requirements.txt safely...")
    packages = extract_imports(SOURCE)
    safe_packages = [p for p in packages if p.split('.')[0] not in EXCLUDED]
    with open(TARGET, "w") as f:
        for pkg in safe_packages:
            f.write(f"{pkg}\n")

if __name__ == "__main__":
    verdicts = evaluate_layers()
    record_telemetry(verdicts)

    missing_req = not os.path.exists(TARGET)
    unsafe_req = os.path.exists(TARGET) and "frontend" in open(TARGET).read()

    if missing_req or unsafe_req or any("❌" in status for status in verdicts.values()):
        initiate_override()
    else:
        print("✅ Mesh layers verified. Optimizer is clear to launch.")
