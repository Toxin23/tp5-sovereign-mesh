# Initializes Adaptive Persona Memory (APM)
def init_apm(threshold=25):
    print(f"[APM] Initializing with persona threshold: {threshold}")
    return {
        "persona_id": "CivicOptimizer",
        "consistency_score": 100,
        "history": []
    }

if __name__ == "__main__":
    apm = init_apm()
