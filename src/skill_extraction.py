
import re

SKILL_DICTIONARY = {
    "programming": [
        "python", "c++", "java", "javascript", "sql"
    ],
    "machine_learning": [
        "machine learning", "scikit-learn",
        "tensorflow", "pytorch", "deep learning",
        "random forest", "logistic regression"
    ],
    "data_science": [
        "pandas", "numpy", "statistics",
        "data analysis", "power bi", "tableau", "excel"
    ],
    "web_development": [
        "html", "css", "javascript", "react",
        "node.js", "flask", "django"
    ],
    "ai_nlp": [
        "artificial intelligence", "nlp",
        "natural language processing",
        "generative ai", "large language models"
    ],
    "tools": [
        "git", "github", "matlab", "linux",
        "docker", "aws", "azure"
    ]
}


def extract_skills(text):
    text_lower = text.lower()
    found_skills = {}

    for category, skills in SKILL_DICTIONARY.items():
        matches = []

        for skill in skills:
            pattern = r"(?<!\w)" + re.escape(skill) + r"(?!\w)"

            if re.search(pattern, text_lower):
                matches.append(skill)

        if matches:
            found_skills[category] = sorted(set(matches))

    return found_skills


def get_all_skills(text):
    categorized_skills = extract_skills(text)

    all_skills = []

    for skills in categorized_skills.values():
        all_skills.extend(skills)

    return sorted(set(all_skills))
