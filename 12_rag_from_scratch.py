from sentence_transformers import SentenceTransformer
import faiss
import numpy as np

documents = [
    "Artificial Intelligence is the simulation of human intelligence.",
    "Machine learning is a subset of AI that learns from data.",
    "Deep learning uses neural networks for complex tasks.",
    "FastAPI is a modern web framework for building APIs.",
    "SQL is used for managing structured data."
]

def clean(text):
    return text.strip().lower()
    
documents = [clean(d) for d in documents]

def chunk_docs(docs):
    return docs  # already small (for now)

chunks = chunk_docs(documents)

model = SentenceTransformer("all-MiniLM-L6-v2")

embeddings = model.encode(chunks)

dim = embeddings.shape[1]

index = faiss.IndexFlatL2(dim)
index.add(np.array(embeddings))

def retrieve(query, k=2):
    q_vec = model.encode([query])
    distances, indices = index.search(np.array(q_vec), k)
    
    return [chunks[i] for i in indices[0]]
def generate_answer(query, retrieved_chunks):
    context = "\n".join(retrieved_chunks)

    prompt = f"""
Answer the question using the context below.

Context:
{context}

Question:
{query}
"""

    return prompt  # simulate (replace with LLM later)

while True:
    query = input("\nAsk a question (or 'exit'): ")

    if query == "exit":
        break

    results = retrieve(query)
    
    answer = generate_answer(query, results)

    print("\nRetrieved Context:")
    for r in results:
        print("-", r)

    print("\nGenerated Answer:")
    print(answer)
