from frontend.data.diagnostic_log import load_diagnostics

diagnostics = load_diagnostics()

try:
    from generate_orb import scan_exec_usage
except ModuleNotFoundError:
    print("⚠️ Module generate_orb not found — attempting auto-fix...")
    import subprocess
    subprocess.run(["python", "scripts/verify_module_location.py"])
    from generate_orb import scan_exec_usage  # Retry import

from patch_agent import propose_fixes
from generate_orb import scan_exec_usage
from frontend.data.diagnostic_log import load_diagnostics

print("🧠 Optimization Suggestion: {'action': 'system stable', 'reason': 'Pulse/tone normal'}")

# Check diagnostics
diagnostics = load_diagnostics()

# Scan for risky patterns
findings = scan_exec_usage('backend/ai/generate_orb.py')
if not findings:
    print("✅ No risky patterns found.")

# Apply fixes
approved = propose_fixes(findings)

if approved:
    print("✅ Fixes approved. Proceeding.")
else:
    print("⏸ No fixes applied. See patch_queue.json.")
