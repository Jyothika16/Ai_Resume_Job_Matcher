import re
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Predefined skill list (simple & clean)
SKILLS = [
    "html", "css",
    "javascript", "js",
    "react", "reactjs",
    "angular", "vue",
    "python", "java",
    "git", "github",
    "sql", "mysql",
    "bootstrap", "responsive"
]


def extract_skills(text):
    text = text.lower()
    found = set()

    for skill in SKILLS:
        if re.search(r"\b" + re.escape(skill) + r"\b", text):
            found.add(skill)

    return found

def match_resume_job(resume_text, job_text):
    # Extract skills
    resume_skills = extract_skills(resume_text)
    job_skills = extract_skills(job_text)

    matched_skills = sorted(resume_skills & job_skills)
    missing_skills = sorted(job_skills - resume_skills)

    # Similarity score
    vectorizer = TfidfVectorizer(stop_words="english")
    vectors = vectorizer.fit_transform([resume_text, job_text])
    similarity = cosine_similarity(vectors[0:1], vectors[1:2])[0][0]

    score = round(similarity * 100, 2)

    return score, matched_skills, missing_skills

