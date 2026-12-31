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

    # STEP 1: Load embedding model
    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )

    # STEP 2: Create semantic splitter
    splitter = SemanticChunker(
        embeddings=embeddings,
        breakpoint_threshold_type="percentile",
        breakpoint_threshold_amount=95
    )

    # STEP 3: Create empty lists
    chunks = []
    metadatas = []

    # STEP 4: Process each PDF page
    for page in pages:

        # STEP 5: Split text based on semantic similarity
        page_chunks = splitter.split_text(page["text"])

        # STEP 6: Store chunks and metadata
        for chunk in page_chunks:

            chunks.append(chunk)

            metadatas.append({
                "source": page["source"],
                "page": page["page"]
            })

    # STEP 7: Return two lists as a tuple
    return chunks, metadatas


# ============================================================
# MAIN: Compare all three chunking techniques
# ============================================================

if __name__ == "__main__":

    # Extract PDF pages
    pages = extract_pdf_pages()

    print("\nPDF pages extracted:", len(pages))

    # METHOD 1: Fixed-size chunking
    fixed_chunks, fixed_metadata = create_chunks_with_metadata(pages)

    # METHOD 2: Recursive chunking
    recursive_chunks, recursive_metadata = create_recursive_chunks(pages)

    # METHOD 3: Semantic chunking
    semantic_chunks, semantic_metadata = create_semantic_chunks(pages)

    # Display comparison
    print("\n========== CHUNKING COMPARISON ==========")

    print("Fixed-size chunks:", len(fixed_chunks))
    print("Recursive chunks:", len(recursive_chunks))
    print("Semantic chunks:", len(semantic_chunks))

    # Display semantic chunks
    print("\n========== SEMANTIC CHUNKS ==========")

    for i, (chunk, metadata) in enumerate(
        zip(semantic_chunks, semantic_metadata),
        start=1
    ):

        print(f"\n========== SEMANTIC CHUNK {i} ==========")

        print("\nTEXT:")
        print(chunk)

        print("\nMETADATA:")
        print(metadata)

        print("\nCHARACTERS:")
        print(len(chunk))


#What is HuggingFaceEmbeddings?
# It's a LangChain wrapper that allows us to use an embedding model from Hugging Face.
# What is all-MiniLM-L6-v2?
# It's a sentence embedding model.
# It converts text into numerical vectors.
# example 
# Employees receive 12 casual leaves.

# Becomes something conceptually like:
# [0.12, -0.45, 0.78, 0.23, ...]
# The real model generates 384-dimensional embeddings.
# Why do we need embeddings?

# Because semantic chunking compares the meanings of neighboring sentences or sentence groups.

# Without embeddings, it cannot calculate semantic similarity using this approach.