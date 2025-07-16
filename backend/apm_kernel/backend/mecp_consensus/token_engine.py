def mint_tokens(weight_index):
    tokens = int(weight_index * 10)
    print(f"[Tokens] Minted: {tokens} (Weight Index: {weight_index})")
    return tokens

if __name__ == "__main__":
    mint_tokens(1.13)
