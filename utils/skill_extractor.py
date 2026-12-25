# List of skills to detect
SKILLS = [
    "Python",
    "Flask",
    "Django",
    "HTML",
    "CSS",
    "JavaScript",
    "Bootstrap",
    "React",
    "Angular",
    "Vue",
    "MySQL",
    "SQL",
    "MongoDB",
    "Git",
    "GitHub",
    "Docker",
    "Kubernetes",
    "Java",
    "C",
    "C++",
    "C#",
    "PHP",
    "Node.js",
    "Express",
    "TensorFlow",
    "PyTorch",
    "Machine Learning",
    "Deep Learning",
    "Artificial Intelligence",
    "Data Science",
    "Pandas",
    "NumPy",
    "Scikit-learn",
    "REST API",
    "Linux",
    "AWS"
]


def extract_skills(resume_text):

    detected_skills = []

    resume_text = resume_text.lower()

    for skill in SKILLS:

        if skill.lower() in resume_text:
            detected_skills.append(skill)

    return sorted(set(detected_skills))
