from openai import OpenAI
import os

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def generate_interview_questions(job_description, missing_skills):
    missing_skills_text = ", ".join(list(missing_skills)[:10])

    prompt = f"""
You are an expert technical interviewer.

Job Description:
{job_description}

Candidate missing skills:
{missing_skills_text}

Generate interview questions in 3 sections:
1. Technical Questions (5)
2. Behavioral Questions (3)
3. HR Questions (2)

Keep questions clear and practical.
"""

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "user", "content": prompt}
        ],
        temperature=0.7
    )

    return response.choices[0].message.content
