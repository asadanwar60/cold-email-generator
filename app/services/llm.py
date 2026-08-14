from dotenv import load_dotenv
from langchain_groq import ChatGroq

load_dotenv()


llm = ChatGroq(
    model="qwen/qwen3.6-27b",
    temperature=0,
    max_retries=2,
    reasoning_effort="none",
    reasoning_format="hidden",
)