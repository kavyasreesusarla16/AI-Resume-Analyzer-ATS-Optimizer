import re


def improve_resume_text(text):
    """
    Improves a basic resume bullet point using
    action verbs and stronger professional wording.
    """

    text = text.strip()

    if not text:
        return "Please enter a resume bullet point."

    # Remove common weak starting phrases
    weak_phrases = [
        "worked on",
        "work on",
        "helped with",
        "responsible for",
        "was involved in"
    ]

    improved_text = text.lower()

    for phrase in weak_phrases:
        if improved_text.startswith(phrase):
            improved_text = improved_text.replace(
                phrase,
                "",
                1
            ).strip()
            break

    # Capitalize the remaining content
    improved_text = improved_text.capitalize()

    # Add a strong action verb
    action_verbs = [
        "Developed",
        "Built",
        "Implemented",
        "Designed",
        "Created"
    ]

    # Choose an action verb based on text length
    verb = action_verbs[len(text) % len(action_verbs)]

    # Remove ending punctuation
    improved_text = re.sub(
        r"[.!]+$",
        "",
        improved_text
    )

    # Create improved bullet point
    result = (
        f"{verb} {improved_text}, "
        "contributing to an efficient and scalable solution."
    )

    return result