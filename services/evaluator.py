from openai import OpenAI
import os

# client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
endpoint = "https://models.github.ai/inference"
model = "openai/gpt-4.1"
token= os.getenv("GITHUB_TOKEN_MODELS")

client = OpenAI(
    base_url=endpoint,
    api_key=os.getenv("GITHUB_TOKEN_MODELS"),
)

def evaluate_answer(question, answer):
    prompt = f"""
             Question: {question}
             Answer: {answer}
             
             Evaluate the answer based on:
             - correctness
             - clarity
             - depth
             - Strengths
             - Weaknesses

             Give
             1. Score (out of 10)
             2. Feedback
             """
    response = client.chat.completions.create(
        model=model,
        messages=[{"role": "user", "content": prompt}]
    )

    return response.choices[0].message.content