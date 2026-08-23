def generate_suggestions(
    missing_skills,
    ats_results,
    resume_text
):
    """
    Generates personalized resume improvement suggestions
    based on resume analysis results.
    """

    suggestions = []

    resume_text_lower = resume_text.lower()

    # -------------------------
    # MISSING SKILLS
    # -------------------------

    if missing_skills:
        skills_to_show = missing_skills[:5]

        suggestions.append(
            "Add or highlight these relevant skills only if you genuinely "
            "have experience with them: "
            + ", ".join(skills_to_show)
        )

    # -------------------------
    # RESUME LENGTH
    # -------------------------

    word_count = ats_results["word_count"]

    if word_count < 300:
        suggestions.append(
            "Your resume is relatively short. Add more relevant details "
            "about projects, internships, achievements, responsibilities, "
            "or technical work."
        )

    elif word_count > 1000:
        suggestions.append(
            "Your resume is quite long. Remove less relevant information "
            "and keep the content focused on the target role."
        )

    # -------------------------
    # RESUME SECTIONS
    # -------------------------

    if ats_results["section_score"] < 20:

        suggestions.append(
            "Make sure your resume clearly includes important sections such as "
            "Skills, Education, Projects, Experience, and Certifications where relevant."
        )

    # -------------------------
    # ACTION VERBS
    # -------------------------

    action_verbs = [
        "developed",
        "built",
        "implemented",
        "designed",
        "created",
        "optimized",
        "analyzed",
        "automated",
        "improved",
        "managed"
    ]

    action_verbs_found = 0

    for verb in action_verbs:
        if verb in resume_text_lower:
            action_verbs_found += 1

    if action_verbs_found < 3:

        suggestions.append(
            "Strengthen your project and experience descriptions with action verbs "
            "such as Developed, Built, Implemented, Designed, Optimized, or Analyzed."
        )

    # -------------------------
    # MEASURABLE ACHIEVEMENTS
    # -------------------------

    numbers_found = sum(
        character.isdigit()
        for character in resume_text
    )

    if numbers_found < 3:

        suggestions.append(
            "Add measurable achievements where possible. For example: "
            "'Improved accuracy by 15%' or 'Built a system used by 100+ users'."
        )

    # -------------------------
    # CONTENT QUALITY
    # -------------------------

    if ats_results["content_score"] < 10:

        suggestions.append(
            "Improve content quality by clearly explaining what you built, "
            "which technologies you used, and what result or impact your work achieved."
        )

    # -------------------------
    # CONTACT INFORMATION
    # -------------------------

    if ats_results["contact_score"] < 15:

        suggestions.append(
            "Check your contact information. Include a professional email address "
            "and relevant links such as LinkedIn, GitHub, or a portfolio if available."
        )

    # -------------------------
    # LOW SKILL MATCH
    # -------------------------

    skill_score = ats_results["skill_score"]

    if skill_score < 20:

        suggestions.append(
            "Your skill match is currently low. Tailor your resume toward the "
            "job description by highlighting relevant technologies, tools, "
            "projects, and experience you actually possess."
        )

    # -------------------------
    # OVERALL SCORE
    # -------------------------

    overall_score = ats_results["overall_score"]

    if overall_score < 50:

        suggestions.append(
            "Focus first on the missing skills, important resume sections, "
            "and stronger project descriptions to improve your ATS score."
        )

    elif overall_score >= 80:

        suggestions.append(
            "Great job! Your resume has a strong score. Before applying, "
            "still tailor your skills, projects, and achievements to the specific job."
        )

    # -------------------------
    # FALLBACK SUGGESTION
    # -------------------------

    if not suggestions:

        suggestions.append(
            "Your resume looks well structured based on the current analysis. "
            "Continue tailoring it to each job description before applying."
        )

    return suggestions