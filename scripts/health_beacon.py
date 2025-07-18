import os, ast

layers = ["backend/ai/mesh_optimizer.py", "scripts/generate_requirements_from_optimizer.py", "integrity_scanner.py"]

def check_health(path):
    try:
        with open(path, "r") as f:
            ast.parse(f.read())
        return "✅"
    except Exception as e:
        return f"❌ {type(e).__name__}: {e}"

for layer in layers:
    status = check_health(layer)
    print(f"{status} {layer}")
