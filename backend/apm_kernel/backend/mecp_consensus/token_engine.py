def mint_tokens(weight_index):
    tokens = int(weight_index * 10)
    verdict = "Stable Drift"
    print(f"[Tokens] Minted: {tokens} (Weight Index: {weight_index})")
    print(f"[MECP] Verdict Logged: {verdict}")
    return tokens

if __name__ == "__main__":
    mint_tokens(1.13)

