from langgraph.graph import StateGraph, END
from langchain_ollama import ChatOllama
from typing import TypedDict
import json
import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'agents'))
from resume_agent import extract_resume
from document_agent import match_candidate
import warnings
warnings.filterwarnings("ignore")

# ── State Definition ─────────────────────────────────────
class RecruitingState(TypedDict):
    resume_text: str
    job_description: str
    resume_data: dict
    match_analysis: dict
    final_report: str
    status: str

# ── Node Functions ───────────────────────────────────────
def extract_resume_node(state: RecruitingState) -> RecruitingState:
    """Node 1: Extract structured data from resume."""
    print("\n📄 Step 1: Extracting resume data...")
    resume_data = extract_resume(state["resume_text"])
    return {**state, "resume_data": resume_data, "status": "resume_extracted"}

def match_candidate_node(state: RecruitingState) -> RecruitingState:
    """Node 2: Match candidate against job description."""
    print("\n📊 Step 2: Analyzing candidate match...")
    match_analysis = match_candidate(state["resume_data"], state["job_description"])
    return {**state, "match_analysis": match_analysis, "status": "match_analyzed"}

def generate_report_node(state: RecruitingState) -> RecruitingState:
    """Node 3: Generate final recruiting report."""
    print("\n📝 Step 3: Generating final report...")
    
    resume = state["resume_data"]
    match = state["match_analysis"]
    
    report = f"""
╔══════════════════════════════════════════════════════════╗
║           RECRUITING INTAKE REPORT                       ║
╚══════════════════════════════════════════════════════════╝

CANDIDATE: {resume.get('name', 'N/A')}
EMAIL: {resume.get('email', 'N/A')}
PHONE: {resume.get('phone', 'N/A')}
LOCATION: {resume.get('location', 'N/A')}
CURRENT ROLE: {resume.get('current_role', 'N/A')} at {resume.get('current_company', 'N/A')}
EXPERIENCE: {resume.get('years_experience', 'N/A')} years
EDUCATION: {resume.get('education', 'N/A')}

──────────────────────────────────────────────────────────
MATCH ANALYSIS
──────────────────────────────────────────────────────────
SCORE: {match.get('match_score', 'N/A')}/100
LEVEL: {match.get('match_level', 'N/A')}

MATCHING SKILLS: {', '.join(match.get('matching_skills', []))}
MISSING SKILLS: {', '.join(match.get('missing_skills', [])) or 'None'}

STRENGTHS:
{chr(10).join(['  ✅ ' + s for s in match.get('strengths', [])])}

GAPS:
{chr(10).join(['  ⚠️  ' + g for g in match.get('gaps', [])])}

──────────────────────────────────────────────────────────
RECOMMENDATION
──────────────────────────────────────────────────────────
{match.get('recommendation', 'N/A')}

NEXT STEPS: {match.get('next_steps', 'N/A')}
══════════════════════════════════════════════════════════
"""
    return {**state, "final_report": report, "status": "completed"}

# ── Build LangGraph ──────────────────────────────────────
def build_recruiting_workflow():
    workflow = StateGraph(RecruitingState)
    
    # Add nodes
    workflow.add_node("extract_resume", extract_resume_node)
    workflow.add_node("match_candidate", match_candidate_node)
    workflow.add_node("generate_report", generate_report_node)
    
    # Add edges (flow)
    workflow.set_entry_point("extract_resume")
    workflow.add_edge("extract_resume", "match_candidate")
    workflow.add_edge("match_candidate", "generate_report")
    workflow.add_edge("generate_report", END)
    
    return workflow.compile()

def run_recruiting_workflow(resume_text: str, job_description: str) -> dict:
    """Run the full recruiting workflow."""
    app = build_recruiting_workflow()
    
    initial_state = RecruitingState(
        resume_text=resume_text,
        job_description=job_description,
        resume_data={},
        match_analysis={},
        final_report="",
        status="started"
    )
    
    result = app.invoke(initial_state)
    return result

if __name__ == "__main__":
    with open("../data/sample_resume.txt", "r") as f:
        resume_text = f.read()
    with open("../data/sample_job.txt", "r") as f:
        job_description = f.read()
    
    print("🚀 Starting Recruiting Workflow...")
    result = run_recruiting_workflow(resume_text, job_description)
    print(result["final_report"])
