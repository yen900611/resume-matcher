import pandas as pd
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity

def run_semantic_search():
    # 1. Load Data
    print("Loading jobs...")
    df = pd.read_csv("jobs.csv")

    # Fill any empty descriptions to avoid errors
    df['description'] = df['description'].fillna("")

    # 2. Load the Pre-trained Model
    # 'all-MiniLM-L6-v2' is a very fast and accurate model for this use case
    print("Loading AI Model (this may take a moment)...")
    model = SentenceTransformer('all-MiniLM-L6-v2')

    # 3. Create Embeddings for Job Descriptions
    # This converts text into a [384] dimensional vector
    print("Encoding job descriptions (Vectorizing)...")
    job_embeddings = model.encode(df['description'].tolist())

    # 4. Define a Mock Resume (The Query)
    # You can change this text to test different skills!
    user_resume = """
    I am a Python Software Engineer with experience in FastAPI and Machine Learning.
    I have worked with Docker and deployed applications to the cloud.
    Looking for a backend development role.
    """

    print("\nProcessing User Resume...")
    resume_embedding = model.encode([user_resume])

    # 5. Calculate Similarity
    # Compare the resume vector against ALL job vectors at once
    print("Calculating Similarity...")
    similarities = cosine_similarity(resume_embedding, job_embeddings)

    # 6. Get Top 5 Matches
    # 'similarities[0]' contains the scores for the first (and only) resume
    top_k_indices = similarities[0].argsort()[-5:][::-1]  # Get top 5 indices, sorted desc

    print("\n" + "=" * 50)
    print("TOP 5 MATCHED JOBS")
    print("=" * 50)

    for i in top_k_indices:
        score = similarities[0][i]
        job_title = df.iloc[i]['title']
        print(f"[Score: {score:.4f}] - {job_title}")


if __name__ == "__main__":
    run_semantic_search()