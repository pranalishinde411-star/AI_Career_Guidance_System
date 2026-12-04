
import pymupdf
import re


def extract_resume_text(pdf_path):
    """Extract text from a resume PDF."""
    try:
        with pymupdf.open(pdf_path) as document:
            text = "\n".join(page.get_text() for page in document)
        return text.strip()
    except Exception as error:
        raise ValueError(f"Unable to read PDF: {error}")


def extract_email(text):
    match = re.search(
        r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}",
        text
    )
    return match.group(0) if match else None


def extract_phone(text):
    match = re.search(r"\+?\d[\d\s().-]{8,}\d", text)
    return match.group(0).strip() if match else None


def extract_section(text, headings):
    lines = text.splitlines()
    headings = [h.lower() for h in headings]

    start = None

    for i, line in enumerate(lines):
        if line.strip().lower() in headings:
            start = i + 1
            break

    if start is None:
        return ""

    result = []

    for line in lines[start:]:
        if line.strip().lower() in headings:
            break

        if line.strip():
            result.append(line.strip())

    return "\n".join(result)


def parse_resume(pdf_path):
    text = extract_resume_text(pdf_path)

    education = extract_section(
        text,
        ["EDUCATION", "TECHNICAL SKILLS", "PROJECTS",
         "CERTIFICATIONS", "PROFESSIONAL INTERESTS"]
    )

    skills = extract_section(
        text,
        ["TECHNICAL SKILLS", "PROJECTS",
         "CERTIFICATIONS", "PROFESSIONAL INTERESTS"]
    )

    projects = extract_section(
        text,
        ["PROJECTS", "CERTIFICATIONS",
         "PROFESSIONAL INTERESTS"]
    )

    certifications = extract_section(
        text,
        ["CERTIFICATIONS", "PROFESSIONAL INTERESTS"]
    )

    interests = extract_section(
        text,
        ["PROFESSIONAL INTERESTS"]
    )

    experience = extract_section(
        text,
        ["EXPERIENCE", "WORK EXPERIENCE", "EDUCATION"]
    )

    return {
        "email": extract_email(text),
        "phone": extract_phone(text),
        "education": education,
        "technical_skills": skills,
        "projects": projects,
        "certifications": certifications,
        "experience": experience,
        "professional_interests": interests,
        "full_text": text
    }
