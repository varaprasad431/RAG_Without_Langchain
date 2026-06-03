# Auto-generated file
def build_prompt(query, chunks):
    context = "\n".join([f"[Chunk {i}] {c}" for i, c in enumerate(chunks)])

    return f"""
Answer ONLY from the context below.

Context:
{context}

Question:
{query}

Return:
- Answer
- Cite chunk IDs used
"""