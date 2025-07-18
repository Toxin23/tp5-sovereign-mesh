import ast

def check_health(path):
    try:
        with open(path, "r") as f:
            ast.parse(f.read())
        return "✅"
    except Exception as e:
        return f"❌ {type(e).__name__}: {e}"
