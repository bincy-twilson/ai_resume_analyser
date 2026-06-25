def calculate_resume_score(skills, confidence):

    skill_score = min(len(skills) * 5, 50)

    domain_score = confidence * 0.5

    final_score = skill_score + domain_score

    return min(round(final_score), 100)