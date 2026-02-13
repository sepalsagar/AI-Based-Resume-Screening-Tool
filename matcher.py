from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

SKILLS = [
    "python", "java", "c++", "sql", "mysql", "postgresql", "mongodb",
    "machine learning", "data science", "deep learning", "nlp",
    "flask", "django", "fastapi", "html", "css", "javascript",
    "react", "node", "git", "docker", "aws", "pandas", "numpy"
]


def extract_skills(text):
    return {skill for skill in SKILLS if skill in text}


def keyword_match_score(resume_text, job_text):
    resume_skills = extract_skills(resume_text)
    job_skills = extract_skills(job_text)

    if not job_skills:
        return 0.0, [], []

    matched_skills = sorted(resume_skills.intersection(job_skills))
    missing_skills = sorted(job_skills.difference(resume_skills))
    score = (len(matched_skills) / len(job_skills)) * 100
    return round(score, 2), matched_skills, missing_skills


def semantic_similarity_score(resume_text, job_text):
    if not resume_text.strip() or not job_text.strip():
        return 0.0

    vectorizer = TfidfVectorizer(stop_words="english", ngram_range=(1, 2))
    tfidf_matrix = vectorizer.fit_transform([resume_text, job_text])
    score = cosine_similarity(tfidf_matrix[0:1], tfidf_matrix[1:2])[0][0] * 100
    return round(float(score), 2)


def calculate_match(resume_text, job_text):
    keyword_score, matched_skills, missing_skills = keyword_match_score(
        resume_text, job_text
    )
    similarity_score = semantic_similarity_score(resume_text, job_text)

    # Weighted blend to capture explicit skill match + semantic JD alignment.
    final_score = (0.6 * keyword_score) + (0.4 * similarity_score)

    return {
        "final_score": round(float(final_score), 2),
        "keyword_score": round(float(keyword_score), 2),
        "similarity_score": round(float(similarity_score), 2),
        "matched_skills": matched_skills,
        "missing_skills": missing_skills,
    }
