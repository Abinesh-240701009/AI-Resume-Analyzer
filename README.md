# AI Resume Analyzer

A Flask-based academic project that analyzes PDF and DOCX resumes, detects technical skills, calculates a heuristic ATS-style score, and suggests relevant job roles and resume improvements.

## Features

- User registration and login with hashed passwords
- PDF and DOCX text extraction
- Keyword-based skill identification
- ATS-style scoring using education, experience, projects, skills and contact-detail signals
- Skill-based job role suggestions and resume improvement tips
- Resume analysis report with an interactive score chart

The analyzer uses rule-based heuristics, not a trained AI model or a real employer ATS. Scores and recommendations are indicative only. The dashboard's summary cards, resume history and some navigation pages are still work in progress.

## Tech stack

Python · Flask · SQLAlchemy · Flask-Login · Flask-Bcrypt · SQLite/MySQL · pdfplumber · python-docx · Bootstrap · Chart.js

## Run locally

1. Clone this repository and enter its folder.
2. Create and activate a virtual environment.

   ```bash
   python -m venv venv
   # Windows: venv\Scripts\activate
   # macOS/Linux: source venv/bin/activate
   pip install -r requirements.txt
   ```

3. Optionally set `SECRET_KEY` in your environment for persistent sessions. The default database is local SQLite. To use MySQL, create a database and set `DATABASE_URL` to a valid SQLAlchemy connection URI (see `.env.example`).
4. Launch the app:

   ```bash
   python app.py
   ```

5. Open http://127.0.0.1:5000, register, log in, and upload a PDF or DOCX resume.

## Privacy

This is a local-development prototype, not a production-ready resume processing service. New uploaded resumes are stored in a private instance directory outside the public static assets. Credentials, database files, previously uploaded resumes, and virtual environments are excluded from Git. Use dummy resumes for testing. Before deploying publicly, add production-grade access controls, CSRF protection, retention/deletion policies and operational security.

## Author

Abinesh S — [GitHub](https://github.com/Abinesh-240701009)
