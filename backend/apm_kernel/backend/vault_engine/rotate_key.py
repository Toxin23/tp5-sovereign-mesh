import sys

def rotate_key(node_id):
    print(f"[Vault] Rotating key for node: {node_id}")
    return True

if __name__ == "__main__":
    rotate_key(sys.argv[1])
