# app/token_budget.py

import tiktoken

enc = tiktoken.get_encoding("cl100k_base")

def fit_to_token_budget(chunks, max_tokens=800):
    selected = []
    total_tokens = 0

    for chunk in chunks:
        tokens = len(enc.encode(chunk))

        if total_tokens + tokens > max_tokens:
            break

        selected.append(chunk)
        total_tokens += tokens

    return selected