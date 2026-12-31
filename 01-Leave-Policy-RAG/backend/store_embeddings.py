import chromadb
from pathlib import Path

from chunking import extract_pdf_text,extract_pdf_pages, create_chunks,create_chunks_with_metadata


# STEP 1: Extract text from PDF
text = extract_pdf_text()
pages = extract_pdf_pages()

print("PDF text extracted successfully!")


# STEP 2: Create chunks
# chunks = create_chunks(text)
chunks, metadatas = create_chunks_with_metadata(pages)

print("Total chunks created:", len(chunks))


# STEP 3: Define ChromaDB location
db_path = Path(__file__).parent / "chroma_db"


# STEP 4: Connect to ChromaDB
client = chromadb.PersistentClient(
    path=str(db_path)
)


# STEP 5: Get or create collection
collection = client.get_or_create_collection(
    name="leave_policy"
)


# STEP 6: Generate unique IDs
ids = [f"chunk_{i}" for i in range(len(chunks))]


# STEP 7: Store chunks and embeddings
collection.upsert(
    ids=ids,
    documents=chunks,
    metadatas=metadatas
)

print("\nChunks stored successfully!")
print("Total records:", collection.count())


# STEP 8: Retrieve ALL stored chunks and embeddings
result = collection.get(
   include=["documents", "embeddings", "metadatas"]
)


# STEP 9: Loop through every stored record
for i in range(len(result["ids"])):

    print("\n========================================")

    print("CHUNK ID:", result["ids"][i])

    print("\nORIGINAL TEXT:")
    print(result["documents"][i])

    print("\nEMBEDDING VECTOR:")
    print(result["embeddings"][i])

    print("\nVECTOR DIMENSIONS:")
    print(len(result["embeddings"][i]))

    print("========================================")




    