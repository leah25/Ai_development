import re

from openai import OpenAI


client = OpenAI(
    base_url="http://localhost:11434/v1",
    api_key="ollama"
)


Model = "qwen3:4b"


def generate_answer(
    query,
    results
):

    context = "\n\n".join(
        result["text"]
        for result in results
    )

    prompt = f"""
Answer the user's question using
only the provided context.

Context:
{context}

Question:
{query}

Rules:

1. Use only the provided context.
2. Do not invent information.
3. If the answer is not present,
   say that the information is
   not available.
4. Give a clear and concise answer.
"""

    response = client.chat.completions.create(
        model=Model,
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    answer = (
        response
        .choices[0]
        .message
        .content
    )

    # qwen3 may include <think>...</think> before the answer
    return re.sub(
        r"<think>.*?</think>",
        "",
        answer,
        flags=re.DOTALL
    ).strip()

