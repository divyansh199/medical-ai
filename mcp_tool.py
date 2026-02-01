from mcp.server.fastmcp import FastMCP
from function.symptom_extractor import extractor_symptoms
from function.diagonsis_symptoms import get_diagnosis
from function.pubmed_article import fetch_pubmed_articles_with_metadata
from function.summerize_pubmate import summerize_text

mcp = FastMCP("clinisight-AI")


@mcp.tool()
async def clinisight_ai(symptom_text):
     symptom = extractor_symptoms(symptom_text)
     diagnosis_result = get_diagnosis(symptom)
     pubmad_article = fetch_pubmed_articles_with_metadata(" ".join(symptom))
     summary = summerize_text(pubmad_article[:3000])

     return {  
        "symptom": symptom,
        "diagnosis": diagnosis_result,
        "pubmad_summary": summary
     }

if __name__ == "__main__":
     mcp.run(transport = "stdio")