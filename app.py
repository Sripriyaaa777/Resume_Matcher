import os
os.environ["TRANSFORMERS_NO_TF"] = "1"

from fastapi import FastAPI, UploadFile, File
from pypdf import PdfReader
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity
from skills import SKILL_WEIGHTS

app = FastAPI(
    title="Explainable Resume Matcher",
    description="AI-powered resume and job description matching system",
    version="1.0"
)

# -------- In-memory storage --------
stored_resume_text = ""

# -------- Utility Functions --------

def extract_skills(text):
    text = text.lower()
    return {skill for skill in SKILL_WEIGHTS if skill in text}

def weighted_skill_score(resume_skills, jd_skills):
    total_weight = sum(SKILL_WEIGHTS[skill] for skill in jd_skills)
    matched_weight = sum(SKILL_WEIGHTS[skill] for skill in resume_skills & jd_skills)
    return matched_weight / total_weight if total_weight else 0

def generate_explanation(matching, missing):
    explanation = []
    if matching:
        explanation.append(
            f"Strong alignment in {', '.join(sorted(matching))}."
        )
    if missing:
        explanation.append(
            f"Missing key skills such as {', '.join(sorted(missing))}."
        )
    return " ".join(explanation)

def improvement_suggestions(missing):
    return [
        f"Consider adding hands-on experience or projects involving {skill}."
        for skill in missing
    ]

# -------- Health Check --------

@app.get("/")
def health_check():
    return {"status": "OK"}

# -------- Upload Resume --------

@app.post("/upload_resume")
def upload_resume(file: UploadFile = File(...)):
    global stored_resume_text

    if file.content_type != "application/pdf":
        return {"error": "Only PDF files are supported"}

    reader = PdfReader(file.file)
    stored_resume_text = ""

    for page in reader.pages:
        text = page.extract_text()
        if text:
            stored_resume_text += text

    return {"message": "Resume uploaded successfully"}

# -------- Match API --------

@app.post("/match")
def match_resume(jd_text: str):
    if not stored_resume_text:
        return {"error": "Please upload a resume first"}

    # Skill Matching
    resume_skills = extract_skills(stored_resume_text)
    jd_skills = extract_skills(jd_text)

    matching_skills = resume_skills & jd_skills
    missing_skills = jd_skills - resume_skills

    skill_score = weighted_skill_score(resume_skills, jd_skills)

    # Semantic Similarity
    model = SentenceTransformer("all-MiniLM-L6-v2")
    semantic_score = float(
    cosine_similarity(
        model.encode([stored_resume_text]),
        model.encode([jd_text])
    )[0][0]
)


    final_score = float((0.6 * semantic_score) + (0.4 * skill_score))


    return {
        "final_score_percent": round(final_score * 100, 2),
        "semantic_similarity": round(semantic_score, 2),
        "weighted_skill_score": round(skill_score, 2),
        "matching_skills": list(matching_skills),
        "missing_skills": list(missing_skills),
        "explanation": generate_explanation(matching_skills, missing_skills),
        "resume_improvement_suggestions": improvement_suggestions(missing_skills)
    }
