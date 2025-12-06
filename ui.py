import streamlit as st
import requests
import json
import os

# Configuration
# If running in Docker, use the container name "backend"; otherwise use localhost
API_URL = os.getenv("API_URL", "http://127.0.0.1:8000/match")

# Page Setup
st.set_page_config(page_title="AI Resume Matcher", page_icon="🤖")

st.title("🤖 AI Resume Matcher")
st.markdown("Paste your resume below to find the best matching jobs.")

# Input Section
col1, col2 = st.columns(2)
with col1:
    resume_text = st.text_area("Paste Resume Text Here:", height=300)
with col2:
    top_k = st.slider("How many matches?", min_value=1, max_value=10, value=5)

# Button to Trigger Search
if st.button("Find Matching Jobs", type="primary"):
    if not resume_text:
        st.warning("Please paste your resume text first.")
    else:
        with st.spinner("Analyzing semantics and matching jobs..."):
            try:
                # Send the resume to our FastAPI Backend
                payload = {"resume_text": resume_text, "top_k": top_k}
                response = requests.post(API_URL, json=payload)

                if response.status_code == 200:
                    results = response.json()
                    st.success(f"Found {len(results)} matches!")

                    # Display Results
                    for job in results:
                        with st.expander(f"{job['title']} (Score: {job['score']:.4f})"):
                            st.write(job['description_snippet'])
                else:
                    st.error(f"Error: {response.status_code} - {response.text}")

            except requests.exceptions.ConnectionError:
                st.error("Could not connect to the Backend API. Is it running?")