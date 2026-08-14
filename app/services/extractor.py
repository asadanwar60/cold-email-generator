import json

from pydantic import BaseModel, Field

from app.services.llm import llm


class JobPosting(BaseModel):
    status: str = Field(
        description="Current status of the job."
    )

    role: str = Field(
        description="Job title or position."
    )

    company: str = Field(
        description="Hiring company."
    )

    location: str = Field(
        description="Job location."
    )

    employment_type: str = Field(
        description="Employment type."
    )

    seniority: str = Field(
        description="Seniority level."
    )

    experience_required: str = Field(
        description="Required experience."
    )

    skills: list[str] = Field(
        description="Required skills."
    )

    description: str = Field(
        description="Job description."
    )

    responsibilities: list[str] = Field(
        description="Job responsibilities."
    )

    requirements: list[str] = Field(
        description="Candidate requirements."
    )


def extract_job(content: str) -> JobPosting:

    prompt = f"""
Extract the job posting information.

Return the result as a JSON object.

Use exactly these fields:

{{
    "status": "",
    "role": "",
    "company": "",
    "location": "",
    "employment_type": "",
    "seniority": "",
    "experience_required": "",
    "skills": [],
    "description": "",
    "responsibilities": [],
    "requirements": []
}}

Rules:
- Return only valid JSON.
- Use only information explicitly present in the job posting.
- Do not invent information.
- Use an empty string when a string value is unavailable.
- Use an empty list when a list value is unavailable.
- Keep each skill as a separate string.

JOB POSTING:

{content}
"""

    response = llm.invoke(
        prompt,
        response_format={"type": "json_object"},
    )

    data = json.loads(response.content)

    return JobPosting.model_validate(data)