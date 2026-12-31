from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()


@app.get("/")
def home():
    return {"message": "Leave Policy RAG API is running"}


class QuestionRequest(BaseModel):
    question: str


@app.post("/ask")
def ask_question(request: QuestionRequest):

    user_question = request.question

    return {
        "question": user_question,
        "answer": "RAG functionality will be added soon"
    }


# Pydantic helps validate incoming data.
# For example, our API expects a question containing text.


# class QuestionRequest(BaseModel):
#     question: str
#     This tells FastAPI:
# Every request to our /ask endpoint must contain a question field with a string value.