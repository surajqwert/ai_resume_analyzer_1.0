COMMON_SKILLS = {
    "python", "java", "sql", "aws", "docker", "kubernetes",
    "machine", "learning", "data", "analysis", "pandas",
    "numpy", "api", "rest", "git", "linux", "cloud"
}

def identify_skill_gaps(missing_keywords):
    """
    Convert missing keywords into skill gaps
    """
    skill_gaps = set()

    for word in missing_keywords:
        if word in COMMON_SKILLS:
            skill_gaps.add(word)

    return skill_gaps


def generate_suggestions(skill_gaps):
    """
    Generate human-readable suggestions
    """
    suggestions = []

    for skill in skill_gaps:
        suggestions.append(
            f"Consider adding or strengthening your knowledge of **{skill.upper()}** in your resume and projects."
        )

    return suggestions
