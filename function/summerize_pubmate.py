import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def summerize_text(text: str) -> str:
    prompt = f"Summerise the following medical abstract: \n\n{text}"
    response = client.chat.completions.create(
        model = "gpt-4",
        messages=[
            {"role": "system", "content": "You are a helpful medical summerizer" },
            {"role": "user", "content": prompt}
        ]
    )

    return response.choices[0].message.content.strip()

