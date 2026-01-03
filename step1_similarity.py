import os
os.environ["TRANSFORMERS_NO_TF"] = "1"


from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity

# Load pre-trained model
model = SentenceTransformer('all-MiniLM-L6-v2')

# Sample Resume and Job Description text
resume_text = """
I am a Computer Science student skilled in Python, Machine Learning,
Data Analysis, and basic backend development using FastAPI.
"""

job_description_text = """
Looking for a Python developer with experience in Machine Learning,
REST APIs, and data processing.
"""

# Convert text to embeddings
resume_embedding = model.encode([resume_text])
jd_embedding = model.encode([job_description_text])

# Compute similarity
similarity_score = cosine_similarity(resume_embedding, jd_embedding)

print("Resume-JD Match Score:", similarity_score[0][0])
