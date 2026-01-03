from skills import SKILLS

def extract_skills(text):
    text = text.lower()
    return [skill for skill in SKILLS if skill in text]

resume_text = """
I am skilled in Python, Machine Learning, SQL and Git.
"""

jd_text = """
Looking for a Python developer with experience in FastAPI, Docker and AWS.
"""

resume_skills = extract_skills(resume_text)
jd_skills = extract_skills(jd_text)

matching = set(resume_skills) & set(jd_skills)
missing = set(jd_skills) - set(resume_skills)

print("✅ Matching Skills:", matching)
print("❌ Missing Skills:", missing)
