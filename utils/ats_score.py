def calculate_ats_score(resume_text, skills):

    score = 0

    resume = resume_text.lower()

    # ----------------------------
    # Skills (30 Marks)
    # ----------------------------
    skill_score = min(len(skills) * 3, 30)
    score += skill_score

    # ----------------------------
    # Education (20 Marks)
    # ----------------------------
    education_keywords = [
        "b.e",
        "b.tech",
        "bsc",
        "mca",
        "msc",
        "degree",
        "university",
        "college"
    ]

    if any(word in resume for word in education_keywords):
        score += 20

    # ----------------------------
    # Experience (20 Marks)
    # ----------------------------
    experience_keywords = [
        "experience",
        "internship",
        "worked",
        "developer"
    ]

    if any(word in resume for word in experience_keywords):
        score += 20

    # ----------------------------
    # Projects (20 Marks)
    # ----------------------------
    project_keywords = [
        "project",
        "projects",
        "developed",
        "application"
    ]

    if any(word in resume for word in project_keywords):
        score += 20

    # ----------------------------
    # Contact Details (10 Marks)
    # ----------------------------
    if "@" in resume:
        score += 5

    digits = sum(c.isdigit() for c in resume)

    if digits >= 10:
        score += 5

    if score > 100:
        score = 100

    return score
