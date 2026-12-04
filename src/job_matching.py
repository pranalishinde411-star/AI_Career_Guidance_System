
from skill_extraction import get_all_skills


def analyze_job_description(resume_text, job_description):
    resume_skills = set(get_all_skills(resume_text))
    required_skills = set(get_all_skills(job_description))

    matching_skills = resume_skills.intersection(required_skills)
    missing_skills = required_skills.difference(resume_skills)

    if required_skills:
        match_percentage = (
            len(matching_skills) / len(required_skills)
        ) * 100
    else:
        match_percentage = 0

    return {
        "match_percentage": round(match_percentage, 2),
        "matching_skills": sorted(matching_skills),
        "missing_skills": sorted(missing_skills),
        "resume_skills": sorted(resume_skills),
        "required_skills": sorted(required_skills)
    }


def generate_skill_gap_report(result):
    report = []

    report.append("JOB DESCRIPTION MATCH REPORT")
    report.append("=" * 35)

    report.append(
        f"Skill Match: {result['match_percentage']}%"
    )

    report.append("\nMatching Skills:")
    report.extend(result["matching_skills"] or ["None"])

    report.append("\nMissing Skills:")
    report.extend(result["missing_skills"] or ["None"])

    return "\n".join(report)
