from langchain_ollama import ChatOllama
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
import json
import warnings
warnings.filterwarnings("ignore")

OLLAMA_MODEL = "llama3.2"

MATCH_PROMPT = """
You are an expert HR recruiter that evaluates how well a candidate matches a job description.
Analyze the resume data and job description below and return ONLY a valid JSON object.

Resume Data:
{resume_data}

Job Description:
{job_description}

Return ONLY this JSON format:
{{
    "match_score": 0,
    "match_level": "",
    "matching_skills": [],
    "missing_skills": [],
    "strengths": [],
    "gaps": [],
    "recommendation": "",
    "next_steps": ""
}}

Rules:
- match_score: number from 0-100
- match_level: one of "Strong Match", "Good Match", "Partial Match", "Weak Match"
- matching_skills: skills candidate has that job requires
- missing_skills: skills job requires that candidate lacks
- strengths: top 3 reasons candidate is good fit
- gaps: top 3 gaps or concerns
- recommendation: one sentence hiring recommendation
- next_steps: suggested next step (phone screen, technical interview, reject, etc)
"""

def match_candidate(resume_data: dict, job_description: str) -> dict:
    """Score how well a resume matches a job description."""
    
    llm = ChatOllama(model=OLLAMA_MODEL, temperature=0)
    
    prompt = PromptTemplate(
        template=MATCH_PROMPT,
        input_variables=["resume_data", "job_description"]
    )
    
    chain = prompt | llm | StrOutputParser()
    
    print("🤖 Document Agent analyzing match...")
    result = chain.invoke({
        "resume_data": json.dumps(resume_data, indent=2),
        "job_description": job_description
    })
    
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
    # Load sample data
    with open("../data/sample_resume.txt", "r") as f:
        resume_text = f.read()
    with open("../data/sample_job.txt", "r") as f:
        job_description = f.read()

    # First extract resume data
    from resume_agent import extract_resume
    resume_data = extract_resume(resume_text)

    # Then match against job
    print("\n📊 Matching candidate to job...")
    result = match_candidate(resume_data, job_description)
    print("\n✅ Match Analysis:")
    print(json.dumps(result, indent=2))
