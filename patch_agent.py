import json

PATCH_QUEUE_PATH = 'backend/ai/patch_queue.json'

def propose_fixes(findings):
    approved = []
    if not findings:
        print("✅ No patch suggestions needed.")
        return False

    with open(PATCH_QUEUE_PATH, 'w') as f:
        json.dump(findings, f, indent=2)

    print("🛠️ Suggested patches written to patch_queue.json")
    import os

import os

for item in findings:
    print(f"Suggestion: {item}")
    # Auto-approve in CI, prompt locally
    if os.getenv("GITHUB_ACTIONS") == "true":
        decision = "y"
    else:
        decision = input("Approve fix? [y/N]: ").strip().lower()
    if decision == 'y':
        approved.append(item)

    return bool(approved)
