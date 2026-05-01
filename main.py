import json
from resume_parser import extract_text
from skill_extractor import load_skills, extract_skills
from matcher import calculate_match
from db import init_db, insert_candidate

def load_jobs():
    with open("sample_jobs.json") as f:
        return json.load(f)

def find_best_match(candidate_skills, jobs):
    results = []

    for job in jobs:
        result = calculate_match(candidate_skills, job["skills"])
        results.append((job["role"], result))

    results.sort(key=lambda x: x[1]["score"], reverse=True)
    return results

def main():
    print("==== AI Resume Analyzer ====")

    name = input("Enter your name: ")
    resume_path = input("Enter resume file path (PDF): ")

    init_db()

    text = extract_text(resume_path)

    skills_list = load_skills()
    candidate_skills = extract_skills(text, skills_list)

    print("\nExtracted Skills:", candidate_skills)

    insert_candidate(name, candidate_skills)

    jobs = load_jobs()
    matches = find_best_match(candidate_skills, jobs)

    print("\n=== Job Matches ===")
    for role, result in matches:
        print(f"\nRole: {role}")
        print(f"Match Score: {result['score']}%")
        print(f"Matched Skills: {result['matched']}")
        print(f"Missing Skills: {result['missing']}")

if __name__ == "__main__":
    main()
