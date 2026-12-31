import json
from pathlib import Path
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from modules.skill_gap_analyzer import identify_skill_gap

def load_job_roles(path):
    with open(path, "r", encoding="utf-8") as file:
        roles = json.load(file)
    if not isinstance(roles, list):
        raise ValueError("job_roles.json must contain a JSON list.")
    return roles

def recommend_roles(candidate_skills, job_roles, top_n=5):
    if not job_roles:
        return []
    candidate_text = " ".join(candidate_skills) or "no skills identified"
    role_texts = [
        role.get("role", "") + " " + role.get("description", "") + " " + " ".join(role.get("skills", []))
        for role in job_roles
    ]
    documents = [candidate_text] + role_texts
    matrix = TfidfVectorizer(ngram_range=(1, 2), stop_words="english").fit_transform(documents)
    similarities = cosine_similarity(matrix[0:1], matrix[1:]).flatten()

    ranked = []
    for role, similarity in zip(job_roles, similarities):
        gap = identify_skill_gap(candidate_skills, role.get("skills", []))
        # Blend text similarity and transparent skill coverage.
        score = round((float(similarity) * 40) + (gap["match_percentage"] * 0.60), 1)
        ranked.append({
            "role": role["role"],
            "description": role.get("description", ""),
            "score": min(score, 100.0),
            "match_percentage": gap["match_percentage"],
            "matched_skills": gap["matched_skills"],
            "missing_skills": gap["missing_skills"],
            "required_skills": role.get("skills", [])
        })
    return sorted(ranked, key=lambda x: x["score"], reverse=True)[:top_n]
