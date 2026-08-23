from flask import Flask, render_template, request
import PyPDF2

from services.skill_matcher import find_skills
from services.ats_scorer import calculate_ats_score
from services.suggestions import generate_suggestions
from services.resume_improver import improve_resume_text


app = Flask(__name__)


# -------------------------
# HOME PAGE
# -------------------------

@app.route("/")
def home():
    return render_template("index.html")


# -------------------------
# RESUME ANALYSIS
# -------------------------

@app.route("/analyze", methods=["POST"])
def analyze():

    resume = request.files["resume"]

    job_description = request.form["job_description"]

    pdf_reader = PyPDF2.PdfReader(resume)

    resume_text = ""

    for page in pdf_reader.pages:
        text = page.extract_text()

        if text:
            resume_text += text + " "

    # Find skills
    job_skills = find_skills(job_description)
    resume_skills = find_skills(resume_text)

    # Matched skills
    matched_skills = []

    for skill in job_skills:
        if skill in resume_skills:
            matched_skills.append(skill)

    # Missing skills
    missing_skills = []

    for skill in job_skills:
        if skill not in resume_skills:
            missing_skills.append(skill)

    # Skill Match Score
    if len(job_skills) > 0:
        match_score = round(
            (len(matched_skills) / len(job_skills)) * 100
        )
    else:
        match_score = 0

    # ATS Score
    ats_results = calculate_ats_score(
        matched_skills,
        job_skills,
        resume_text
    )

    # Personalized Suggestions
    suggestions = generate_suggestions(
        missing_skills,
        ats_results,
        resume_text
    )

    return render_template(
        "result.html",
        match_score=match_score,
        job_skills=job_skills,
        matched_skills=matched_skills,
        missing_skills=missing_skills,
        resume_filename=resume.filename,
        ats_results=ats_results,
        suggestions=suggestions
    )


# -------------------------
# RESUME BULLET IMPROVER
# -------------------------

@app.route("/improve", methods=["GET", "POST"])
def improve():

    # When opening the page normally
    if request.method == "GET":
        return render_template(
            "improve.html",
            original_text="",
            improved_text=""
        )

    # When user submits the form
    resume_bullet = request.form["resume_bullet"]

    improved_text = improve_resume_text(
        resume_bullet
    )

    return render_template(
        "improve.html",
        original_text=resume_bullet,
        improved_text=improved_text
    )


if __name__ == "__main__":
    app.run(debug=True)