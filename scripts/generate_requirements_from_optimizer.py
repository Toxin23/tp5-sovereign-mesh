import ast, os

SOURCE = "backend/ai/mesh_optimizer.py"
TARGET = "requirements.txt"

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

if not os.path.exists(TARGET):
    print("🛠️ No requirements.txt found — generating from mesh_optimizer.py")
    packages = extract_imports(SOURCE)
    with open(TARGET, "w") as f:
        for pkg in packages:
            f.write(f"{pkg}\n")
else:
    print("✅ requirements.txt already exists — skipping generation")
