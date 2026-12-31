from fastapi import FastAPI
from pydantic import BaseModel

from backend.semantic_search import search_documents
from backend.ollama_client import generate_answer
from fastapi.middleware.cors import CORSMiddleware


app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=False,
    allow_methods=["GET", "POST"],
    allow_headers=["Content-Type"],
)



@app.get("/")
def home():
    return {
        "message": "Leave Policy RAG API is running"
    }


class QuestionRequest(BaseModel):
    question: str


@app.post("/ask")
def ask_question(request: QuestionRequest):

    # STEP 1: Receive employee question
    user_question = request.question

    # STEP 2: Retrieve relevant chunks from ChromaDB
    context = search_documents(user_question)

    # STEP 3: Generate answer using Ollama
    answer = generate_answer(
        user_question,
        context
    )

    # STEP 4: Return response
    return {
        "question": user_question,
        "answer": answer
    }

# python -m pip install pymupdf
# PyMuPDF is a Python library that helps us:
# Open PDF files.
# Read PDF pages.
# Extract text.
# Access page information.
# It can also work with images and other PDF elements.