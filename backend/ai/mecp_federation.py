import json
from collections import Counter

with open("frontend/data/mecp_votes.json") as f:
    votes = json.load(f)

verdicts = [v['verdict'] for v in votes]
consensus = Counter(verdicts).most_common(1)[0][0]

with open("frontend/data/diagnostic_log.json") as f:
    log = json.load(f)

log.append({
    "timestamp": votes[-1].get("timestamp", "N/A"),
    "message": f"🗳️ MECP federation result: {consensus}"
})

with open("frontend/data/diagnostic_log.json", "w") as f:
    json.dump(log, f, indent=2)
from trust_token_enforcer import validate_access

valid_votes = [v for v in votes if validate_access(v["token"], "vote-cast")]

print(f"🗳️ MECP Override Consensus: {consensus}")
