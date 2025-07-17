import ast

def scan_exec_usage(file_path):
    with open(file_path, 'r') as f:
        tree = ast.parse(f.read(), filename=file_path)

    findings = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Call):
            func_name = getattr(node.func, 'id', '')
            if func_name == 'exec':
                findings.append(f"Use of exec() detected in {file_path} — deprecated pattern")
    return findings

