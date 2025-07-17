import os, ast
from integrity_scanner import scan_codebase
from patch_agent import propose_fixes
from override_gateway import emit_override

def scan_codebase(path_root='backend'):
    findings = []
    for root, _, files in os.walk(path_root):
        for file in files:
            if file.endswith('.py'):
                full_path = os.path.join(root, file)
                try:
                    with open(full_path, 'r') as f:
                        tree = ast.parse(f.read(), filename=file)
                    for node in ast.walk(tree):
                        if isinstance(node, ast.Try):
                            findings.append(f"Try block found in {file} — validate fallback logic")
                        if isinstance(node, ast.Call) and getattr(node.func, 'id', '') == 'exec':
                           findings.append(f"Use of exec() detected in {file} — possible security risk")

                            findings.append(f"Exec usage in {file} — potential security risk")
                except Exception as e:
                    findings.append(f"{file} parsing error: {e}")
    return findings
