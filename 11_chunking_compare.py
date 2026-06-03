text = """
Artificial Intelligence (AI) is transforming industries.
Machine learning is a subset of AI.
Deep learning models are widely used in computer vision.
AI is also used in natural language processing.
"""

def fixed_chunks(text, size=50):
    chunks = []
    for i in range(0, len(text), size):
        chunks.append(text[i:i+size])
    return chunks

def recursive_chunks(text):
    paragraphs = text.split("\n")
    chunks = []

    for p in paragraphs:
        if len(p) > 100:
            sentences = p.split(".")
            chunks.extend(sentences)
        else:
            chunks.append(p)

    return [c.strip() for c in chunks if c.strip()]

def overlap_chunks(text, size=50, overlap=10):
    chunks = []
    start = 0

    while start < len(text):
        end = start + size
        chunks.append(text[start:end])
        start = end - overlap

    return chunks
print("Fixed Chunks:")
print(fixed_chunks(text))

print("\nRecursive Chunks:")
print(recursive_chunks(text))

print("\nOverlap Chunks:")
print(overlap_chunks(text))