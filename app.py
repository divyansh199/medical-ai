from fastapi import FastAPI
from pydantic import BaseModel
from function.symptom_extractor import extractor_symptoms
from function.diagonsis_symptoms import get_diagnosis
from function.pubmed_article import fetch_pubmed_articles_with_metadata
from function.summerize_pubmate import summerize_text

app = FastAPI()

class SymptomImput(BaseModel):
    description: str

@app.post("/diagnosis")
def diagnosis(data: SymptomImput):
    symptom = extractor_symptoms(data.description)
    diagnosis_result = get_diagnosis(symptom)
    pubmed_article = fetch_pubmed_articles_with_metadata(" ".join(symptom))
    summary = summerize_text(pubmed_article[:3000])

    return {
        "symptom": symptom,
        "diagnosis": diagnosis_result,
        "pubmad_summary": summary
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("app:app", host="0.0.0.0", port=8080, reload=True)