import re

STOPWORDS = {
    "and", "or", "the", "is", "are", "with", "to", "for",
    "in", "of", "on", "a", "an", "as", "by", "from"
}

def extract_keywords(text):
    """
    Extract meaningful keywords from text
    """
    text = text.lower()
    text = re.sub(r"[^a-zA-Z0-9 ]", " ", text)
    words = text.split()

    keywords = {
        word for word in words
        if word not in STOPWORDS and len(word) > 2
    }

    return keywords


def calculate_ats_score(resume_text, jd_text):
    """
    Calculate ATS match score between resume and job description
    """
    resume_keywords = extract_keywords(resume_text)
    jd_keywords = extract_keywords(jd_text)

    matched = resume_keywords.intersection(jd_keywords)
    missing = jd_keywords - resume_keywords

    if len(jd_keywords) == 0:
        score = 0
    else:
        score = round((len(matched) / len(jd_keywords)) * 100, 2)

    return score, matched, missing
