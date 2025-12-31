import pdfplumber
import spacy

nlp = spacy.load("en_core_web_sm")

def extract_text(pdf_path):
    text = ""
    with pdfplumber.open(pdf_path) as pdf:
        for page in pdf.pages:
            text += page.extract_text()
    return text.lower()

def extract_skills(text, skills_list):
    found = []
    for skill in skills_list:
        if skill.lower() in text:
            found.append(skill)
    return found
