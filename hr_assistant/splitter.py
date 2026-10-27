
# """Step 2: chop the document into small, searchable chunks."""

# from langchain_text_splitters import RecursiveCharacterTextSplitter

# from hr_assistant import config 



# def split_into_chunks(documents):
#     """Split documents into small overlapping chunks."""
#     text_splitter = RecursiveCharacterTextSplitter(
#         chunk_size=config.CHUNK_SIZE,
#         chunk_overlap=config.CHUNK_OVERLAP,
#     )
#     chunks = text_splitter.split_documents(documents)
#     return chunks


"""Step 2: chop the document into small, searchable chunks."""

import re
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.documents import Document  # Important!
from hr_assistant import config
from hr_assistant.logger import get_logger

logger = get_logger(__name__)

def split_into_chunks(documents):
    """
    Split documents into small overlapping chunks.
    Uses structural pre-splitting (by 01, 02, 03...) to prevent section mixing.
    """
    # Combine all loaded documents into one string (since you have one .txt file)
    full_text = "\n\n".join([doc.page_content for doc in documents])
    
    # STEP 1: FORCE-SPLIT BY MAJOR SECTIONS (01 CODE OF CONDUCT, 04 LEAVE POLICY...)
    # Require uppercase letters so dates like "04 March" are not mistaken for section titles
    main_sections = re.split(r'(?=\n(?:0[1-9]|1[0-2])\s+[A-Z]{2,})', full_text)
    
    final_chunks = []
    
    # STEP 2: Configure your recursive splitter (using your exact config values)
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=config.CHUNK_SIZE,
        chunk_overlap=config.CHUNK_OVERLAP,
        separators=["\n\n", "\n", ". ", " ", ""],
        length_function=len,
    )
    logger.info(f"Splitting {len(documents)} documents into chunks...")
    for section in main_sections:
        if not section.strip():
            continue
        
        # Extract the Section Title (e.g., "04 LEAVE POLICY") for metadata
        header_match = re.search(r'((?:0[1-9]|1[0-2])\s+[A-Z\s,()-]+)\n', section)
        section_title = header_match.group(1).strip() if header_match else "General"
        
        # Split section into small chunks if larger than CHUNK_SIZE
        if len(section) <= config.CHUNK_SIZE:
            small_chunks = [section]
        else:
            small_chunks = text_splitter.split_text(section)
        
        for chunk_text in small_chunks:
            # Append as proper Document objects with metadata
            final_chunks.append(
                Document(
                    page_content=chunk_text,
                    metadata={
                        "section": section_title,
                        "source": "hr_policy.txt"
                    }
                )
            )
    
    return final_chunks