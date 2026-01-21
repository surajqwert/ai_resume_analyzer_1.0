import re

def extract_resume_bullets(text, limit=3):
    lines = text.split("\n")
    bullets = []

    for line in lines:
        line = line.strip()

        # common bullet patterns
        if (
            line.startswith(("•", "-", "*")) or
            re.match(r"^\d+\.", line)
        ):
            if len(line.split()) > 4:
                bullets.append(line)

    return bullets[:limit]
