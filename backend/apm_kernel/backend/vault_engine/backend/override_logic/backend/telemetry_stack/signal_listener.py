import time

def listen():
    print("[Telemetry] Syncing biometric feeds...")
    time.sleep(1)
    metrics = {
        "pulse": 72,
        "gaze": "stable",
        "voice_tone": "neutral"
    }
    print(f"[Signal] {metrics}")
    if metrics["pulse"] > 100:
        print("⚠️ Elevated pulse detected → Deviation check triggered.")

if __name__ == "__main__":
    listen()
