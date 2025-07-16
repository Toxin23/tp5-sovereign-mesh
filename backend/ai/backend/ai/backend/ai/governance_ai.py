import json

def calculate_verdict(events, telemetry):
    score = sum([e.get('score', 0) for e in events])
    max_pulse = max([m['pulse'] for m in telemetry])

    if score > 100 or max_pulse > 90:
        return "Override Required 🧨"
    elif score < 30:
        return "Stable Persona ✅"
    return "Monitor Drift ⚠️"

with open('frontend/data/override_events.json') as f1, open('frontend/data/biometric_signals.json') as f2:
    events = json.load(f1)
    telemetry = json.load(f2)

print(f"🧮 Governance Verdict: {calculate_verdict(events, telemetry)}")

from datetime import datetime

with open("frontend/data/diagnostic_log.json", "r") as f:
    logs = json.load(f)

logs.append({
    "timestamp": datetime.utcnow().isoformat(),
    "message": f"🧮 Governance Verdict: {calculate_verdict(events, telemetry)}"
})

with open("frontend/data/diagnostic_log.json", "w") as f:
    json.dump(logs, f, indent=2)

