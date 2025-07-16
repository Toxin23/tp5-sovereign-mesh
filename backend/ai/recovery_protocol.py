import json
import os
import subprocess
from datetime import datetime, timedelta

# 🛠️ Launch the integrity patch before recovery
def run_integrity_scan():
    print("🔧 Running mesh_integrity_agent.py for pre-recovery healing...")
    subprocess.run(["python", "backend/utils/mesh_integrity_agent.py"])

# ⏳ Enforce cooldown between override cycles
COOLDOWN_FILE = "frontend/data/last_override.json"
def override_allowed():
    now = datetime.utcnow()

    if os.path.exists(COOLDOWN_FILE):
        try:
            with open(COOLDOWN_FILE, "r") as f:
                last = json.load(f).get("timestamp")
                last_time = datetime.fromisoformat(last)
                if now - last_time < timedelta(seconds=45):
                    print("🕒 Cooldown active — override denied.")
                    return False
        except:
            print("⚠️ Error reading cooldown file. Proceeding with recovery.")

    # Update cooldown
    with open(COOLDOWN_FILE, "w") as f:
        json.dump({"timestamp": now.isoformat()}, f)
    return True

# 🧬 Reintegration logic for persona state
def reintegrate_persona():
    try:
        with open("frontend/data/persona_export.json", "r") as f:
            persona = json.load(f)
    except Exception as e:
        print(f"❌ Failed to load persona: {e}")
        return

    log_entry = {
        "timestamp": datetime.utcnow().isoformat(),
        "message": "✅ Persona reintegrated after override recovery",
        "state": persona.get("state", "Unknown"),
        "metrics": persona.get("metrics", {}),
        "tokens": persona.get("identity_tokens", [])
    }

    # Append to diagnostic log
    log_path = "frontend/data/diagnostic_log.json"
    try:
        with open(log_path, "r") as f:
            logs = json.load(f)
            assert isinstance(logs, list)
    except:
        logs = []

    logs.append(log_entry)

    with open(log_path, "w") as f:
        json.dump(logs, f, indent=2)

    print("🧠 Recovery complete — persona state restored and logged.")

# 🚀 Main entry point
if __name__ == "__main__":
    run_integrity_scan()

    if override_allowed():
        reintegrate_persona()
    else:
        print("🛡️ Override skipped — cooldown still active.")
