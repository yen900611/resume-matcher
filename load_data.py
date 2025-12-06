from datasets import load_dataset
import pandas as pd


def load_and_save_data():
    print("Downloading dataset from Hugging Face...")
    # Loading a specific job description dataset
    # We use a small 'slice' to keep things fast for the MVP
    dataset = load_dataset("jacob-hugging-face/job-descriptions", split="train[:1000]")

    # Convert to Pandas DataFrame for easier manipulation
    df = pd.DataFrame(dataset)

    # Inspect the columns to understand what we have
    print("\nDataset Columns:", df.columns)
    print("-" * 30)
    print("First Job Sample:\n")
    print(f"Title: {df.iloc[0]['position_title']}")
    print(f"Description: {df.iloc[0]['job_description'][:200]}...")  # Show first 200 chars

    # Save to a CSV for our App to read later
    # We only need the title and the description for matching
    df_clean = df[['position_title', 'job_description']].rename(
        columns={'position_title': 'title', 'job_description': 'description'}
    )

    df_clean.to_csv("jobs.csv", index=False)
    print("\n✅ Success! Saved 1000 jobs to 'jobs.csv'")


if __name__ == "__main__":
    load_and_save_data()