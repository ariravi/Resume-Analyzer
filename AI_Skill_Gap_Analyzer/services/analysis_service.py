from modules.resume_parser import extract_text_from_pdf
from modules.skill_extractor import extract_skills
from modules.career_recommender import load_job_roles, recommend_roles
from modules.learning_recommender import recommend_learning

def analyze_resume(pdf_path, job_roles_path):
    resume_text = extract_text_from_pdf(pdf_path)
    skills = extract_skills(resume_text)
    if not skills:
        raise ValueError("No supported technical skills were detected in the resume.")
    roles = load_job_roles(job_roles_path)
    top_roles = recommend_roles(skills, roles)
    best_role = top_roles[0] if top_roles else None
    gaps = best_role["missing_skills"] if best_role else []
    return {
        "extracted_skills": skills,
        "top_roles": top_roles,
        "skill_gaps": gaps,
        "learning_recommendations": recommend_learning(gaps),
        "resume_text_length": len(resume_text)
    }
