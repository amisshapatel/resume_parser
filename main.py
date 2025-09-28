from flask import Flask, request, render_template
import os
import re
import pdfplumber
from docx import Document

app = Flask(__name__)

UPLOAD_FOLDER = "resumes"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

# Predefined skills list
SKILL_KEYWORDS = [
    "JavaScript", "TypeScript", "Python", "SQL",
    "React", "Next.js", "Redux",
    "Node.js", "Express", "MongoDB",
    "HTML", "CSS", "Tailwind", "Git", "Docker", "Linux"
]

# ---------------- Extract Text Functions ---------------- #
def extract_text_from_pdf(file_path):
    text = ""
    try:
        with pdfplumber.open(file_path) as pdf:
            for page in pdf.pages:
                page_text = page.extract_text()
                if page_text:
                    text += page_text + "\n"
    except Exception as e:
        return f"Error reading PDF: {str(e)}"
    return text

def extract_text_from_docx(file_path):
    doc = Document(file_path)
    return "\n".join([para.text for para in doc.paragraphs])

# ---------------- Parsing Functions ---------------- #
def extract_name(text):
    lines = text.split("\n")
    return lines[0].strip() if lines else "Not Found"

def extract_contact(text):
    phone_match = re.search(r'(\+?\d[\d\s\-]{8,15})', text)
    email_match = re.search(r'[\w\.-]+@[\w\.-]+', text)
    phone = phone_match.group(0) if phone_match else "Not Found"
    email = email_match.group(0) if email_match else "Not Found"
    return f"{phone} | {email}"

def extract_skills(text):
    found_skills = [skill for skill in SKILL_KEYWORDS if skill.lower() in text.lower()]
    return list(set(found_skills)) if found_skills else ["Not Found"]

def extract_education(text):
    education = []
    edu_lines = [line for line in text.split("\n") if any(k in line.upper() for k in ["BTECH", "HSC", "SSC", "UNIVERSITY", "DEGREE"])]
    for line in edu_lines:
        education.append(line.strip())
    return education if education else ["Not Found"]

def extract_projects(text):
    projects = []
    proj_lines = [line for line in text.split("\n") if "Project" in line or "AI" in line or "platform" in line]
    for line in proj_lines:
        projects.append(line.strip())
    return projects[:2] if projects else ["Not Found"]

def extract_experience(text):
    exp = []
    exp_lines = [line for line in text.split("\n") if "Hackathon" in line or "Intern" in line or "Experience" in line]
    for line in exp_lines:
        exp.append(line.strip())
    return exp[:2] if exp else ["Not Found"]

# ---------------- Routes ---------------- #
@app.route('/')
def upload_form():
    return render_template('upload.html')

@app.route('/upload', methods=['POST'])
def upload_file():
    if 'file' not in request.files:
        return "No file uploaded"
    file = request.files['file']
    if file.filename == "":
        return "No file selected"

    filepath = os.path.join(UPLOAD_FOLDER, file.filename)
    file.save(filepath)

    # Extract text based on file type
    if file.filename.endswith(".pdf"):
        text = extract_text_from_pdf(filepath)
    elif file.filename.endswith(".docx"):
        text = extract_text_from_docx(filepath)
    else:
        return "Unsupported file type. Please upload PDF or DOCX."

    # Parse structured info
    data = {
        "Name": extract_name(text),
        "Contact": extract_contact(text),
        "Skills": extract_skills(text),
        "Education": extract_education(text),
        "Projects": extract_projects(text),
        "Experience": extract_experience(text)
    }

    return render_template('result.html', data=data)

if __name__ == '__main__':
    app.run(debug=True)
