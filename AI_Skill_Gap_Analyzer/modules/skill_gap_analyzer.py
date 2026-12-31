def identify_skill_gap(candidate_skills, required_skills):
    candidate = {s.casefold() for s in candidate_skills}
    required = list(dict.fromkeys(required_skills))
    matched = [s for s in required if s.casefold() in candidate]
    missing = [s for s in required if s.casefold() not in candidate]
    score = round((len(matched) / len(required)) * 100, 1) if required else 0.0
    return {
        "matched_skills": matched,
        "missing_skills": missing,
        "match_percentage": score
    }
