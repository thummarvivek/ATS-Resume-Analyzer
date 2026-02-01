import PyPDF2


def read_pdf(pdf_path):
    text = ""
    with open(pdf_path, "rb") as file:
        reader = PyPDF2.PdfReader(file)
        for page in reader.pages:
            extracted = page.extract_text()
            if extracted:
                text += extracted
    return text.lower()


def analyze_skill(resume_text):
    required_skills = ["python", "django", "sql", "api", "git", "react"]

    found_skills = [skill for skill in required_skills if skill in resume_text]
    missing_skills = [skill for skill in required_skills if skill not in resume_text]

    ats_score = int((len(found_skills) / len(required_skills)) * 100)

    return found_skills, missing_skills, ats_score


def suggestion(missing_skills):
    if not missing_skills:
        return "Great! Your resume is ATS friendly"
    return f"Add these skills to improve your ATS score: {', '.join(missing_skills)}"


# ---- MAIN EXECUTION ----
resume_text = read_pdf("vresume.pdf")
print(resume_text)
found, missing, score = analyze_skill(resume_text)

print("Skills Found :", found)
print("Skills Missing :", missing)
print("ATS Score :", score, "%")
print("Suggestion :", suggestion(missing))
