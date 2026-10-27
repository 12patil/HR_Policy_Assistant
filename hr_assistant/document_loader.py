"""Step 1: read the raw document from the data folder."""

# pyrefly: ignore [missing-import]
from langchain_community.document_loaders import TextLoader
from hr_assistant import config
from hr_assistant.logger import get_logger



def load_document(file_path: str = config.DATA_FILE_PATH):
    """Load a .txt file and return it as a list of LangChain Document objects."""
    logger = get_logger(__name__)
    logger.info(f"Loading document from {file_path}")
    loader = TextLoader(file_path, encoding="utf-8")
    documents = loader.load()
    logger.info(f"Loaded {len(documents)} documents from {file_path}")
    return documents