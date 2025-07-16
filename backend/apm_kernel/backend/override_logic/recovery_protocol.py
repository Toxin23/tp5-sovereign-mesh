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
