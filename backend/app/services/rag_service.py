import os

from groq import Groq
from dotenv import load_dotenv

from app.services.search_service import search_documents

load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)


def generate_answer(question: str):

    # Retrieve relevant chunks
    results = search_documents(question)

    if not results:
        return "I could not find any relevant information in the uploaded documents."

    context = "\n\n".join(
        [item["chunk"] for item in results]
    )

    prompt = f"""
You are an Industrial AI Engineer assistant.

Answer ONLY from the provided context.

If the answer is not present, reply:
"I don't have enough information in the uploaded documents."

Context:
{context}

Question:
{question}
"""

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {
                "role": "system",
                "content": "You answer industrial engineering questions."
            },
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0.2
    )

    return response.choices[0].message.content