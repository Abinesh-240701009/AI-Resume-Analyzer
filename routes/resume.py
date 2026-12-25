from utils.skill_extractor import extract_skills
from utils.ats_score import calculate_ats_score
from utils.resume_suggestions import generate_suggestions
from utils.job_matcher import recommend_jobs
from flask import Blueprint, render_template, request, current_app
from flask_login import login_required, current_user
from werkzeug.utils import secure_filename
from extensions import db
from models.resume import Resume
from utils.resume_parser import extract_text
import os
from pathlib import Path
from uuid import uuid4

resume = Blueprint("resume", __name__)

ALLOWED_EXTENSIONS = {".pdf", ".docx"}


@resume.route("/upload", methods=["GET", "POST"])
@login_required
def upload():

    if request.method == "POST":

        file = request.files.get("resume")
        if not file or not file.filename:
            return "Please choose a resume file.", 400
        filename = secure_filename(file.filename)
        extension = Path(filename).suffix.lower()
        if extension not in ALLOWED_EXTENSIONS:
            return "Only PDF and DOCX files are supported.", 400

        upload_folder = Path(current_app.instance_path) / "uploads"
        upload_folder.mkdir(parents=True, exist_ok=True)
        filepath = upload_folder / (uuid4().hex + extension)
        file.save(filepath)

        try:
            resume_text = extract_text(str(filepath))
        except Exception:
            filepath.unlink(missing_ok=True)
            return "Unable to read this resume file.", 400

        if not resume_text.strip():
            filepath.unlink(missing_ok=True)
            return "No readable text found in this resume.", 400

        new_resume = Resume(filename=filename, filepath=str(filepath), user_id=current_user.id)
        db.session.add(new_resume)
        db.session.commit()

        skills = extract_skills(resume_text)
        ats_score = calculate_ats_score(resume_text, skills)
        recommended_jobs = recommend_jobs(skills)
        suggestions = generate_suggestions(resume_text, skills)
        return render_template("analysis.html", resume_text=resume_text, skills=skills,
                               ats_score=ats_score, recommended_jobs=recommended_jobs,
                               suggestions=suggestions)

    return render_template("upload.html")