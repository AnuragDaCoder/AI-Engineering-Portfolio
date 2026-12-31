import chromadb
from pathlib import Path


# STEP 1: Connect to ChromaDB
db_path = Path(__file__).parent / "chroma_db"

client = chromadb.PersistentClient(
    path=str(db_path)
)


# STEP 2: Get existing collection
collection = client.get_collection(
    name="leave_policy"
)


# STEP 3: Reusable semantic search function
def search_documents(question):

#7 chunks...7 embeddings..
#casual leave... [1.2,5.6...]... [] [] [] [].. 2nd chunk 4th chunk
    results = collection.query(
        query_texts=[question],
        n_results=2
    )

    documents = results["documents"][0] #2nd chunk

    context = "\n\n".join(documents)

    return context