from openai import OpenAI
from dotenv import load_dotenv
import os


load_dotenv()
# client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

endpoint = "https://models.github.ai/inference"
model = "openai/gpt-4.1"
token= os.getenv("GITHUB_TOKEN_MODELS")
print("token", os.getenv("GITHUB_TOKEN_MODELS"))
client = OpenAI(
    base_url=endpoint,
    api_key=os.getenv("GITHUB_TOKEN_MODELS"),
)

def generate_question(resume_text, history=[]):
    prompt = f"""
        Based on this resume:
        {resume_text}

        Based on the following resume, generate ONE technical interview question.

        Rules:
        - Return ONLY the question
        - Do NOT add explanation
        - Do NOT add prefixes like "Interview Question"
        - Do NOT add formatting
        Avoid repeating previous questions: {history}
        """
    response = client.chat.completions.create(
        model=model,
        messages= [{"role": "user", "content": prompt}]
    )

    return response.choices[0].message.content