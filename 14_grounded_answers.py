documents = [
    {"id": 1, "text": "AI is the simulation of human intelligence.", "source": "doc1"},
    {"id": 2, "text": "Machine learning is a subset of AI.", "source": "doc1"},
    {"id": 3, "text": "Deep learning uses neural networks.", "source": "doc2"},
    {"id": 4, "text": "FastAPI is used for building APIs.", "source": "doc3"},
]

#prepare chunks and metadata

texts = [d["text"] for d in documents]

#embed

from sentence_transformers import SentenceTransformer
import faiss
import numpy as np

model = SentenceTransformer("all-MiniLM-L6-v2")
embeddings = model.encode(texts)

index = faiss.IndexFlatL2(embeddings.shape[1])
index.add(np.array(embeddings))

#retrive with metadata

def retrieve(query, k=5):
    q_vec = model.encode([query])
    distances, indices = index.search(np.array(q_vec), k)

    results = []
    for i in indices[0]:
        results.append(documents[i])

    return results
# generate answer with grounded context

def generate_answer(query, retrieved_docs):
    context = "\n".join([doc["text"] for doc in retrieved_docs])

    answer = f"""
Answer the question ONLY using the context below.

Context:
{context}

Question:
{query}

Answer:
"""

    return answer

# show citation in answer
def show_results(query):
    results = retrieve(query)

    answer = generate_answer(query, results)

    print("\nAnswer:\n", answer)

    print("\nCitations:")
    for r in results:
        print(f"- [Chunk {r['id']}] ({r['source']}): {r['text']}")
# run

while True:
    query = input("\nAsk: ")

    if query == "exit":
        break

    show_results(query)