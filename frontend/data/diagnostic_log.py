import json
import os

LOG_PATH = "frontend/data/diagnostic_log.json"

def load_diagnostics():
    try:
        with open(LOG_PATH, 'r') as f:
            return json.load(f)
    except (json.JSONDecodeError, FileNotFoundError):
        print("🧹 Resetting corrupted diagnostic log.")
        diagnostics = {}
        with open(LOG_PATH, 'w') as f:
            json.dump(diagnostics, f)
        return diagnostics
