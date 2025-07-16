import json

def suggest_optimizations(telemetry):
    pulse_avg = sum([m['pulse'] for m in telemetry]) / len(telemetry)
    tones = [m['tone'] for m in telemetry]

    if pulse_avg > 85 and 'anxious' in tones:
        return {"action": "reduce node load", "reason": "High pulse under stress"}

    return {"action": "system stable", "reason": "Pulse/tone normal"}

with open('frontend/data/biometric_signals.json') as f:
    data = json.load(f)

suggestion = suggest_optimizations(data)
print(f"🧠 Optimization Suggestion: {suggestion}")
