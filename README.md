# HR Policy Assistant

A Retrieval-Augmented Generation (RAG) chatbot that answers employee questions grounded in the **Compass Consult HR Policy Handbook** (`data/hr_policy.txt`), with LLM-based input and output guardrails.

## Features

- **Section-Aware Document Chunking**: Pre-splits the HR policy handbook by numbered sections (`01`–`12`) and preserves section metadata before applying `RecursiveCharacterTextSplitter`.
- **FAISS Vector Search**: Embeds chunks with Gemini embeddings (`gemini-embedding-001`) and persists a local FAISS index (`data/faiss_index/`) to avoid re-embedding on subsequent runs.
- **Tool-Calling Agent**: Uses LangChain (`create_agent`) with Groq (`openai/gpt-oss-20b`) and a `search_hr_policy` retrieval tool to answer policy questions without guessing.
- **Input & Output Guardrails**: Screens user prompts (for prompt injection and other-employee data requests) and assistant responses (for PII leaks, unauthorized policy promises, toxic language, and suspicious links/credentials) using `openai/gpt-oss-safeguard-20b`.
- **CLI & Streamlit UI**: Run interactively in the browser via Streamlit or execute demo queries from the command line.
- **Logging & Optional Tracing**: Writes per-run logs to `logs/run_YYYYMMDD_HHMMSS.log` and supports optional LangSmith tracing via environment variables.

## Project Structure

```text
HR Policy Assistant/
├── app.py                     # Streamlit chat web interface
├── main.py                    # CLI demo runner
├── requirements.txt           # Python dependencies
├── data/
│   ├── hr_policy.txt          # Source HR Policy Handbook
│   └── faiss_index/           # Saved FAISS index (index.faiss, index.pkl)
└── hr_assistant/
    ├── __init__.py
    ├── agent.py               # LangChain agent setup
    ├── config.py              # Model names, paths, chunking & prompt config
    ├── document_loader.py     # TextLoader wrapper
    ├── embeddings.py          # GoogleGenerativeAIEmbeddings setup
    ├── guardrails.py          # Input & output safety checks
    ├── llm.py                 # ChatGroq LLM setup
    ├── logger.py              # Shared file + console logging
    ├── pipeline.py            # End-to-end build_hr_assistant() and ask()
    ├── splitter.py            # Section-aware text splitter
    ├── tools.py               # search_hr_policy retriever tool
    ├── tracing.py             # LangSmith tracing status logger
    └── vector_store.py        # FAISS build, save, load, and retriever helpers
```

## Setup

1. **Create and activate a virtual environment**
   ```bash
   python -m venv venv
   # Windows
   venv\Scripts\activate
   # macOS / Linux
   source venv/bin/activate
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Configure environment variables**

   Create a `.env` file in the project root with the required API keys:
   ```env
   GROQ_API_KEY=your_groq_api_key
   GEMINI_API_KEY=your_gemini_api_key

   # Optional LangSmith tracing
   LANGSMITH_TRACING=false
   LANGSMITH_ENDPOINT=https://api.smith.langchain.com
   LANGSMITH_API_KEY=your_langsmith_api_key
   LANGSMITH_PROJECT=your_project_name
   ```

## Usage

### Streamlit Web App
```bash
streamlit run app.py
```

### CLI Demo
```bash
python main.py
```
