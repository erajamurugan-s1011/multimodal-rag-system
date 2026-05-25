from fastapi import FastAPI, File, UploadFile
from fastapi.middleware.cors import CORSMiddleware
from rag_generator import generate_answer
import numpy as np
import shutil
import os

from retriever import search, image_search
from embedding_generator import create_image_embedding

app = FastAPI()

# =========================
# CORS
# =========================
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# =========================
# TEXT SEARCH
# =========================
@app.get("/search")
def search_api(query: str):

    results = search(query)

    answer = generate_answer(query, results)

    return {
        "query": query,
        "answer": answer,
        "results": results
    }

# =========================
# IMAGE SEARCH (UPLOAD)
# =========================
@app.post("/image-search")
def image_search_api(file: UploadFile = File(...)):

    temp_path = f"temp_{file.filename}"

    with open(temp_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    query_vector = create_image_embedding(temp_path)
    query_vector = np.array([query_vector]).astype("float32")

    results = image_search(query_vector)

    answer = generate_answer("image search", results)

    os.remove(temp_path)

    return {
        "answer": answer,
        "results": results
    }