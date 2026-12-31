from modules.skill_extractor import extract_skills
from modules.skill_gap_analyzer import identify_skill_gap
from modules.career_recommender import recommend_roles

def test_extract_skills():
    skills = extract_skills("I use Python, Flask, SQL and scikit-learn.")
    assert "Python" in skills
    assert "Flask" in skills
    assert "SQL" in skills
    assert "Scikit-learn" in skills

def test_skill_gap():
    result = identify_skill_gap(["Python", "SQL"], ["Python", "SQL", "Flask"])
    assert result["matched_skills"] == ["Python", "SQL"]
    assert result["missing_skills"] == ["Flask"]
    assert result["match_percentage"] == 66.7

def test_recommend_roles():
    roles = [{"role": "Python Developer", "description": "Python backend", "skills": ["Python", "Flask", "SQL"]}]
    result = recommend_roles(["Python", "Flask"], roles)
    assert result[0]["role"] == "Python Developer"
    assert result[0]["match_percentage"] == 66.7
