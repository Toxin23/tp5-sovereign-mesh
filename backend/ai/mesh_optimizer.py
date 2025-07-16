import json

def suggest_optimizations(telemetry):
    pulse_avg = sum([m['pulse'] for m in telemetry]) / len(telemetry)
    tones = [m['tone'] for m in telemetry]

    if pulse_avg > 85 and 'anxious' in tones:
        return {"action": "reduce node load", "reason": "High pulse under stress"}

    return {"action": "system stable", "reason": "Pulse/tone normal"}

with open('frontend/data/biometric_signals.json') as f:
    data = json.load(f)

suggestion = suggest_optimizations(data)
print(f"🧠 Optimization Suggestion: {suggestion}")

from datetime import datetime

with open("frontend/data/diagnostic_log.json", "r") as f:
    logs = json.load(f)

logs.append({
    "timestamp": datetime.utcnow().isoformat(),
    "message": f"🧠 Optimization Suggestion: {suggestion}"
})

with open("frontend/data/diagnostic_log.json", "w") as f:
    json.dump(logs, f, indent=2)

try:
    with open("frontend/data/biometric_signals.json") as f:
        signals = json.load(f)
except FileNotFoundError:
    print("⚠️ No biometric signal file found — skipping optimizer logic.")
    exit(0)

import os

path = "frontend/data/diagnostic_log.json"
if not os.path.exists(path):
    print("⚠️ diagnostic_log.json not found — creating stub.")
    with open(path, "w") as f:
        json.dump([], f)

try:
    with open("frontend/data/diagnostic_log.json", "r") as f:
        logs = json.load(f)
except (json.JSONDecodeError, FileNotFoundError, ValueError):
    logs = []


with open("frontend/data/diagnostic_log.json", "r") as f:
    try:
        logs = json.load(f)
        assert isinstance(logs, list)
    except (json.JSONDecodeError, AssertionError):
        logs = []
import os

target = "backend/ai/mesh_optimizer.py"

with open(target, "r") as f:
    lines = f.readlines()

patched_lines = []
fallback_block = '''

try:
    with open("frontend/data/diagnostic_log.json", "r") as f:
        logs = json.load(f)
except (json.JSONDecodeError, FileNotFoundError, ValueError):
    logs = []

'''

for i, line in enumerate(lines):
    if 'logs = json.load(f)' in line:
        print(f"🔧 Patching line {i+1} in mesh_optimizer.py")
        patched_lines.append(fallback_block)
    else:
        patched_lines.append(line)

with open(target, "w") as f:
    f.writelines(patched_lines)

print("✅ mesh_optimizer.py auto-patched for startup safety.")


# Now load safely
try:
    with open("frontend/data/diagnostic_log.json", "r") as f:
        logs = json.load(f)
except (json.JSONDecodeError, FileNotFoundError, ValueError):
    logs = []


