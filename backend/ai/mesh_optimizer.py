import json
import os
from datetime import datetime
from integrity_scanner import scan_codebase
from patch_agent import propose_fixes
from override_gateway import emit_override

TELEMETRY_PATH = 'frontend/data/biometric_signals.json'
DIAG_LOG_PATH = 'frontend/data/diagnostic_log.json'

def patch_path(path, default_content=None):
    """Create or patch the given path with default content if missing or corrupted."""
    if not os.path.exists(os.path.dirname(path)):
        os.makedirs(os.path.dirname(path), exist_ok=True)
    if not os.path.exists(path):
        print(f"⚠️ {path} not found — creating stub.")
        with open(path, "w") as f:
            json.dump(default_content if default_content is not None else [], f)
        return default_content if default_content is not None else []
    # Try loading, patch if corrupted
    try:
        with open(path, "r") as f:
            content = json.load(f)
        return content
    except (json.JSONDecodeError, AssertionError, ValueError):
        print(f"⚠️ {path} corrupted — resetting.")
        with open(path, "w") as f:
            json.dump(default_content if default_content is not None else [], f)
        return default_content if default_content is not None else []

def suggest_optimizations(telemetry):
    if not telemetry:
        return {"action": "no data", "reason": "No telemetry provided"}
    pulse_avg = sum([m.get('pulse', 0) for m in telemetry]) / max(len(telemetry), 1)
    tones = [m.get('tone', '') for m in telemetry]
    if pulse_avg > 85 and 'anxious' in tones:
        return {"action": "reduce node load", "reason": "High pulse under stress"}
    return {"action": "system stable", "reason": "Pulse/tone normal"}

if __name__ == "__main__":
    # Patch or load telemetry data
    telemetry = patch_path(TELEMETRY_PATH, default_content=[])
    if not telemetry:
        print("⚠️ No biometric signal data found — skipping optimizer logic.")
        exit(0)

    # Suggest optimization
    suggestion = suggest_optimizations(telemetry)
    print(f"🧠 Optimization Suggestion: {suggestion}")

    # Patch or load diagnostic log
    logs = patch_path(DIAG_LOG_PATH, default_content=[])

    # Append suggestion to diagnostic log
    logs.append({
        from datetime import datetime, timezone
"timestamp": datetime.now(timezone.utc).isoformat()
,
        "message": f"🧠 Optimization Suggestion: {suggestion}"
    })

    # Attempt to save log, with robust error handling
    try:
        with open(DIAG_LOG_PATH, "w") as f:
            json.dump(logs, f, indent=2)
    except Exception as e:
        print(f"❌ Failed to write diagnostic log: {e}")

# 🔍 Run integrity scanner and propose fixes
findings = scan_codebase()
approved = propose_fixes(findings)

# 🚨 Emit override if stress condition detected
if suggestion.get("action") == "reduce node load":
    emit_override(suggestion["reason"])

if approved:
    print("🛠️ Approved patch fixes applied.")
else:
    print("🔒 No patches applied — awaiting override or quorum.")

