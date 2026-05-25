import faiss
import numpy as np
import os
import pickle

from embedding_generator import (
    create_text_embedding,
    create_image_embedding
)

from data_loader import (
    load_text_data
)

BASE_DIR = os.path.dirname(
    os.path.abspath(__file__)
)

TEXT_PATH = os.path.join(
    BASE_DIR,
    "data",
    "text"
)

IMAGE_PATH = os.path.join(
    BASE_DIR,
    "data",
    "images"
)


documents = load_text_data(
    "data/text"
)

embeddings = []
metadata = []


# Text embeddings
for doc in documents:

    vector = create_text_embedding(
        doc["content"]
    )

    embeddings.append(
        vector
    )

    metadata.append(
        {
            "type":"text",
            "file":doc["filename"],
            "content":doc["content"]
        }
    )


# Image embeddings
for file in os.listdir(
    IMAGE_PATH
):

    if file.lower().endswith(
        (".jpg",".jpeg",".png")
    ):

        path = os.path.join(
            IMAGE_PATH,
            file
        )

        vector = create_image_embedding(
            path
        )

        embeddings.append(
            vector
        )

        metadata.append(
            {
                "type":"image",
                "file":file
            }
        )


embeddings = np.array(
    embeddings
).astype(
    "float32"
)

dimension = embeddings.shape[1]

index = faiss.IndexFlatL2(
    dimension
)

index.add(
    embeddings
)


faiss.write_index(
    index,
    "multimodal.index"
)


with open(
    "metadata.pkl",
    "wb"
) as f:

    pickle.dump(
        metadata,
        f
    )


print(
    "Index created successfully"
)

print(
    "Total vectors:",
    index.ntotal
)