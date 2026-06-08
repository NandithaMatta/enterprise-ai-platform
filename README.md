# 🤖 Enterprise AI Workflow Automation Platform

An AI-powered workflow automation platform that uses LangGraph agents to automate recruiting intake, resume analysis, and candidate matching.

## 🧠 Architecture
Resume + Job Description
↓
[LangGraph Node 1] Resume Agent → Extract structured data
↓
[LangGraph Node 2] Document Agent → Match & score candidate
↓
[LangGraph Node 3] Report Generator → Full recruiting report
↓
FastAPI Backend + Streamlit Dashboard

## ✨ Features

- **LangGraph workflow** — stateful multi-node AI pipeline
- **Resume Agent** — extracts structured data from any resume
- **Document Agent** — scores candidate match against job description
- **Full report** — strengths, gaps, recommendation, next steps
- **FastAPI backend** — REST API with auto-generated docs
- **Streamlit dashboard** — paste resume + JD, get instant analysis
- **100% local & free** — runs entirely on your machine

## 🛠️ Tech Stack

| Layer | Tool | Purpose |
|---|---|---|
| Agent Framework | LangGraph | Stateful multi-node workflow |
| LLM | Ollama + LLaMA 3.2 | AI reasoning (swap for GPT-4o in prod) |
| Backend | FastAPI | REST API |
| Frontend | Streamlit | Dashboard UI |

## 🚀 Getting Started

### Prerequisites
- Python 3.10+
- [Ollama](https://ollama.com) installed and running

### Installation

```bash
git clone https://github.com/NandithaMatta/enterprise-ai-platform.git
cd enterprise-ai-platform
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
ollama pull llama3.2
```

### Run the project

```bash
# Terminal 1 — Start API
python3 api.py

# Terminal 2 — Start UI
streamlit run app.py
```

Open `http://localhost:8502` and paste a resume + job description!

## 📁 Project Structure
enterprise-ai-platform/
├── data/
│   ├── sample_resume.txt
│   └── sample_job.txt
├── agents/
│   ├── resume_agent.py       # Extracts structured data from resumes
│   └── document_agent.py     # Scores candidate against job description
├── workflows/
│   └── recruiting.py         # LangGraph multi-node workflow
├── api.py                    # FastAPI backend
├── app.py                    # Streamlit dashboard
├── requirements.txt
└── README.md

## 🏗️ Production Notes

- **LLM**: Swap `ChatOllama` → `ChatOpenAI` (one line change)
- **Orchestration**: LangGraph is production-ready, used by enterprise teams
- **Deployment**: Dockerize and deploy on Azure Functions or AWS Lambda
