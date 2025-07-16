import json

def validate_access(token_id, required_scope):
    with open("backend/config/trust_token.json") as f:
        tokens = json.load(f)

    token = tokens.get(token_id, {})
    scopes = token.get("scopes", [])

    if required_scope in scopes:
        return True
    return False

# Example usage:
if not validate_access("TP5_Operator", "optimizer-call"):
    print("❌ Access Denied: Missing 'optimizer-call' scope")
else:
    print("✅ Access Granted")

