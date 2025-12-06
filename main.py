from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List
import pandas as pd
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity
import contextlib

# Global variables to hold our model and data
# This prevents reloading them on every request
ml_models = {}


@contextlib.asynccontextmanager
async def lifespan(app: FastAPI):
    # --- STARTUP LOGIC ---
    print("Loading AI Model and Data... (This may take a moment)")

    # 1. Load Data
    try:
        df = pd.read_csv("jobs.csv")
        df['description'] = df['description'].fillna("")
        ml_models["data"] = df
    except FileNotFoundError:
        print("Error: jobs.csv not found. Did you run Day 1 script?")

    # 2. Load Model
    # We load this into memory once so the API is fast
    # Load from the local folder we just created
    ml_models["model"] = SentenceTransformer('./model_data')

    # 3. Pre-compute Job Embeddings
    # This is the "heavy lifting". We do it once at startup.
    print("Pre-computing job embeddings...")
    ml_models["embeddings"] = ml_models["model"].encode(
        ml_models["data"]['description'].tolist()
    )

    print("System ready!")
    yield
    # --- SHUTDOWN LOGIC ---
    ml_models.clear()


# Initialize FastAPI with the lifespan logic
app = FastAPI(lifespan=lifespan)


# Define the Input Schema (What the frontend sends us)
class ResumeRequest(BaseModel):
    resume_text: str
    top_k: int = 5


# Define the Output Schema (What we send back)
class JobResult(BaseModel):
    title: str
    score: float
    description_snippet: str


@app.post("/match", response_model=List[JobResult])
async def match_jobs(request: ResumeRequest):
    """
    Takes a resume text, converts it to a vector, 
    and finds the best matching jobs.
    """
    if "model" not in ml_models:
        raise HTTPException(status_code=500, detail="Model not loaded")

    # 1. Embed the user's resume
    resume_vector = ml_models["model"].encode([request.resume_text])

    # 2. Calculate Similarity against pre-computed job embeddings
    similarities = cosine_similarity(resume_vector, ml_models["embeddings"])

    # 3. Sort and get Top-K indices
    top_indices = similarities[0].argsort()[-request.top_k:][::-1]

    # 4. Format the results
    results = []
    df = ml_models["data"]

    for idx in top_indices:
        results.append({
            "title": str(df.iloc[idx]['title']),
            "score": float(similarities[0][idx]),
            # Return first 200 chars of description as a preview
            "description_snippet": str(df.iloc[idx]['description'])[:200] + "..."
        })

    return results


@app.get("/")
async def health_check():
    return {"status": "ok", "message": "Resume Matcher API is running"}