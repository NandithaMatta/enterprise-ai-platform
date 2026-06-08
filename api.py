from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), 'agents'))
sys.path.append(os.path.join(os.path.dirname(__file__), 'workflows'))
from recruiting import run_recruiting_workflow
import uvicorn
import warnings
warnings.filterwarnings("ignore")

# ── App Setup ────────────────────────────────────────────
app = FastAPI(
    title="Enterprise AI Workflow Automation Platform",
    description="AI-powered recruiting intake and document processing workflows",
    version="1.0.0"
)

# ── Request/Response Models ───────────────────────────────
class RecruitingRequest(BaseModel):
    resume_text: str
    job_description: str

class RecruitingResponse(BaseModel):
    status: str
    candidate_name: str
    match_score: int
    match_level: str
    recommendation: str
    next_steps: str
    final_report: str

# ── Routes ────────────────────────────────────────────────
@app.get("/")
def root():
    return {"message": "Enterprise AI Workflow Platform is running 🤖"}

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/workflow/recruiting", response_model=RecruitingResponse)
def run_recruiting(request: RecruitingRequest):
    if not request.resume_text.strip():
        raise HTTPException(status_code=400, detail="Resume text cannot be empty")
    if not request.job_description.strip():
        raise HTTPException(status_code=400, detail="Job description cannot be empty")

    result = run_recruiting_workflow(request.resume_text, request.job_description)

    resume_data = result.get("resume_data", {})
    match_analysis = result.get("match_analysis", {})

    return RecruitingResponse(
        status=result.get("status", "completed"),
        candidate_name=resume_data.get("name", "N/A"),
        match_score=match_analysis.get("match_score", 0),
        match_level=match_analysis.get("match_level", "N/A"),
        recommendation=match_analysis.get("recommendation", "N/A"),
        next_steps=match_analysis.get("next_steps", "N/A"),
        final_report=result.get("final_report", "")
    )

if __name__ == "__main__":
    uvicorn.run("api:app", host="0.0.0.0", port=8001, reload=True)
