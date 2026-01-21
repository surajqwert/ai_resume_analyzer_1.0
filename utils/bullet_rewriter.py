def rewrite_bullet(bullet, job_description):
    prompt = f"""
    Improve the following resume bullet to be ATS-friendly.
    Use relevant keywords from the job description.

    Job Description:
    {job_description}

    Resume Bullet:
    {bullet}

    Return only ONE improved bullet.
    """

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.4
    )

    return response.choices[0].message.content.strip()
