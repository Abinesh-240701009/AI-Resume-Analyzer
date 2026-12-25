def generate_suggestions(resume_text, skills):

    suggestions = []

    text = resume_text.lower()

    # Contact
    if "linkedin" not in text:
        suggestions.append("Add your LinkedIn profile.")

    if "github" not in text:
        suggestions.append("Add your GitHub profile.")

    # Projects
    if "project" not in text:
        suggestions.append("Include at least 2 academic or personal projects.")

    # Experience
    if "experience" not in text and "internship" not in text:
        suggestions.append("Add internship or work experience.")

    # Skills
    if len(skills) < 6:
        suggestions.append("Increase your technical skills section.")

    # Certifications
    if "certification" not in text and "certificate" not in text:
        suggestions.append("Add relevant certifications.")

    # Cloud
    if "aws" not in text and "azure" not in text:
        suggestions.append("Learning AWS or Azure will improve your resume.")

    return suggestions
