from sentence_transformers import SentenceTransformer

print("Downloading model to local folder...")
model = SentenceTransformer('all-MiniLM-L6-v2')

# This saves the model files (pytorch_model.bin, etc.) to a folder named 'model_data'
model.save('./model_data')
print("✅ Model saved to ./model_data")