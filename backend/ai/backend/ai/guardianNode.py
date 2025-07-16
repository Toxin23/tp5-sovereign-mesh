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
    print(alert)
