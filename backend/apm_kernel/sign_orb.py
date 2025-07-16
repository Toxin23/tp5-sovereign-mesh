import json
import hmac
import hashlib

SECRET_KEY = "tp5_super_secret_key"

with open("frontend/data/orb_manifest.json") as f:
    orb = json.load(f)

message = json.dumps(orb, sort_keys=True).encode()
signature = hmac.new(SECRET_KEY.encode(), message, hashlib.sha256).hexdigest()

orb["signature"] = signature

with open("frontend/data/orb_manifest.json", "w") as f:
    json.dump(orb, f, indent=2)

print("🔐 Orb signed with HMAC.")
