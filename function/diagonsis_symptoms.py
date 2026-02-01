import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def get_diagnosis(symptoms: list[str]) -> str:
    prompt = f"Patients has symptoms: {', '.join(symptoms)}. Suggest possible medical diagnoses. suggest me some possible cure for same"
    response = client.chat.completions.create(
        model = "gpt-4",
        messages=[
            {"role": "system", "content": "You are a helpful medical assistant." },
            {"role": "user", "content": prompt}
        ]
    )

    return response.choices[0].message.content.strip()

output = get_diagnosis(["fever", "pain"])

