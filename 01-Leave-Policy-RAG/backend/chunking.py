import pymupdf
from pathlib import Path

from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_experimental.text_splitter import SemanticChunker
from langchain_huggingface import HuggingFaceEmbeddings


# PDF location
PDF_PATH = Path(__file__).parent / "documents" / "leave_policy.pdf"


# ============================================================
# FUNCTION 1: Extract complete PDF text
# ============================================================

def extract_pdf_text():

    full_text = ""

    with pymupdf.open(PDF_PATH) as document:

        for page in document:
            full_text += page.get_text() + "\n"

    return full_text


# ============================================================
# FUNCTION 2: Fixed-size chunking with overlap
# ============================================================

def create_chunks(text, chunk_size=500, overlap=100):

    if chunk_size <= 0 or overlap < 0 or overlap >= chunk_size:
        raise ValueError("Invalid chunk size or overlap")

    chunks = []
    start = 0

    while start < len(text):

        end = start + chunk_size

        chunk = text[start:end]

        chunks.append(chunk)

        if end >= len(text):
            break

        start += chunk_size - overlap

    return chunks


# ============================================================
# FUNCTION 3: Extract PDF pages with metadata
# ============================================================

def extract_pdf_pages():

    pages = []

    with pymupdf.open(PDF_PATH) as document:

        for page_number, page in enumerate(document, start=1):

            text = page.get_text()

            if text.strip():

                pages.append({
                    "text": text,
                    "page": page_number,
                    "source": PDF_PATH.name
                })

    return pages


# ============================================================
# FUNCTION 4: Fixed-size chunks with metadata
# ============================================================

def create_chunks_with_metadata(
    pages,
    chunk_size=500,
    overlap=100
):

    chunks = []
    metadatas = []

    for page in pages:

        page_chunks = create_chunks(
            page["text"],
            chunk_size=chunk_size,
            overlap=overlap
        )

        for chunk in page_chunks:

            chunks.append(chunk)

            metadatas.append({
                "source": page["source"],
                "page": page["page"]
            })

    return chunks, metadatas


# ============================================================
# FUNCTION 5: Recursive chunking with metadata
# ============================================================

def create_recursive_chunks(
    pages,
    chunk_size=500,
    overlap=100
):

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=chunk_size,
        chunk_overlap=overlap,
        separators=["\n\n", "\n", " ", ""]
    )

    chunks = []
    metadatas = []

    for page in pages:

        page_chunks = splitter.split_text(page["text"])

        for chunk in page_chunks:

            chunks.append(chunk)

            metadatas.append({
                "source": page["source"],
                "page": page["page"]
            })

    return chunks, metadatas


# ============================================================
# FUNCTION 6: Semantic chunking with metadata
# ============================================================

def create_semantic_chunks(pages):

    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )

    splitter = SemanticChunker(
        embeddings=embeddings,
        breakpoint_threshold_type="percentile",
        breakpoint_threshold_amount=95
    )

    chunks = []
    metadatas = []

    for page in pages:

        page_chunks = splitter.split_text(page["text"])

        for chunk in page_chunks:

            chunks.append(chunk)

            metadatas.append({
                "source": page["source"],
                "page": page["page"]
            })

    return chunks, metadatas


# ============================================================
# FUNCTION 7: Parent-Child Chunking
# ============================================================

def create_parent_child_chunks(
    pages,
    parent_size=1000,
    child_size=200,
    parent_overlap=100,
    child_overlap=40
):

    # STEP 1: Parent splitter
    parent_splitter = RecursiveCharacterTextSplitter(
        chunk_size=parent_size,
        chunk_overlap=parent_overlap,
        separators=["\n\n", "\n", " ", ""]
    )

    # STEP 2: Child splitter
    child_splitter = RecursiveCharacterTextSplitter(
        chunk_size=child_size,
        chunk_overlap=child_overlap,
        separators=["\n\n", "\n", " ", ""]
    )

    # STEP 3: Storage containers
    parents = {}
    children = []

    parent_counter = 0
    child_counter = 0

    # STEP 4: Process each PDF page
    for page in pages:

        # STEP 5: Create parent chunks
        parent_chunks = parent_splitter.split_text(page["text"])

        # STEP 6: Process each parent
        for parent_text in parent_chunks:

            parent_id = f"parent_{parent_counter}"

            parents[parent_id] = {
                "text": parent_text,
                "source": page["source"],
                "page": page["page"]
            }

            # STEP 7: Create child chunks
            child_chunks = child_splitter.split_text(parent_text)

            # STEP 8: Store children
            for child_text in child_chunks:

                child_id = f"child_{child_counter}"

                children.append({
                    "child_id": child_id,
                    "text": child_text,
                    "parent_id": parent_id,
                    "source": page["source"],
                    "page": page["page"]
                })

                child_counter += 1

            parent_counter += 1

    return parents, children


# ============================================================
# MAIN: Test Parent-Child Chunking
# ============================================================

if __name__ == "__main__":

    # Extract PDF pages
    pages = extract_pdf_pages()

    print("\nPDF pages extracted:", len(pages))

    # Create parent-child chunks
    parents, children = create_parent_child_chunks(pages)

    print("\n========== PARENT-CHILD CHUNKING ==========")

    print("Total parents:", len(parents))
    print("Total children:", len(children))

    # Display all parents
    print("\n========== PARENT CHUNKS ==========")

    for parent_id, parent_data in parents.items():

        print(f"\n========== {parent_id} ==========")

        print("TEXT:")
        print(parent_data["text"])

        print("\nSOURCE:", parent_data["source"])
        print("PAGE:", parent_data["page"])
        print("CHARACTERS:", len(parent_data["text"]))

    # Display all children
    print("\n========== CHILD CHUNKS ==========")

    for child in children:

        print(f"\n========== {child['child_id']} ==========")

        print("TEXT:")
        print(child["text"])

        print("\nPARENT ID:", child["parent_id"])
        print("SOURCE:", child["source"])
        print("PAGE:", child["page"])
        print("CHARACTERS:", len(child["text"]))

#What is HuggingFaceEmbeddings?
#Children are for SEARCH.
# Parents are for CONTEXT.
# LLM is for ANSWERING.
# How does it work?
# Extract text from the PDF.
# Create large parent chunks.
# Split each parent into smaller child chunks.
# Generate embeddings for child chunks.
# Store child vectors in ChromaDB.
# Store a parent ID with every child.
# Search child vectors when a question arrives.
# Retrieve the corresponding parent text.
# Send parent text to Ollama.

# child
# {
#     "id": "child_1",
#     "document": "Unused casual leave cannot be carried forward.",
#     "metadata": {
#         "parent_id": "parent_1",
#         "page": 1
#     }
# }

# parent
# {
#     "id": "parent_1",
#     "document": "Complete Casual Leave Policy section..."
# }
# }
# The parent text must be stored somewhere accessible, 
# such as a separate ChromaDB collection or document store.


# 3. When a question arrives
# Suppose:
# Can I carry forward casual leave?
# Generate the question embedding.
# Search child embeddings in ChromaDB.
# Find matching child_6.
# Read its parent_id = "parent_5".
# Fetch Parent 5's original text.
# Send the parent text along with the user's question to Ollama.
# Ollama generates the answer.