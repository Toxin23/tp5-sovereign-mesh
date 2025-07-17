import json, os

PATCH_QUEUE_PATH = 'backend/ai/patch_queue.json'

def is_ci_env():
    return os.getenv("CI") == "true"

def propose_fixes(findings):
    approved = []
    if not findings:
        print("✅ No fixes needed.")
        return False

    with open(PATCH_QUEUE_PATH, 'w') as f:
        json.dump(findings, f, indent=2)

    print("🛠️ Suggested patches saved to patch_queue.json")

    if is_ci_env():
        print("🔒 Running in CI — skipping interactive approval.")
        return False

    for item in findings:
        print(f"Suggestion: {item}")
        decision = input("Approve fix? [y/N]: ").strip().lower()
        if decision == 'y':
            approved.append(item)

    return bool(approved)
