import json

with open("frontend/data/biometric_signals.json") as f:
    signals = json.load(f)

def validate_origin(signal):
    return signal.get("origin") in ["TP5_Node_1", "TP5_Node_2"]

valid_signals = [s for s in signals if validate_origin(s)]

print(f"✅ Valid signals: {len(valid_signals)} / {len(signals)}")
