from groq import Groq
import os

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def generate_answer(question, contexts):
    context_text = "\n\n".join(contexts)

    prompt = f"""
Answer the question based on the context.

Context:
{context_text} 

Question:
{question}
"""

    completion = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {"role": "user", "content": prompt}
        ],
    )

    return completion.choices[0].message.content