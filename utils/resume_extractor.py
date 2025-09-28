import re

def extract_resume_data(text):
    # Extract basic info
    data = {}

    # Name (simple heuristic: first line)
    lines = [line.strip() for line in text.splitlines() if line.strip()]
    data["name"] = lines[0] if lines else "Unknown"

    # Email
    email_match = re.search(r"\b[\w.-]+@[\w.-]+\.\w+\b", text)
    data["email"] = email_match.group(0) if email_match else ""

    # Phone
    phone_match = re.search(r"\+?\d[\d -]{8,}\d", text)
    data["phone"] = phone_match.group(0) if phone_match else ""

    # Skills (example keywords)
    skills_keywords = ["Python", "Java", "C++", "SQL", "Machine Learning", "Data Analysis"]
    data["skills"] = [skill for skill in skills_keywords if skill.lower() in text.lower()]

    # Education & Experience placeholders
    data["education"] = []
    data["experience"] = []

    return data
