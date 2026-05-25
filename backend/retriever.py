import faiss
import numpy as np
import os

from embedding_generator import create_text_embedding, create_image_embedding
from data_loader import load_text_data

# =========================
# LOAD TEXT DATA
# =========================
documents = load_text_data("data/text")

# =========================
# BUILD TEXT EMBEDDINGS
# =========================
text_embeddings = []

for doc in documents:
    vec = create_text_embedding(doc["content"])
    text_embeddings.append(vec)

text_embeddings = np.array(text_embeddings).astype("float32")

text_index = faiss.IndexFlatL2(text_embeddings.shape[1])
text_index.add(text_embeddings)

# =========================
# LOAD IMAGE DATA
# =========================
image_folder = "data/images"

image_files = os.listdir(image_folder)

image_embeddings = []
image_metadata = []

for img in image_files:
    path = os.path.join(image_folder, img)

    vec = create_image_embedding(path)

    image_embeddings.append(vec)
    image_metadata.append({
        "file": img,
        "path": path
    })

image_embeddings = np.array(image_embeddings).astype("float32")

image_index = faiss.IndexFlatL2(image_embeddings.shape[1])
image_index.add(image_embeddings)


# =========================
# HYBRID RERANK (TEXT)
# =========================
def rerank(results, query):

    query_words = set(query.lower().split())

    for r in results:
        content = r.get("content", "").lower()

        overlap = len(query_words.intersection(set(content.split())))

        # small boost for stability
        r["score"] = overlap + 1

    return sorted(results, key=lambda x: x["score"], reverse=True)


# =========================
# TEXT SEARCH (MAIN RAG RETRIEVAL)
# =========================
def search(query, k=3):

    query_vec = create_text_embedding(query)
    query_vec = np.array([query_vec]).astype("float32")

    distances, indices = text_index.search(query_vec, k)

    results = []

    for i in indices[0]:
        if i < 0:
            continue

        results.append({
            "type": "text",
            "file": documents[i]["filename"],
            "content": documents[i]["content"],
            "distance": float(distances[0][list(indices[0]).index(i)])
        })

    results = rerank(results, query)

    return results


# =========================
# IMAGE SEARCH (CLIP VECTOR SEARCH)
# =========================
def image_search(query_vector, k=3):

    distances, indices = image_index.search(query_vector, k)

    results = []

    for i in indices[0]:
        if i < 0:
            continue

        results.append({
            "type": "image",
            "file": image_metadata[i]["file"],
            "path": image_metadata[i]["path"],
            "distance": float(distances[0][list(indices[0]).index(i)])
        })

    return results


# =========================
# TEST RUN
# =========================
if __name__ == "__main__":

    q = "running shoes"

    res = search(q)

    print("\nSEARCH RESULTS:\n")

    for r in res:
        print(r["file"])
        print(r["content"])
        print("score:", r["score"])
        print()