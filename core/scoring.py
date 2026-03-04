def compute_skill_match_score(job_description, user_skills):
    job_description = job_description.lower()
    matched = 0

    for skill in user_skills:
        if skill.lower() in job_description:
            matched += 1

    if len(user_skills) == 0:
        return 0

    score = (matched / len(user_skills)) * 100
    return round(score, 2)


def generate_match_explanation(job_description, user_skills):
    matched_skills = []

    for skill in user_skills:
        if skill.lower() in job_description.lower():
            matched_skills.append(skill)

    if not matched_skills:
        return "Low alignment with provided skills."

    return "Matched skills: " + ", ".join(matched_skills)