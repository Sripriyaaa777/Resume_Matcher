import os
os.environ["TRANSFORMERS_NO_TF"] = "1"

from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity
from skills import SKILL_WEIGHTS

# ---------------- Utility Functions ----------------

def extract_skills(text):
    text = text.lower()
    return {skill for skill in SKILL_WEIGHTS if skill in text}

def weighted_skill_score(resume_skills, jd_skills):
    total_weight = sum(SKILL_WEIGHTS[skill] for skill in jd_skills)
    matched_weight = sum(SKILL_WEIGHTS[skill] for skill in resume_skills & jd_skills)

    if total_weight == 0:
        return 0

    return matched_weight / total_weight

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
    suggestions = []
    for skill in missing:
        suggestions.append(
            f"Consider adding hands-on experience or projects involving {skill}."
        )
    return suggestions

# ---------------- Input Text ----------------

resume_text = """
I am a Computer Science student skilled in Python, Machine Learning,
SQL, Git and basic backend development using FastAPI.
"""

jd_text = """
Looking for a Python developer with experience in Machine Learning,
FastAPI, Docker, and AWS.
"""

# ---------------- Skill Extraction ----------------

resume_skills = extract_skills(resume_text)
jd_skills = extract_skills(jd_text)

matching_skills = resume_skills & jd_skills
missing_skills = jd_skills - resume_skills

skill_score = weighted_skill_score(resume_skills, jd_skills)

# ---------------- Semantic Similarity ----------------

model = SentenceTransformer("all-MiniLM-L6-v2")
semantic_score = cosine_similarity(
    model.encode([resume_text]),
    model.encode([jd_text])
)[0][0]

# ---------------- Final Weighted Score ----------------

FINAL_SCORE = (0.6 * semantic_score) + (0.4 * skill_score)

# ---------------- Output ----------------

print("\n📊 EXPLAINABLE MATCH REPORT")
print("-" * 35)
print(f"Semantic Similarity Score : {semantic_score:.2f}")
print(f"Weighted Skill Score     : {skill_score:.2f}")
print(f"Final Match Score        : {FINAL_SCORE * 100:.2f}%\n")

print("✅ Matching Skills :", matching_skills)
print("❌ Missing Skills  :", missing_skills)

print("\n🧠 Explanation:")
print(generate_explanation(matching_skills, missing_skills))

print("\n📌 Resume Improvement Suggestions:")
for tip in improvement_suggestions(missing_skills):
    print(f"- {tip}")
