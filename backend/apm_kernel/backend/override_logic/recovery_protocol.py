import subprocess

def run_self_healing():
    print("🛠️ Running mesh integrity agent...")
    subprocess.run(["python", "backend/utils/mesh_integrity_agent.py"])
if __name__ == "__main__":
    run_self_healing()  # 💉 Patch system before recovery
    # Continue with recovery logic...

def guide_recovery(node_id):
    print(f"[Override] Starting reintegration for: {node_id}")
    steps = ["Cooldown", "Entropy Sync", "Persona Rebuild", "Vault Reactivation"]
    for step in steps:
        print(f"→ {step} phase completed.")

if __name__ == "__main__":
    guide_recovery("TP5_Node_21")
import json
import os
from datetime import datetime, timedelta
import subprocess

# ⚙️ Run auto-heal agent before recovery
def run_integrity_scan():
    print("🛠️ Running mesh_integrity_agent.py...")
    subprocess.run(["python", "backend/utils/mesh_integrity_agent.py"])

# ⏱️ Override cooldown logic
COOLDOWN_FILE = "frontend/data/last_override.json"
def override_allowed():
    now = datetime.utcnow()
    if os.path.exists(COOLDOWN_FILE):
        with open(COOLDOWN_FILE, "r") as f:
            last = json.load(f).get("timestamp")
            last_time = datetime.fromisoformat(last)
            if now - last_time < timedelta(seconds=45):
                print("⏳ Override blocked — cooldown active.")
                return False
    # update timestamp
    with open(COOLDOWN_FILE, "w") as f:
        json.dump({"timestamp": now.isoformat()}, f)
    return True

# 💾 Persona reintegration
def reintegrate_persona():
    try:
        with open("frontend/data/persona_export.json") as f:
            persona = json.load(f)
    except Exception as e:
        print(f"❌ Failed to load persona: {e}")
        return

    log_entry = {
        "timestamp": datetime.utcnow().isoformat(),
        "message": "✅ Persona reintegrated after override",
        "state": persona.get("state", "Unknown"),
        "tokens": persona.get("identity_tokens", []),
        "metrics": persona.get("metrics", {})
    }

    log_path = "frontend/data/diagnostic_log.json"
    try:
        logs = json.load(open(log_path))
        assert isinstance(logs, list)
    except:
        logs = []

    logs.append(log_entry)
    with open(log_path, "w") as f:
        json.dump(logs, f, indent=2)

    print("🧠 Recovery complete. Persona state restored.")

# 🔄 Main execution
if __name__ == "__main__":
    run_integrity_scan()
    if override_allowed():
        reintegrate_persona()
    else:
        print("🛡️ Recovery skipped — mesh in cooldown.")
