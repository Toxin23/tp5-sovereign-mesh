import json
import random

def rotate_keys(tokens):
    rotated = [f"{t}-{random.randint(100,999)}" for t in tokens]
    return rotated

# Load persona tokens
with open("frontend/data/persona_export.json") as f:
    persona = json.load(f)

new_keys = rotate_keys(persona["identity_tokens"])

with open("frontend/data/vault_keys.json", "w") as f:
    json.dump(new_keys, f, indent=2)

print("🔐 Vault keys rotated.")
