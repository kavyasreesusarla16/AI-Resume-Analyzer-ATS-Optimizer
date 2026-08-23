import re


def calculate_ats_score(
    matched_skills,
    job_skills,
    resume_text
):
    """
    Calculates an explainable ATS-style score
    based on multiple resume factors.
    """

    # Convert resume text to lowercase
    resume_lower = resume_text.lower()


    # -------------------------
    # 1. Skill Match - 40 points
    # -------------------------

    if len(job_skills) > 0:
        skill_percentage = (
            len(matched_skills) / len(job_skills)
        ) * 100
    else:
        skill_percentage = 0

    skill_score = (skill_percentage / 100) * 40


    # -------------------------
    # 2. Resume Sections - 20 points
    # -------------------------

    sections = [
        "education",
        "skills",
        "experience",
        "projects"
    ]

    found_sections = 0

    for section in sections:
        if section in resume_lower:
            found_sections += 1

    section_score = (
        found_sections / len(sections)
    ) * 20


    # -------------------------
    # 3. Resume Length - 10 points
    # -------------------------

    word_count = len(resume_text.split())

    if 300 <= word_count <= 1000:
        length_score = 10

    elif 150 <= word_count < 300:
        length_score = 7

    elif word_count > 1000:
        length_score = 7

    else:
        length_score = 4


    # -------------------------
    # 4. Content Quality - 15 points
    # -------------------------

    action_words = [
        "developed",
        "created",
        "built",
        "designed",
        "implemented",
        "analyzed",
        "improved",
        "managed",
        "optimized",
        "automated",
        "engineered",
        "integrated",
        "deployed",
        "led",
        "collaborated"
    ]

    # Count action words
    found_action_words = 0

    for word in action_words:
        if word in resume_lower:
            found_action_words += 1


    # Action word score - maximum 8 points
    action_score = min(
        (found_action_words / 5) * 8,
        8
    )


    # Look for numbers and measurable achievements
    numbers = re.findall(
        r'\b\d+(?:\.\d+)?%?\b',
        resume_text
    )

    number_count = len(numbers)


    # Achievement score - maximum 4 points
    achievement_score = min(
        (number_count / 3) * 4,
        4
    )


    # Check for project-related content
    project_words = [
        "project",
        "application",
        "system",
        "model",
        "website",
        "dashboard"
    ]

    found_project_words = 0

    for word in project_words:
        if word in resume_lower:
            found_project_words += 1


    # Project content score - maximum 3 points
    project_score = min(
        (found_project_words / 2) * 3,
        3
    )


    # Final Content Quality Score
    content_score = (
        action_score
        + achievement_score
        + project_score
    )


    # -------------------------
    # 5. Contact Information - 15 points
    # -------------------------

    contact_score = 0

    # Email
    if "@" in resume_text:
        contact_score += 5

    # LinkedIn
    if "linkedin" in resume_lower:
        contact_score += 5

    # GitHub
    if "github" in resume_lower:
        contact_score += 5


    # -------------------------
    # Final ATS Score
    # -------------------------

    overall_score = (
        skill_score
        + section_score
        + length_score
        + content_score
        + contact_score
    )


    # Return all results
    return {
        "overall_score": round(overall_score),

        "skill_score": round(skill_score),

        "section_score": round(section_score),

        "length_score": round(length_score),

        "content_score": round(content_score),

        "contact_score": round(contact_score),

        "word_count": word_count
    }