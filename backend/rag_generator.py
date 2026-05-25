from transformers import pipeline

# lightweight local LLM (NO COST)
generator = pipeline(
    "text-generation",
    model="distilgpt2"
)

def generate_answer(query, results):

    context = "\n".join(
        [r.get("content", r.get("file", "")) for r in results]
    )

    prompt = f"""
You are a product recommendation assistant.

User Query: {query}

Retrieved Context:
{context}

Give a short, clear, and helpful recommendation.
"""

    output = generator(
        prompt,
        max_new_tokens=120,
        do_sample=True,
        temperature=0.7
    )

    return output[0]["generated_text"]