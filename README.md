# 01 - Leave Policy RAG Assistant

Local RAG web app for answering employee leave policy questions using hybrid search (ChromaDB + BM25), FastAPI, React/Vite, and Ollama (`qwen2.5:3b`).

## 1. Prerequisites
- Python 3.12+
- Node.js 18+
- Ollama installed and running (`http://127.0.0.1:11434` shows `Ollama is running`)

## 2. One-Time Setup & Run

**Clone & pull model:**
```powershell
git clone https://github.com/AnuragDaCoder/AI-Engineering-Portfolio.git
cd AI-Engineering-Portfolio/01-Leave-Policy-RAG
ollama pull qwen2.5:3b
```


**Terminal 1 — Backend (`http://127.0.0.1:8000`):**
Run from `01-Leave-Policy-RAG`:
```powershell
python -m venv .venv
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
pip install -r backend/requirements.txt
python -m uvicorn backend.main:app --reload
```

**Terminal 2 — Frontend (`http://localhost:5173`):**
Run from `01-Leave-Policy-RAG/frontend`:
```powershell
npm install
npm run dev
```

## 3. Run Again Later
- **Terminal 1** (`01-Leave-Policy-RAG`): `.\.venv\Scripts\Activate.ps1` then `python -m uvicorn backend.main:app --reload`
- **Terminal 2** (`01-Leave-Policy-RAG/frontend`): `npm run dev`
- **Exit venv:** `deactivate`

## Notes
- Always run `uvicorn` from `01-Leave-Policy-RAG` (not `backend/`) so `backend.*` imports work.
- Verify API at `http://127.0.0.1:8000/docs` and model with `ollama list`.






## Detailed Reference Output

### 1. Activate Virtual Environment
```powershell
(.venv) PS ...\AI-Engineering-Portfolio\01-Leave-Policy-RAG> Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
(.venv) PS ...\AI-Engineering-Portfolio\01-Leave-Policy-RAG> .\.venv\Scripts\Activate.ps1
```

### 2. Ollama Is Running (`[http://127.0.0.1:11434](http://127.0.0.1:11434)`)
1. Go to [https://ollama.com/download](https://ollama.com/download), download the installer for Windows or macOS, and run it.
2. Pull the required model (one-time):
   ```powershell
   ollama pull qwen2.5:3b
   ```
   Verify with `ollama ls`:
   ```text
   (.venv) PS ...\AI-Engineering-Portfolio> ollama ls
   NAME          ID              SIZE      MODIFIED
   qwen2.5:3b    357c53fb659c    1.9 GB    5 days ago
   ```

### 3. Running Backend (`[http://127.0.0.1:8000](http://127.0.0.1:8000)`)
```text
(.venv) PS ...\AI-Engineering-Portfolio\01-Leave-Policy-RAG> python -m uvicorn backend.main:app --reload
INFO:     Will watch for changes in these directories: ['...\\AI-Engineering-Portfolio\\01-Leave-Policy-RAG']
INFO:     Uvicorn running on http://127.0.0.1:8000 (Press CTRL+C to quit)
INFO:     Started reloader process [11328] using WatchFiles
INFO:     Started server process [16712]
INFO:     Waiting for application startup.
INFO:     Application startup complete.
```

### 4. Running Frontend (`http://localhost:5173/`)
```text
(.venv) PS ...\AI-Engineering-Portfolio\01-Leave-Policy-RAG\frontend> npm run dev

> frontend@0.0.0 dev
> vite

  VITE v8.4.6  ready in 3360 ms

  ➜  Local:   http://localhost:5173/
  ➜  Network: use --host to expose
  ➜  press h + enter to show help
```



