import json

def check_violations(events):
    alerts = []
    for e in events:
        if e.get("score", 0) > 40.0:
            alerts.append(f"🚨 Drift Score Violation: {e['score']}%")
        if e.get("action") == "Vault Suspended":
            alerts.append("🔐 Vault protection triggered")
    return alerts

with open('frontend/data/override_events.json') as f:
    logs = json.load(f)

for alert in check_violations(logs):
    from datetime import datetime

with open("frontend/data/diagnostic_log.json", "r") as f:
    history = json.load(f)

for alert in violations:
    history.append({
        "timestamp": datetime.utcnow().isoformat(),
        "message": alert
    })

with open("frontend/data/diagnostic_log.json", "w") as f:
    json.dump(history, f, indent=2)

    with open("backend/config/trust_token.json") as f:
    tokens = json.load(f)

if "telemetry-read" not in tokens["TP5_Operator"]["scopes"]:
    print("❌ Access denied: telemetry-read not granted")

    print(alert)
