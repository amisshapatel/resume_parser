from docx import Document

def extract_text_from_docx(path):
    doc = Document(path)
    full_text = ""
    for para in doc.paragraphs:
        full_text += para.text + "\n"
    return full_text
