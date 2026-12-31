import chromadb
from pathlib import Path

# Define database location
db_path = Path(__file__).parent / "chroma_db"

# Create a persistent ChromaDB client
client = chromadb.PersistentClient(
    path=str(db_path)
)

# Create or retrieve a collection
collection = client.get_or_create_collection(
    name="leave_policy"
)

print("ChromaDB initialized successfully!")
print("Collection name:", collection.name)
print("Total stored records:", collection.count())


# Import ChromaDB
# import chromadb
# Loads the ChromaDB library.


# Define Database Location
# Remember Path(__file__).parent?
# It points to our backend folder.
# So our database will be stored inside:
# backend/chroma_db/


# Create Persistent Client
# client = chromadb.PersistentClient(
#     path=str(db_path)
# )
# This creates or opens a local persistent ChromaDB database.
# Persistent means the stored data remains available after your Python program stops.




# Create Collection
# collection = client.get_or_create_collection(
#     name="leave_policy"
# )
# A collection is a logical grouping of vectors and associated documents.
# Think of it as somewhat similar to a table in SQL Server.
# get_or_create_collection() means:
# If the collection exists, retrieve it.
# Otherwise, create it.


# Count Records
# collection.count()
# Returns the number of records currently stored.
# Since we haven't inserted anything yet, we expect:


# (.venv) PS C:\Users\Anurag Nayak\Desktop\Leave Policy RAG Project> python backend/vector_store.py
# ChromaDB initialized successfully!
# Collection name: leave_policy
# Total stored records: 0


# backend/
# ├── main.py
# ├── pdf_reader.py
# ├── chunking.py
# ├── vector_store.py
# ├── documents/
# │   └── leave_policy.pdf
# └── chroma_db/
#     └── chroma.sqlite3


# 🧠 1. ChromaDB Uses SQLite Internally
# ChromaDB is a vector database system, but it uses other storage technologies internally.
# In our local persistent setup, ChromaDB uses SQLite to store information such as:

# Collection details
# Document metadata
# Database configuration
# Other internal records
# It also maintains structures for vector similarity search.
# So ChromaDB and SQLite aren't competing here. They're working together.


# Which Line Created chroma.sqlite3?
# client = chromadb.PersistentClient(
#     path=str(db_path)
# )


# db_path = Path(__file__).parent / "chroma_db"
# This tells Python where we want our database.
# In your project:
# backend/chroma_db/