def load_skills(file_path="skills.txt"):
    with open(file_path, "r") as f:
        return [line.strip().lower() for line in f]

def extract_skills(text, skills_list):
    found = set()

    for skill in skills_list:
        if skill in text:
            found.add(skill)

    return list(found)
