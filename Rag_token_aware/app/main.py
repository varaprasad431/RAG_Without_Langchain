from app.loader import load_documents
from app.cleaner import clean_documents
from app.chunker import chunk_text
from app.embedder import embed, model
from app.retriever import retrieve
from app.prompt import build_prompt
import faiss
import numpy as np

# Step 1: Load
docs = load_documents("data/docs.txt")

# Step 2: Clean
docs = clean_documents(docs)

# Step 3: Chunk
chunks = []
for d in docs:
    chunks.extend(chunk_text(d))

# Step 4: Embed
embeddings = embed(chunks)

# Step 5: Index
dim = embeddings.shape[1]
index = faiss.IndexFlatL2(dim)
index.add(np.array(embeddings))

# CLI
while True:
    query = input("\nAsk (or exit): ")

    if query == "exit":
        break

    results = retrieve(query, model, index, chunks)

    from app.token_budget import fit_to_token_budget
    final_chunks = fit_to_token_budget(results)

    prompt = build_prompt(query, final_chunks)

    print("\n--- Context ---")
    for i, c in enumerate(final_chunks):
        print(f"[{i}] {c}")

    print("\n--- Prompt ---")
    print(prompt)