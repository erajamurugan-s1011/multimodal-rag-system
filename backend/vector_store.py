import faiss
import numpy as np

from embedding_generator import create_embedding
from data_loader import load_text_data


documents = load_text_data("../data/text")

embeddings = []

for doc in documents:

    vector = create_embedding(
        doc["content"]
    )

    embeddings.append(vector)


embeddings = np.array(
    embeddings
).astype("float32")


dimension = embeddings.shape[1]

index = faiss.IndexFlatL2(
    dimension
)

index.add(
    embeddings
)

print(
    "Total vectors stored:",
    index.ntotal
)