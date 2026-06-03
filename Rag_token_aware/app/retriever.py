# Auto-generated file
import numpy as np

def retrieve(query, model, index, chunks, k=3):
    q_vec = model.encode([query])
    distances, indices = index.search(np.array(q_vec), k)

    return [chunks[i] for i in indices[0]]