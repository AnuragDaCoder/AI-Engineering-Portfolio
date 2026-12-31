# 01 - Leave Policy RAG Assistant

Local RAG web app for answering employee leave policy questions using hybrid search (ChromaDB + BM25), FastAPI, React/Vite, and Ollama (`qwen2.5:3b`).

## 1. Prerequisites
- Python 3.12+
- Node.js 18+
- Ollama installed and running (`http://127.0.0.1:11434` shows `Ollama is running`)

## 2. One-Time Setup & Run
- Download Ollama
- Go to [https://ollama.com/download](https://ollama.com/download), download the installer for Windows or macOS, and run it.
- ollama pull qwen2.5:3b
- ollama ls - Verify if ollama is running


## Terminal 1 - RUN BACKEND

Virtual Environment Setup
- python -m venv .venv
- PS ...\AI-Engineering-Portfolio\01-Leave-Policy-RAG> Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
- PS ...\AI-Engineering-Portfolio\01-Leave-Policy-RAG> .\.venv\Scripts\Activate.ps1     

Install 
- (.venv) PS ...\AI-Engineering-Portfolio\01-Leave-Policy-RAG> pip install -r backend\requirements.txt     

Push to Vector DB
- (.venv) PS ...\AI-Engineering-Portfolio\01-Leave-Policy-RAG> python backend\store_embeddings.py

Run the backend
- (.venv) PS ...\AI-Engineering-Portfolio\01-Leave-Policy-RAG> python -m uvicorn backend.main:app --reload                                                              
- Uvicorn running on http://127.0.0.1:8000


## Terminal 2 - RUN FE
- no need of virtual env for FE
- PS ...\AI-Engineering-Portfolio\01-Leave-Policy-RAG\frontend>Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
- npm i
- PS ...\AI-Engineering-Portfolio\01-Leave-Policy-RAG\frontend> npm run dev
- Local:   http://localhost:5173/






