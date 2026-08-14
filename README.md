# Cold Email Generator

Cold Email Generator creates a concise, personalized outreach email from a public job-posting URL. It scrapes the posting, extracts the key job details, retrieves the most relevant candidate experience from a Qdrant portfolio collection, and asks Groq to write an evidence-based cold email.

## What it does

- Scrapes a public job-posting page with Firecrawl.
- Extracts structured job information, including role, company, skills, requirements, and responsibilities.
- Finds the three most relevant portfolio entries from Qdrant.
- Generates a 150–200 word professional cold email with a subject line and call to action.
- Displays the parsed job details, retrieved experience, and generated email in Streamlit.

## System architecture

```text
Public job URL
    │
    ▼
Firecrawl scrape ──► Job-page text
                         │
                         ▼
                 Groq structured extraction
                         │
                         ▼
                    JobPosting model
                         │
              skills + experience + description
                         │
                         ▼
                Hugging Face query embedding
                         │
                         ▼
Qdrant portfolio collection (localhost:6333) ──► Top 3 relevant entries
                                                       │
                                                       ▼
                                              Groq email generation
                                                       │
                                                       ▼
                                             Streamlit results page
```

## Components

| Component | Responsibility |
| --- | --- |
| `ui/main.py` | Streamlit interface and orchestration of the complete workflow. |
| `app/services/scraper.py` | Uses Firecrawl to retrieve a public job-posting page. |
| `app/services/extractor.py` | Uses Groq to convert page text into a validated `JobPosting` data model. |
| `app/services/embeddings.py` | Loads the `sentence-transformers/all-MiniLM-L6-v2` embedding model. |
| `app/services/vector_store.py` | Connects LangChain's Qdrant store to the `documents` collection. |
| `app/services/retriever.py` | Retrieves the three closest portfolio documents for the job query. |
| `app/services/email_generator.py` | Uses job details and retrieved experience to draft the cold email. |
| `app/services/llm.py` | Configures the Groq chat model (`qwen/qwen3.6-27b`). |

## Prerequisites

- Python 3.14 (defined in `Pipfile`)
- [Pipenv](https://pipenv.pypa.io/)
- Docker (recommended to run Qdrant)
- A [Groq](https://console.groq.com/) API key
- A [Firecrawl](https://www.firecrawl.dev/) API key
- A Qdrant collection containing your portfolio or CV documents

## Setup

1. Install dependencies:

   ```bash
   pipenv install
   ```

2. Create a `.env` file in the project root:

   ```env
   GROQ_API_KEY=
   FIRECRAWL_API_KEY=
   ```

   Add your own API keys after the equals signs. The app loads them through `python-dotenv`; do not commit this file.

3. Start Qdrant on the address expected by the app:

   ```bash
   docker run --rm -p 6333:6333 qdrant/qdrant
   ```

4. Ensure Qdrant has a `documents` collection populated with portfolio/CV content embedded with `sentence-transformers/all-MiniLM-L6-v2`. The collection uses `text` as its document-content payload key.

5. Run the Streamlit app:

   ```bash
   pipenv run streamlit run ui/main.py
   ```

6. Open the local URL shown by Streamlit, provide a public job-posting URL, and select **Analyze Job**.

## Processing flow

1. The app fetches the job page with Firecrawl.
2. Groq extracts the posting into fields such as role, company, skills, and requirements.
3. The skills, required experience, and description become a semantic search query.
4. Qdrant returns the three closest portfolio documents.
5. Groq produces a cold email using only the parsed job details and retrieved candidate context.
6. The UI shows the job details, supporting portfolio matches, and editable generated email.

## Important implementation notes

- Qdrant is configured at `http://localhost:6333` in `app/services/vector_store.py`.
- This repository retrieves from Qdrant but does not include a portfolio-ingestion script. Populate the `documents` collection before generating emails.
- The email prompt explicitly prevents invented candidate skills, projects, achievements, companies, or experience.
- Only publicly accessible job URLs can be processed reliably; inaccessible, blocked, or unsupported pages may not return content.
- `.env` is excluded from version control. If credentials have been shared or committed anywhere, revoke and replace them in the relevant provider dashboards.
