from flask import Flask, request, jsonify
from flask_cors import CORS
import PyPDF2
from utils import match_resume_job

# Create Flask app
app = Flask(__name__)
CORS(app)  # allow frontend (HTML/JS) to access backend

# Home route (just to check backend is running)
@app.route("/")
def home():
    return "AI Resume Job Matcher Backend is running"

# Match API
@app.route("/match", methods=["POST"])
def match():
    resume_text = ""

    # Get job description from form
    job_description = request.form.get("jobDescription")

    # Get resume file
    resume_file = request.files.get("resume")

    # Read resume PDF
    if resume_file:
        reader = PyPDF2.PdfReader(resume_file)
        for page in reader.pages:
            text = page.extract_text()
            if text:
                resume_text += text

    # Validation
    if not resume_text or not job_description:
        return jsonify({
            "error": "Resume or Job Description missing"
        }), 400

    # AI matching logic
    score, matched_skills, missing_skills = match_resume_job(
        resume_text,
        job_description
    )

    # Shortlist chance logic
    shortlist_chance = round(min(score + 10, 95), 2)

    # Response to frontend
    return jsonify({
        "match_score": round(score, 2),
        "shortlist_chance": shortlist_chance,
        "matched_skills": matched_skills,
        "missing_skills": missing_skills
    })

# Run server
if __name__ == "__main__":
    app.run(debug=True)