import numpy as np
import faiss
import pickle
from embedding_generator import create_text_embedding

index = faiss.read_index("multimodal.index")

with open("metadata.pkl", "rb") as f:
    metadata = pickle.load(f)

def search(query, k=5):

    vector = create_text_embedding(query)
    vector = np.array([vector]).astype("float32")

    distances, indices = index.search(vector, k)

    results = []
    for i, score in zip(indices[0], distances[0]):
        results.append({
            "data": metadata[i],
            "score": float(score)
        })

    # sort by best match
    results.sort(key=lambda x: x["score"])

    return results