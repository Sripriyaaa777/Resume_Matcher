from pypdf import PdfReader
from skills import SKILLS

def extract_text_from_pdf(pdf_path):
    reader = PdfReader(pdf_path)
    text = ""
    for page in reader.pages:
        extracted = page.extract_text()
        if extracted:
            text += extracted.lower()
    return text

def extract_skills(text):
    found_skills = []
    for skill in SKILLS:
        if skill in text:
            found_skills.append(skill)
    return found_skills

if __name__ == "__main__":
    resume_text = extract_text_from_pdf("sample_resume.pdf")

    resume_skills = extract_skills(resume_text)

    print("✅ Skills found in Resume:")
    print(resume_skills)
