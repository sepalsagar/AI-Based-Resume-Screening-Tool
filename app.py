from flask import Flask, render_template, request

from matcher import calculate_match
from resume_parser import clean_text, read_docx, read_pdf

app = Flask(__name__)


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/match", methods=["POST"])
def match():
    resume = request.files["resume"]
    job_desc = request.form["job_description"]

    if resume.filename.lower().endswith(".pdf"):
        resume_text = read_pdf(resume)
    elif resume.filename.lower().endswith(".docx"):
        resume_text = read_docx(resume)
    else:
        return render_template(
            "index.html", error="Please upload only PDF or DOCX files.", score=None
        )

    resume_text = clean_text(resume_text)
    job_desc = clean_text(job_desc)

    result = calculate_match(resume_text, job_desc)
    score = result["final_score"]

    if score >= 85:
        category = "Great Match"
    elif score >= 70:
        category = "Good Match"
    elif score >= 40:
        category = "Average Match"
    else:
        category = "Poor Match"

    return render_template(
        "index.html",
        score=score,
        category=category,
        keyword_score=result["keyword_score"],
        similarity_score=result["similarity_score"],
        matched_skills=result["matched_skills"],
        missing_skills=result["missing_skills"],
    )


if __name__ == "__main__":
    app.run(debug=True)
