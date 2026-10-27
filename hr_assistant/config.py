import os
from dotenv import load_dotenv

load_dotenv()

#ENV VARIABLES
GROQ_API_KEY = os.getenv("GROQ_API_KEY")
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")


#GUARD MODEL NAME
GUARD_MODEL_NAME = "openai/gpt-oss-safeguard-20b"

#TRACING
LANGSMITH_TRACING = os.getenv("LANGSMITH_TRACING", "false")
LANGSMITH_ENDPOINT = os.getenv("LANGSMITH_ENDPOINT")
LANGSMITH_API_KEY = os.getenv("LANGSMITH_API_KEY")
LANGSMITH_PROJECT = os.getenv("LANGSMITH_PROJECT") 

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

#define path - data
DATA_FILE_PATH = os.path.join(BASE_DIR, "data", "hr_policy.txt")

#vector stores
FAISS_PATH = os.path.join(BASE_DIR, "data", "faiss_index")

#models
#llm and embeding model 3,072 dimensions
LLM_MODEL_NAME = "openai/gpt-oss-20b"
EMBEDDING_MODEL_NAME = "gemini-embedding-001"

## CHUNK / TEXT SPLITTING CONFIG 

CHUNK_SIZE = 2000
CHUNK_OVERLAP = 200

# RETRIVAL RESULTS 
TOP_K_RESULTS = 4


## SYSTEM INSTRUCTIONS 

SYSTEM_PROMPT = (
    "You are a friendly HR assistant. Always use the search_hr_policy tool to look up "
    "facts before answering. If the answer isn't in the search results, say you don't know "
    "instead of guessing."
)


def check_api_keys() -> None:
    """Stop early with a clear message if a required API key is missing."""
    if not GROQ_API_KEY:
        raise ValueError("Missing GROQ_API_KEY. Please add it to your .env file.")
    if not GEMINI_API_KEY:
        raise ValueError("Missing GEMINI_API_KEY. Please add it to your .env file.")


def check_langsmith_tracing() -> None:
    """Check and log warnings if LangSmith tracing is enabled but missing credentials."""
    if LANGSMITH_TRACING.lower() == "true" and not LANGSMITH_API_KEY:
        print("Warning: LANGSMITH_TRACING is enabled, but LANGSMITH_API_KEY is missing.")
   