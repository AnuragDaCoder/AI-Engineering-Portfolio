from fastapi import FastAPI
#Imports the FastAPI class from the FastAPI library.

app = FastAPI()
#Creates our FastAPI application.


@app.get("/")
def home():
    return {"message": "Leave Policy RAG API is running!!!"}  #Returns a JSON response.

# STEP 1
# python --version
# Python 3.12.5

# STEP 2
# Check pip
# python -m pip --version
# pip 24.x from ...

# STEP 3
# Check installed Python versions
# py -0p
# -3.15  C:\Python315\python.exe
# -3.12  C:\Python312\python.exe


# STEP 4
# Create a Python Virtual Environment
# Why do we need this?
# A virtual environment keeps our project's Python packages separate from other projects.
# py -3.12 -m venv .venv
# py -3.12	-->Use Python 3.12
# -m venv	-->Create a virtual environment
# .venv	-->Name of the environment folder
# 📁 Leave Policy RAG Project
# └── 📁 .venv
# Important: This environment will use Python 3.12 even though Python 3.15 is your system default.
# venv creates an isolated environment for project dependencies

# ACTIVATE venv
# .\.venv\Scripts\Activate.ps1
# before - PS C:\Users\Anurag Nayak\Desktop\Leave Policy RAG Project>
# after - (.venv) PS C:\Users\Anurag Nayak\Desktop\Leave Policy RAG Project>
# Notice the (.venv) at the beginning.
# ✅ This means your virtual environment is active.
# Before activation: python --version --> Python 3.15
# After activation: python --version --> Python 3.12.x
# Because the virtual environment was created using Python 3.12.

# STEP 5
# python -m pip --version
# pip 26.3 from C:\Users\Anurag Nayak\AppData\Local\Programs\Python\Python315\Lib\site-packages\pip (python 3.15)

# MEANING
# pip	-->Python's package installer
# 26.3	-->Your installed pip version
# C:\Users\Anurag Nayak\... -->	Location where pip is installed
# Python315	-->Python 3.15 installation folder
# Lib\site-packages	-->Folder containing installed Python packages
# (python 3.15) -->	Python version associated with pip
# pip is like an app store for Python.
# For example, our RAG project will need FastAPI.
# python -m pip install fastapi
# Similarly, we'll eventually install ChromaDB and other libraries.



# Our RAG project will require Python libraries like:
# FastAPI
# ChromaDB
# Ollama integration


#FAST API
# FastAPI: For creating our backend APIs.
#FastAPI is a Python framework used to build APIs.
# Uvicorn: The server that will run our FastAPI application.
# This creates an API endpoint.
# @app.get means respond to HTTP GET requests.
# / represents the root URL.
# def home():
# Defines a Python function named home.


#python -m uvicorn backend.main:app --reload
#python -m uvicorn -->Starts the Uvicorn server
#backend.main --> Finds main.py inside backend
#:app --> Uses the FastAPI application named app
#--reload -->Automatically restarts when code changes





# React sends a question to our backend.
# FastAPI receives the question.
# Our backend searches the Leave Policy PDF using ChromaDB.
# Ollama generates an answer.
# FastAPI sends the answer back to React.


#What is Swagger UI?
# FastAPI automatically generates interactive API documentation.
# It allows us to:
# See all available API endpoints.
# Test APIs directly from the browser.
# Send requests.
# View responses.

# We don't need React yet to test our backend.