import os
import re

EXPECTED_PATH = "backend/ai"
TARGET_FILE = "generate_orb.py"
MESH_SCRIPT = os.path.join(EXPECTED_PATH, "mesh_optimizer.py")

def search_repo(root="."):
    found = []
    for dirpath, _, filenames in os.walk(root):
        if TARGET_FILE in filenames:
            found.append(os.path.join(dirpath, TARGET_FILE))
    return found

def update_import(new_path):
    module_path = new_path.replace("/", ".").replace(".py", "")
    module_path = module_path.split("tp5-sovereign-mesh.")[-1]  # Strip repo root if needed

    try:
        with open(MESH_SCRIPT, "r") as f:
            content = f.read()
        new_content = re.sub(
            r"from\s+generate_orb\s+import",
            f"from {module_path} import",
            content
        )
        with open(MESH_SCRIPT, "w") as f:
            f.write(new_content)
        print(f"✅ Updated mesh_optimizer.py import to: from {module_path} import scan_exec_usage")
    except Exception as e:
        print(f"❌ Failed to update mesh_optimizer.py: {e}")

def verify_and_patch():
    expected_file = os.path.join(EXPECTED_PATH, TARGET_FILE)
    if os.path.isfile(expected_file):
        print(f"✅ Found in expected path: {expected_file}")
    else:
        print(f"❌ Missing: {expected_file}")
        print("🔍 Searching entire repo...")
        matches = search_repo()
        if matches:
            print("📁 Found fallback location(s):")
            for match in matches:
                print(f"• {match}")
            # Auto-patch import using first found instance
            update_import(matches[0])
        else:
            print("🚫 File not found anywhere in repo.")

if __name__ == "__main__":
    verify_and_patch()
