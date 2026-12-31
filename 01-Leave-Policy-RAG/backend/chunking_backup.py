import pymupdf
from pathlib import Path

pdf_path = Path(__file__).parent / "documents" / "leave_policy.pdf"

# Extract text from all pages
# pymupdf.open() opens the PDF.
# pdf_path tells Python where the PDF is located.


# document stores the opened PDF object.
# Iteration 1:
# Reads the entire text from Page 1.
# Appends it to full_text.
# Iteration 2:
# Reads the entire text from Page 2.
# Appends it to the existing full_text.
# Iteration 3 (if present):
# Reads the entire text from Page 3.
# Appends it to the existing full_text.

document = pymupdf.open(pdf_path)

full_text = ""

for page in document:
    full_text += page.get_text() + "\n"

document.close()


# Function to split text into chunks
def create_chunks(text, chunk_size=500, overlap=100):

    chunks = []

    start = 0

    while start < len(text):

        end = start + chunk_size

        chunk = text[start:end]

        chunks.append(chunk)

        start += chunk_size - overlap

    return chunks


# Create chunks
chunks = create_chunks(full_text)

print("Total chunks created:", len(chunks))

for index, chunk in enumerate(chunks, start=1):

    print(f"\n--- CHUNK {index} ---")
    print(chunk)



# import pymupdf
# Purpose: Allows Python to open PDF files and extract their contents.

# from pathlib import Path
# This imports Python's built-in Path class.
# Purpose: Helps us work with file and folder paths.
# Instead of manually writing:"C:/Users/Anurag/Desktop/..."

# Locate Our PDF
# pdf_path = Path(__file__).parent / "documents" / "leave_policy.pdf"
# __file__  --> backend/chunking.py
# A special Python variable containing the path of the currently executing Python file.
# backend/chunking.py

# Path(__file__)
# Converts the file path into a Path object.

# .parent -->backend/
# Returns the directory containing that file.

# Appends the documents folder + "leave_policy.pdf"
# final -->backend/documents/leave_policy.pdf



# An embedding is a numerical representation of text.
# Imagine our PDF contains:
# Employees receive 12 casual leaves annually.
# An embedding model converts that sentence into a list of numbers.
# For example:
# [0.12, -0.45, 0.87, 0.23, -0.61]

# These are illustrative numbers, not actual embedding values.
# Real embedding models typically generate vectors with hundreds or thousands of dimensions.


# 🧠 2. How does this help our RAG application?
# Imagine our Leave Policy PDF contains:
# Employees are entitled to 12 casual leave days annually.
# But the employee asks:
# How many days can I take off casually?
# Notice that the wording is different.
# A traditional keyword search might struggle.

# But an embedding model can represent both sentences in a way that captures 
# their related meaning.
# This helps us retrieve relevant information.


# Where Did ChromaDB Get Installed?
# python -m pip install chromadb
# Leave Policy RAG Project/
# │
# └── .venv/
#     └── Lib/
#         └── site-packages/
#             └── chromadb/
# This is the Python library, not our actual database data.
# Think of it as installing the software needed to create and interact with ChromaDB.

# ChromaDB = Vector database system
# ChromaDB Python library = Lets Python create, store, and query vector data
# chroma_db/ folder = Where our persistent database files will be stored

# When we run:
# python -m pip install chromadb
# We're installing the ChromaDB software package into our Python environment.
# Then:
# import chromadb

# client = chromadb.PersistentClient(
#     path="./chroma_db"
# )

# We create a client that manages a persistent vector database at the specified location.

# No separate database server is required for this embedded setup.

# ChromaDB is a vector database that we can run directly inside our Python application, without installing a separate server like SQL Server.

# ChromaDB -->Vector database system
# chromadb Python package -->Provides the database engine and Python API
# PersistentClient -->Creates/connects to a local persistent database
# Collection -->Organizes stored vectors and documents
# Embeddings -->Numerical representations of text