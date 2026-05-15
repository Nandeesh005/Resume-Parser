from flask import Flask, request, jsonify

from flask_cors import CORS

import pdfplumber

import re

app = Flask(__name__)

CORS(app)

# ==========================================
# SKILLS DATABASE
# ==========================================
skills_db = [
    "python",
    "java",
    "spring boot",
    "react",
    "machine learning",
    "deep learning",
    "sql",
    "mysql",
    "html",
    "css",
    "javascript",
    "flask",
    "tensorflow",
    "keras",
    "opencv",
    "c",
    "c++"
]

# ==========================================
# EXTRACT TEXT FROM PDF
# ==========================================
def extract_text(pdf_file):

    text = ""

    with pdfplumber.open(pdf_file) as pdf:

        for page in pdf.pages:

            extracted = page.extract_text()

            if extracted:
                text += extracted

    return text

# ==========================================
# EXTRACT EMAIL
# ==========================================
def extract_email(text):

    match = re.search(
        r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}",
        text
    )

    return match.group(0) if match else "Not Found"

# ==========================================
# EXTRACT PHONE NUMBER
# ==========================================
def extract_phone(text):

    match = re.search(
        r"\+?\d[\d\s-]{8,13}\d",
        text
    )

    return match.group(0) if match else "Not Found"

# ==========================================
# EXTRACT SKILLS
# ==========================================
def extract_skills(text):

    text_lower = text.lower()

    found_skills = []

    for skill in skills_db:

        if skill.lower() in text_lower:

            found_skills.append(skill)

    return list(set(found_skills))

# ==========================================
# PARSE RESUME API
# ==========================================
@app.route('/parse-resume', methods=['POST'])
def parse_resume():

    if 'file' not in request.files:

        return jsonify({
            'error': 'No file uploaded'
        }), 400

    file = request.files['file']

    text = extract_text(file)

    email = extract_email(text)

    phone = extract_phone(text)

    skills = extract_skills(text)

    return jsonify({

        'email': email,

        'phone': phone,

        'skills': skills,

        'resumeText': text[:2000]

    })

# ==========================================
# RUN SERVER
# ==========================================
if __name__ == '__main__':

    app.run(
        debug=True,
        port=5000
    )