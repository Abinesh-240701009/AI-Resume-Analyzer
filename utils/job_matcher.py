JOB_DATABASE = {

    "Python Developer": [
        "Python", "Flask", "Django", "SQL"
    ],

    "Full Stack Developer": [
        "HTML", "CSS", "JavaScript",
        "React", "Node.js", "SQL"
    ],

    "Backend Developer": [
        "Python", "Flask", "MySQL"
    ],

    "Data Scientist": [
        "Python", "Pandas", "NumPy",
        "Machine Learning"
    ],

    "AI Engineer": [
        "Artificial Intelligence",
        "Machine Learning",
        "TensorFlow",
        "PyTorch"
    ],

    "Java Developer": [
        "Java", "SQL"
    ]
}


def recommend_jobs(skills):

    jobs = []

    for job, required_skills in JOB_DATABASE.items():

        matched = len(set(skills) & set(required_skills))

        if matched >= 2:
            jobs.append(job)

    return jobs
