from dotenv import load_dotenv
from langchain_firecrawl import FirecrawlLoader

load_dotenv()

def scrape_job(url: str):
    loader = FirecrawlLoader(url, mode="scrape")
    documents = loader.load()

    return documents
