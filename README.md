# 🤖 AI Resume Matcher

A containerized full-stack application that uses NLP (Sentence Transformers) to semantically match resumes with job descriptions.

## 🚀 Features
* **Semantic Search:** Uses `all-MiniLM-L6-v2` to understand context, not just keywords.
* **Microservices Architecture:** Separated Frontend (Streamlit) and Backend (FastAPI).
* **Containerized:** Fully Dockerized with `docker-compose` for one-click deployment.
* **Performance:** Pre-computed vector embeddings for low-latency matching.

## 🛠️ Tech Stack
* **ML:** Python, Sentence-Transformers, Scikit-Learn, Pandas
* **Backend:** FastAPI, Uvicorn
* **Frontend:** Streamlit
* **DevOps:** Docker, Docker Compose

## 🏗️ Architecture
[User] -> [Streamlit Frontend] -> (HTTP JSON) -> [FastAPI Backend] -> [Vector Model]

## ⚡ How to Run
1. **Clone the repo:**
   ```bash
   git clone [https://github.com/YOUR_USERNAME/resume-matcher.git](https://github.com/YOUR_USERNAME/resume-matcher.git)
   cd resume-matcher