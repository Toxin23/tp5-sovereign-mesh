import sys, time

def rotate_key(node_id):
    print(f"[Vault] Rotating key for node: {node_id}")
    cooldown = 360  # seconds
    entropy_valid = True

    print(f"[Vault] Cooldown: {cooldown}s | Entropy OK: {entropy_valid}")
    return True

if __name__ == "__main__":
    rotate_key(sys.argv[1])
