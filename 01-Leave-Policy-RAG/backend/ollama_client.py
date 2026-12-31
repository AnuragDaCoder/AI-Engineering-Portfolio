import requests

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL_NAME = "qwen2.5:3b"


def generate_answer(question, context):

#a 
    prompt = f"""
You are an AI assistant that answers employee questions
based on the company's Leave Policy.

Use ONLY the provided context to answer the question.

If the answer is not available in the context,
say "I could not find this information in the Leave Policy."

Context:
{context}

Question:
{question}

Answer:
"""

    payload = {
        "model": MODEL_NAME,
        "prompt": prompt,
        "stream": False
    }

    response = requests.post(
        OLLAMA_URL,
        json=payload,
        timeout=120
    )

    response.raise_for_status()

    result = response.json()

    return result["response"] #G



#=========points to note===============
#Ollama Provides the API
# POST http://localhost:11434/api/generate
# /api/generate → Ollama's predefined endpoint.
# POST → HTTP method required by this endpoint.
# We didn't create this API. Ollama provides it.

#vector db
#croma db... pineconne..

#fast api --web api

#react -chatbot..