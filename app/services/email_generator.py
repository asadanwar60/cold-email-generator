from app.services.llm import llm


def generate_cold_email(job, portfolio_docs):

    portfolio_context = "\n\n".join(
        document.page_content
        for document in portfolio_docs
    )

    prompt = f"""
You are writing a professional cold email for a job opportunity.

The purpose of this email is to start a conversation with the hiring
company about the possibility of working with them.

JOB DETAILS:

Role: {job.role}
Company: {job.company}
Location: {job.location}
Experience: {job.experience_required}
Skills: {", ".join(job.skills)}

Job Description:
{job.description}

Responsibilities:
{chr(10).join(job.responsibilities)}

Requirements:
{chr(10).join(job.requirements)}


RELEVANT CANDIDATE EXPERIENCE:

{portfolio_context}


INSTRUCTIONS:

1. Write a concise professional cold email.
2. Personalize the email based on the job requirements.
3. Connect the candidate's relevant experience to the job.
4. Mention only skills and experience supported by the provided candidate context.
5. Do not invent projects, companies, achievements, or experience.
6. Do not mention that you are an AI.
7. Do not say "I am applying through this email".
8. The purpose is to start a conversation, not to write a formal cover letter.
9. Keep the email around 150-200 words.
10. Include a clear subject line.
11. End with a simple call to action.

Return only the email.
"""

    response = llm.invoke(prompt)

    return response.content