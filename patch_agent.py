import json, os

PATCH_QUEUE_PATH = 'backend/ai/patch_queue.json'

def is_ci_env():
    return os.getenv("CI") == "true"

def classify_suggestion(text):
    lowered = text.lower()
    if any(word in lowered for word in ["add ", "implement", "introduce", "create new"]):
        return "requires_approval"
    if any(word in lowered for word in ["remove ", "delete", "deprecate", "disable"]):
        return "requires_approval"
    return "auto_approve"

def propose_fixes(findings):
    auto_approved = []
    needs_approval = []

    if not findings:
        print("✅ No fixes needed.")
        return False

    with open(PATCH_QUEUE_PATH, 'w') as f:
        json.dump(findings, f, indent=2)
    print("🛠️ Suggested patches saved to patch_queue.json")

    if is_ci_env():
        print("🔒 CI detected — skipping interactive approval.")
        for item in findings:
            if classify_suggestion(item) == "auto_approve":
                auto_approved.append(item)
        return bool(auto_approved)

    for item in findings:
        category = classify_suggestion(item)
        print(f"Suggestion: {item}")
        if category == "auto_approve":
            auto_approved.append(item)
            print("✅ Auto-approved: low-level adjustment.")
        else:
            try:
                decision = input("Requires approval for major change. Approve? [y/N]: ").strip().lower()
            except EOFError:
                print("⚠️ Shell non-interactive — skipping prompt.")
                decision = 'n'
            if decision == 'y':
                needs_approval.append(item)

    return bool(auto_approved or needs_approval)

    return bool(auto_approved or needs_approval)

