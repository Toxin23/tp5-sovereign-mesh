import ast, os

SOURCE = "backend/ai/mesh_optimizer.py"
EXCLUDED = {"frontend", "tp5", "orb"}

def extract_imports(path):
    with open(path, "r") as f:
        tree = ast.parse(f.read())
    imports = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                imports.add(alias.name)
        elif isinstance(node, ast.ImportFrom):
            imports.add(node.module)
    return sorted(imports)

if not os.path.exists("requirements.txt"):
    print("🛠️ No requirements.txt found — generating from mesh_optimizer.py")
    packages = extract_imports(SOURCE)
    safe_packages = [p for p in packages if p.split('.')[0] not in EXCLUDED]
    with open("requirements.txt", "w") as f:
        for pkg in safe_packages:
            f.write(f"{pkg}\n")
else:
    print("✅ requirements.txt already exists — skipping generation")
