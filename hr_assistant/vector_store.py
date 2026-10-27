



# """Vector store management for saving and loading FAISS index."""

# # pyrefly: ignore [missing-import]
# from langchain_community.vectorstores import FAISS
# from hr_assistant import config


# def create_vector_store(docs, embeddings):
#     """Create a FAISS vector store from document chunks and embeddings."""
#     vector_store = FAISS.from_documents(docs, embeddings)
#     return vector_store


# def save_vector_store(vector_store, path: str = config.FAISS_PATH):
#     """Save the vector store to disk."""
#     vector_store.save_local(path)


# def load_vector_store(embeddings, path: str = config.FAISS_PATH):
#     """Load an existing FAISS vector store from disk."""
#     return FAISS.load_local(path, embeddings, allow_dangerous_deserialization=True)


# pyrefly: ignore [missing-import]
from langchain_community.vectorstores import FAISS
from hr_assistant.embeddings import get_embeddings_model

import os
from hr_assistant import config

from hr_assistant.logger import get_logger

logger = get_logger(__name__)


# build_vector_store

def build_vector_store(chunks):
    """Embed every chunk and build
    a searchable FAISS index in memory.""" 
    embeddings_model = get_embeddings_model()
    logger.info(f"Building vector store from {len(chunks)} chunks...")
    return FAISS.from_documents(chunks, embeddings_model)

## save vector store

def save_vector_store(vector_store, path: str = config.FAISS_PATH) ->None:
    """Save the FAISS index to disk
    so we don't have to rebuild it every time."""
    logger.info(f"Saving vector store to {path}...")
    vector_store.save_local(path)

def load_vector_store(path: str = config.FAISS_PATH):
    logger.info(f"Loading vector store from {path}...")
    """Load a previously saved FAISS index from disk."""
    embeddings_model = get_embeddings_model()
    # allow_dangerous_deserialization is safe here because we only ever load
    # an index that this same app created and saved.
    return FAISS.load_local(path, embeddings_model, allow_dangerous_deserialization=True)


def vector_store_exists(path: str = config.FAISS_PATH) -> bool:
    logger.info(f"Checking if vector store exists at {path}...")
    """Check if a saved FAISS index already exists on disk."""
    return os.path.exists(os.path.join(path, "index.faiss"))


def get_retriever(vector_store, k: int = config.TOP_K_RESULTS):
    """Turn a vector store into a retriever that
     returns the top-k matching chunks."""
    logger.info(f"Getting retriever with top {k} results...")
    return vector_store.as_retriever(search_kwargs={"k": k})

