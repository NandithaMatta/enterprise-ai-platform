import streamlit as st
import requests
import warnings
warnings.filterwarnings("ignore")

st.set_page_config(
    page_title="Enterprise AI Workflow Platform",
    page_icon="🤖",
    layout="wide"
)

st.title("🤖 Enterprise AI Workflow Automation Platform")
st.markdown("AI-powered recruiting intake — paste a resume and job description to get instant analysis.")
st.divider()

col1, col2 = st.columns(2)

with col1:
    st.subheader("📄 Resume")
    resume_text = st.text_area(
        "Paste resume here",
        height=300,
        placeholder="Paste candidate resume text here..."
    )

with col2:
    st.subheader("💼 Job Description")
    job_description = st.text_area(
        "Paste job description here",
        height=300,
        placeholder="Paste job description here..."
    )

st.divider()

if st.button("🚀 Run AI Workflow", type="primary", use_container_width=True):
    if not resume_text.strip() or not job_description.strip():
        st.error("Please paste both a resume and job description!")
    else:
        with st.spinner("⏳ Running AI workflow... this takes 30-60 seconds"):
            try:
                response = requests.post(
                    "http://localhost:8001/workflow/recruiting",
                    json={
                        "resume_text": resume_text,
                        "job_description": job_description
                    },
                    timeout=180
                )
                data = response.json()

                st.success("✅ Workflow Complete!")
                st.divider()

                # Metrics row
                col1, col2, col3 = st.columns(3)
                with col1:
                    st.metric("Candidate", data["candidate_name"])
                with col2:
                    st.metric("Match Score", f"{data['match_score']}/100")
                with col3:
                    st.metric("Match Level", data["match_level"])

                st.divider()

                col1, col2 = st.columns(2)
                with col1:
                    st.subheader("💡 Recommendation")
                    st.info(data["recommendation"])
                with col2:
                    st.subheader("👉 Next Steps")
                    st.success(data["next_steps"])

                st.divider()
                st.subheader("📋 Full Report")
                st.code(data["final_report"])

            except Exception as e:
                st.error(f"❌ Error: {str(e)}. Make sure the API is running on port 8001.")
