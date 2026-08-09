import os
from sentence_transformers import SentenceTransformer
import faiss
import numpy as np

# Load embedding model
model = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")

documents = []
doc_names = []

# Read all markdown files
kb_path = "data/kb"

for file in os.listdir(kb_path):
    if file.endswith(".md"):
        with open(os.path.join(kb_path, file), "r", encoding="utf-8") as f:
            text = f.read()
            documents.append(text)
            doc_names.append(file)

# Create embeddings
embeddings = model.encode(documents)

# Build FAISS index
dimension = embeddings.shape[1]
index = faiss.IndexFlatL2(dimension)
index.add(np.array(embeddings))
def search(query, top_k=3):
    query_embedding = model.encode([query])

    distances, indices = index.search(
        np.array(query_embedding),
        top_k
    )

    results = []

    for idx in indices[0]:
        results.append({
            "document": doc_names[idx],
            "content": documents[idx]
        })

    return results