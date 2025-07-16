import json

with open("frontend/data/mecp_votes.json") as f:
    votes = json.load(f)

weights = {
    "Stable Persona": 1,
    "Benign Drift": 2,
    "Override Required": 3
}

weighted_score = sum(weights[v['verdict']] for v in votes)
majority = weighted_score / len(votes)

with open("frontend/data/diagnostic_log.json", "r") as f:
    log = json.load(f)

log.append({
    "timestamp": votes[-1].get("timestamp", "N/A"),
    "message": f"⚖️ MECP weighted arbitration score: {majority:.2f}"
})

with open("frontend/data/diagnostic_log.json", "w") as f:
    json.dump(log, f, indent=2)
verdicts = [v.get('verdict', 'Unknown') for v in votes if 'verdict' in v]

print(f"⚖️ Arbitration score: {majority:.2f}")
