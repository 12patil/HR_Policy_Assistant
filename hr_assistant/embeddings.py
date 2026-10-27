"""Step 3: turn text into numbers (vectors) using Gemini embeddings."""


from langchain_google_genai import GoogleGenerativeAIEmbeddings
from hr_assistant import config

from hr_assistant.logger import get_logger

logger = get_logger(__name__)


def get_embeddings_model():
    """Return a Gemini embeddings model using the GEMINI_API_KEY from the environment."""
   
    
    logger.info(f"Using embeddings model: {config.EMBEDDING_MODEL_NAME}")
    # GoogleGenerativeAIEmbeddings automatically reads GOOGLE_API_KEY or GEMINI_API_KEY from env.
    # Since you have GEMINI_API_KEY in your .env, pass it explicitly to be safe.
    return GoogleGenerativeAIEmbeddings(
        model=config.EMBEDDING_MODEL_NAME,  # "gemini-embedding-001"
        google_api_key=config.GEMINI_API_KEY,  # Import this from config (or it auto-reads from env)
    )