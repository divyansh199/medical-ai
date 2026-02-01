import re

def extractor_symptoms(text: str) -> list[str]:
    symptoms = re.findall(rf"\b(headache|fever|nausea|fatigue|pain)\b", text.lower())
    return list(set(symptoms))

text = "i am having back pain and having fever too"


symptoms = extractor_symptoms(text)
print(symptoms)