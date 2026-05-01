def calculate_match(candidate_skills, job_skills):
    candidate_set = set(candidate_skills)
    job_set = set(job_skills)

    matched = candidate_set & job_set
    missing = job_set - candidate_set

    score = (len(matched) / len(job_set)) * 100 if job_set else 0

    return {
        "score": round(score, 2),
        "matched": list(matched),
        "missing": list(missing)
    }
