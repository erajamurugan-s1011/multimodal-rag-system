from sentence_transformers import SentenceTransformer
from PIL import Image

# load model once
model = SentenceTransformer("clip-ViT-B-32")


# ✅ TEXT EMBEDDING FUNCTION
def create_text_embedding(text):
    return model.encode(text)


# ✅ IMAGE EMBEDDING FUNCTION
def create_image_embedding(image_path):
    image = Image.open(image_path).convert("RGB")
    return model.encode(image)


# ✅ BACKWARD COMPATIBILITY (IMPORTANT FIX)
def create_embedding(text):
    return create_text_embedding(text)