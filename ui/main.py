import sys
from pathlib import Path


# --------------------------------
# PROJECT ROOT
# --------------------------------

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT))


# --------------------------------
# IMPORTS
# --------------------------------

import streamlit as st

from app.services.scraper import scrape_job
from app.services.extractor import extract_job
from app.services.retriever import retrieve_portfolio
from app.services.email_generator import generate_cold_email


# --------------------------------
# PAGE CONFIG
# --------------------------------

st.set_page_config(
    page_title="Cold Email Generator",
    page_icon="📧",
    layout="centered",
)


# --------------------------------
# HEADER
# --------------------------------

st.title("📧 Cold Email Generator")

st.write(
    "Enter a public job posting URL to analyze the job, "
    "find relevant experience, and generate a personalized cold email."
)


# --------------------------------
# URL INPUT
# --------------------------------

url = st.text_input(
    "Job Posting URL",
    placeholder="https://company.com/jobs/software-engineer",
)


# --------------------------------
# ANALYZE BUTTON
# --------------------------------

if st.button(
    "Analyze Job",
    type="primary",
    use_container_width=True,
):

    if not url:
        st.warning("Please enter a job posting URL.")
        st.stop()


    # --------------------------------
    # STEP 1: SCRAPE JOB
    # --------------------------------

    with st.spinner("Scraping job posting..."):

        documents = scrape_job(url)


    if not documents:

        st.error(
            "Could not retrieve content from this URL."
        )

        st.stop()


    content = documents[0].page_content


    # --------------------------------
    # STEP 2: EXTRACT JOB DETAILS
    # --------------------------------

    with st.spinner("Analyzing job posting..."):

        job = extract_job(content)


    # --------------------------------
    # STEP 3: RETRIEVE RELEVANT CV
    # --------------------------------

    with st.spinner(
        "Finding relevant experience from your portfolio..."
    ):

        query = " ".join(
            [
                *job.skills,
                job.experience_required,
                job.description,
            ]
        )

        portfolio_docs = retrieve_portfolio(query)


    # --------------------------------
    # STEP 4: GENERATE EMAIL
    # --------------------------------

    with st.spinner(
        "Generating personalized cold email..."
    ):

        email = generate_cold_email(
            job=job,
            portfolio_docs=portfolio_docs,
        )


    st.success("Cold email generated successfully!")


    # --------------------------------
    # JOB DETAILS
    # --------------------------------

    st.divider()

    st.subheader("Job Details")

    st.write(f"**Role:** {job.role}")

    st.write(f"**Company:** {job.company}")

    st.write(f"**Location:** {job.location}")

    st.write(
        f"**Experience:** {job.experience_required}"
    )

    st.write(
        f"**Employment Type:** {job.employment_type}"
    )

    st.write(
        f"**Seniority:** {job.seniority}"
    )


    # --------------------------------
    # SKILLS
    # --------------------------------

    st.subheader("Skills")

    for skill in job.skills:

        st.write(f"- {skill}")


    # --------------------------------
    # DESCRIPTION
    # --------------------------------

    st.subheader("Description")

    st.write(job.description)


    # --------------------------------
    # RESPONSIBILITIES
    # --------------------------------

    st.subheader("Responsibilities")

    for responsibility in job.responsibilities:

        st.write(f"- {responsibility}")


    # --------------------------------
    # REQUIREMENTS
    # --------------------------------

    st.subheader("Requirements")

    for requirement in job.requirements:

        st.write(f"- {requirement}")


    # --------------------------------
    # RETRIEVED EXPERIENCE
    # --------------------------------

    st.divider()

    st.subheader("Relevant Experience")

    if not portfolio_docs:

        st.info(
            "No relevant experience found."
        )

    else:

        for i, document in enumerate(
            portfolio_docs,
            start=1,
        ):

            with st.expander(
                f"Relevant Match {i}"
            ):
                
                st.write(
                    document.page_content
                )


    # --------------------------------
    # GENERATED EMAIL
    # --------------------------------

    st.divider()

    st.subheader("Generated Cold Email")

    st.text_area(
        "Email",
        value=email,
        height=350,
    )