def scan_deviation(score):
    print(f"[Override] Drift score: {score}%")
    if score >= 40:
        print("⚠️ Full isolation triggered")
    elif score >= 25:
        print("🔐 Auth challenge issued")
    else:
        print("✅ Persona stable")

if __name__ == "__main__":
    scan_deviation(33)
