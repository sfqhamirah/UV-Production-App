# 🧠 RAG PDF Assistant

A local **Retrieval-Augmented Generation (RAG)** app that lets you upload PDFs and ask questions about them. Built with FastAPI, Qdrant, Streamlit, Inngest, and Groq LLM.

---

## ✨ Features

- 📄 Upload any PDF and have it automatically chunked & embedded
- 💬 Ask questions in a chat UI — get answers from your own documents
- ⚡ Event-driven pipeline via Inngest (observable, retryable)
- 🔍 Vector search with Qdrant (cosine similarity)
- 🤖 Answers powered by Groq (llama-3.3-70b-versatile)
- 🚀 Fast dependency management with uv

---

## 🏗️ Architecture

```
PDF Upload (Streamlit)
  → rag/ingest_pdf event (Inngest)
    → load_and_chunk_pdf()       [llama_index PDFReader]
    → embed_texts()              [BAAI/bge-small-en]
    → QdrantStorage.upsert()     [vector store]

User Question (Streamlit)
  → rag/query_pdf event (Inngest)
    → embed_texts([question])
    → QdrantStorage.search()     [top-k similarity]
    → Groq LLM                   [generate answer]
    → return { answer, sources }
```

---

## 🛠️ Tech Stack

| Layer | Tool |
|-------|------|
| Backend API | FastAPI |
| Job Orchestration | Inngest |
| Vector Database | Qdrant (Docker) |
| Embedding Model | BAAI/bge-small-en (384-dim) |
| LLM | Groq — llama-3.3-70b-versatile |
| PDF Parsing | llama_index PDFReader |
| Chunking | SentenceSplitter (chunk=1000, overlap=200) |
| Frontend | Streamlit |
| Package Manager | uv |
| Container | Docker |

---

## 📁 Project Structure

```
UVProductionApp/
├── main.py              # FastAPI app + Inngest functions
├── vector_db.py         # QdrantStorage class
├── data_loader.py       # PDF loading, chunking & embedding
├── custom_types.py      # Pydantic models
├── llm.py               # Groq LLM helper
├── streamlit_app.py     # Streamlit frontend
├── .env                 # Environment variables (not committed)
├── uploads/             # Temp PDF storage (auto-created)
├── qdrant_storage/      # Qdrant persistent data (Docker volume)
├── pyproject.toml       # uv project config
└── uv.lock              # uv lockfile
```

---

## 🚀 Getting Started

### Prerequisites

- [uv](https://docs.astral.sh/uv/) — Python package manager
- [Docker Desktop](https://www.docker.com/products/docker-desktop/) — for Qdrant
- [Node.js](https://nodejs.org/) — for Inngest CLI
- [Groq API Key](https://console.groq.com/) — free tier available

### 1. Clone the repo

```bash
git clone https://github.com/YOUR_USERNAME/YOUR_REPO_NAME.git
cd YOUR_REPO_NAME
```

### 2. Install dependencies

```bash
uv sync
```

### 3. Set up environment variables

Create a `.env` file in the root directory:

```env
GROQ_API_KEY=your_groq_api_key_here
```

### 4. Start all services (4 terminals)

**Terminal 1 — FastAPI backend**
```bash
uvicorn main:app --reload
```

**Terminal 2 — Inngest dev server**
```bash
npx inngest-cli dev -u http://127.0.0.1:8000/api/inngest
```

**Terminal 3 — Qdrant (first time)**
```bash
docker run -d --name qdrant-db -p 6333:6333 -v ${PWD}/qdrant_storage:/qdrant/storage qdrant/qdrant
```

> After first run, use `docker start qdrant-db` to restart.

**Terminal 4 — Streamlit UI**
```bash
uv run streamlit run streamlit_app.py
```

### 5. Open the app

Go to **http://localhost:8501** in your browser.

---

## 📖 How to Use

1. **Upload a PDF** using the uploader at the top of the page
2. Wait for the **"Triggered ingestion"** success message
3. **Ask a question** in the form below
4. Get an answer with sources cited

---

## 🔧 Useful URLs

| Service | URL |
|---------|-----|
| Streamlit UI | http://localhost:8501 |
| FastAPI docs | http://localhost:8000/docs |
| Inngest dashboard | http://localhost:8288 |
| Qdrant dashboard | http://localhost:6333/dashboard |

---

## ⚠️ Important Notes

- Always upload PDFs **through the Streamlit UI** — copying files manually to `/uploads` will NOT work (vectors won't be created in Qdrant)
- The ingest function has a **rate limit of 1 per 4 hours per PDF** (configurable in `main.py`)
- First run will download the embedding model (~130MB)

---

## 🐛 Troubleshooting

| Error | Fix |
|-------|-----|
| `TimeoutError: last status: None` | Make sure Terminal 1 (uvicorn) and Terminal 2 (inngest-cli) are running |
| `TimeoutError: last status: Running` | Check Groq API key in `.env` |
| `docker: cannot find pipe` | Open Docker Desktop and wait for it to fully load |
| `Connection refused localhost:6333` | Run `docker start qdrant-db` |
| `ModuleNotFoundError` | Run `uv sync` |

---

## 📄 License

MIT License — feel free to use and modify.
