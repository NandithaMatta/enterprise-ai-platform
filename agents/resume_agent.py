from langchain_ollama import ChatOllama
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
import json
import warnings
warnings.filterwarnings("ignore")

OLLAMA_MODEL = "llama3.2"

RESUME_EXTRACT_PROMPT = """
You are an expert HR assistant that extracts structured information from resumes.
Extract the following information from the resume below and return ONLY a valid JSON object.
Do not include any explanation or text outside the JSON.

Extract:
- name: full name
- email: email address
- phone: phone number
- location: city and state
- years_experience: total years of experience (number)
- current_role: most recent job title
- current_company: most recent company
- skills: list of technical skills
- education: highest degree and university
- summary: 2 sentence professional summary

Resume:
{resume_text}

Return ONLY this JSON format:
{{
    "name": "",
    "email": "",
    "phone": "",
    "location": "",
    "years_experience": 0,
    "current_role": "",
    "current_company": "",
    "skills": [],
    "education": "",
    "summary": ""
}}
"""

def extract_resume(resume_text: str) -> dict:
    llm = ChatOllama(model=OLLAMA_MODEL, temperature=0)
    prompt = PromptTemplate(
        template=RESUME_EXTRACT_PROMPT,
        input_variables=["resume_text"]
    )
    chain = prompt | llm | StrOutputParser()
    print("🤖 Resume Agent thinking...")
    result = chain.invoke({"resume_text": resume_text})
    try:
        result = result.strip()
        if "```json" in result:
            result = result.split("```json")[1].split("```")[0].strip()
        elif "```" in result:
            result = result.split("```")[1].split("```")[0].strip()
        parsed = json.loads(result)
        return parsed
    except json.JSONDecodeError:
        print("⚠️ Could not parse JSON, returning raw response")
        return {"raw_response": result}

if __name__ == "__main__":
    with open("data/sample_resume.txt", "r") as f:
        resume_text = f.read()
    print("📄 Processing resume...")
    result = extract_resume(resume_text)
    print("\n✅ Extracted Data:")
    print(json.dumps(result, indent=2))
