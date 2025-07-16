def start_quorum(node_count):
    print(f"[Arbitration] Quorum started with {node_count} nodes.")
    weights = [1.2, 1.0, 0.85, 1.3, 0.9]
    verdict = "Benign Drift"
    consensus_score = sum(weights[:node_count]) / node_count
    print(f"[Verdict] {verdict} | Weighted Consensus: {consensus_score:.2f}")

if __name__ == "__main__":
    start_quorum(5)
