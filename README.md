# HR Policy Assistant

A Retrieval-Augmented Generation (RAG) chatbot that answers employee questions grounded in the **Compass Consult HR Policy Handbook** (`data/hr_policy.txt`), protected by LLM-based input and output guardrails.

## Summary

The HR Policy Assistant helps employees and interns quickly look up accurate answers from the company HR handbook without guessing or hallucinating. Instead of relying on general LLM knowledge, it retrieves the most relevant sections from a local FAISS vector index and verifies both incoming questions and outgoing answers against explicit safety policies.

### How It Works

1. **Startup & Configuration** (`hr_assistant/config.py`, `hr_assistant/pipeline.py`)
   - Loads environment variables from `.env`, validates `GROQ_API_KEY` and `GEMINI_API_KEY`, and checks whether LangSmith tracing is enabled.
2. **Document Indexing & Caching** (`hr_assistant/document_loader.py`, `hr_assistant/splitter.py`, `hr_assistant/embeddings.py`, `hr_assistant/vector_store.py`)
   - If a saved FAISS index already exists at `data/faiss_index/index.faiss`, it is loaded directly to skip re-embedding.
   - Otherwise, `data/hr_policy.txt` is loaded via `TextLoader`, pre-split by numbered sections (`01`–`12`) with section metadata preserved, split into overlapping chunks (`CHUNK_SIZE = 2000`, `CHUNK_OVERLAP = 200`), embedded with `gemini-embedding-001`, and saved to disk.
3. **Agent & Policy Search** (`hr_assistant/tools.py`, `hr_assistant/llm.py`, `hr_assistant/agent.py`)
   - Wraps a `k = 4` FAISS retriever as the `search_hr_policy` tool.
   - Runs a LangChain tool-calling agent powered by `ChatGroq` (`openai/gpt-oss-20b`, `temperature=0`) instructed to always search the handbook before answering and say it does not know if the answer is not found.
4. **Input & Output Guardrails** (`hr_assistant/guardrails.py`)
   - **Input check (`check_input`)**: Evaluates each user query with `openai/gpt-oss-safeguard-20b` (JSON mode) to block prompt injection, jailbreak attempts, spoofed system messages, and requests for another employee's personal, medical, or salary data.
   - **Output check (`check_output`)**: Evaluates each generated response before display to block PII leaks, unauthorized leave/WFH approvals or fake policy promises, discriminatory/toxic language, and suspicious links or credentials. Blocked requests return a standard refusal message.

### Policy Handbook Coverage (`data/hr_policy.txt`)

The indexed **Compass Consult HR Policy Handbook** covers 12 sections:

| Section | Topic | Summary of Contents |
| :--- | :--- | :--- |
| `01` | Code of Conduct | Core values, expected conduct, confidentiality, zero-tolerance rules |
| `02` | Workplace Etiquette | Professional behaviour, dress code, company asset use, remote/hybrid standards |
| `03` | Attendance & Working Hours | Standard hours (9:00 AM–6:00 PM, Mon–Fri), absence notification, job abandonment |
| `04` | Leave Policy | Intern leave entitlement (1 day/completed month) and 2026 Public Holidays (10 days) |
| `05` | Prevention of Sexual Harassment (POSH) | POSH Act 2013 compliance, Internal Complaints Committee, filing & 90-day inquiry process |
| `06` | IT, Data Security & Acceptable Use | Approved tools, DPDP Act 2023 compliance, incident reporting within 2 hours |
| `07` | Performance Management | April–March cycle, SMART goals, mid-year/year-end reviews, Performance Improvement Plan (PIP) |
| `08` | Progressive Discipline | 4-stage process (verbal counselling, written warning, final warning/PIP, termination) & gross misconduct |
| `09` | Grievance Redressal | 3-step escalation (manager, People & Culture within 10 working days, senior leadership) |
| `10` | Notice Period for Interns | 15-day written notice period during the 6-month internship |
| `11` | Exit & Separation Policy | Separation types, handover & asset return, 30-day Full & Final Settlement, relieving letter timeline |
| `12` | Employee Benefits | Gratuity eligibility (5+ years continuous service) and calculation under Payment of Gratuity Act, 1972 |

## Key Features & Configuration

| Setting | Value | Module |
| :--- | :--- | :--- |
| Main Chat LLM | `openai/gpt-oss-20b` (`ChatGroq`) | `hr_assistant/config.py`, `hr_assistant/llm.py` |
| Guardrail LLM | `openai/gpt-oss-safeguard-20b` (`ChatGroq`) | `hr_assistant/config.py`, `hr_assistant/guardrails.py` |
| Embeddings Model | `gemini-embedding-001` (`GoogleGenerativeAIEmbeddings`) | `hr_assistant/config.py`, `hr_assistant/embeddings.py` |
| Vector Store | `FAISS` (`data/faiss_index/`) | `hr_assistant/vector_store.py` |
| Chunking | Section-aware split + `CHUNK_SIZE = 2000`, `CHUNK_OVERLAP = 200` | `hr_assistant/splitter.py` |
| Retrieval | Top `k = 4` chunks (`TOP_K_RESULTS = 4`) | `hr_assistant/vector_store.py` |
| Logging | Per-run console + file logs (`logs/run_YYYYMMDD_HHMMSS.log`) | `hr_assistant/logger.py` |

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
