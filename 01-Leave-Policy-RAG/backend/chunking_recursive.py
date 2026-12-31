import pymupdf
from pathlib import Path
from langchain_text_splitters import RecursiveCharacterTextSplitter


PDF_PATH = Path(__file__).parent / "documents" / "leave_policy.pdf"


# FUNCTION 1: Extract complete PDF text
def extract_pdf_text():

    full_text = ""

    with pymupdf.open(PDF_PATH) as document:

        for page in document:
            full_text += page.get_text() + "\n"

    return full_text


# FUNCTION 2: Existing fixed-size chunking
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


# FUNCTION 3: Extract PDF pages with metadata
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


# FUNCTION 4: Existing fixed-size chunks with metadata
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


# FUNCTION 5: NEW recursive chunking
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


# Run only when executed directly
if __name__ == "__main__":

    pages = extract_pdf_pages()

    # Existing fixed-size chunking
    fixed_chunks, fixed_metadata = create_chunks_with_metadata(pages)

    # New recursive chunking
    recursive_chunks, recursive_metadata = create_recursive_chunks(pages)

    print("\n========== COMPARISON ==========")

    print("Total PDF pages:", len(pages))

    print("Fixed-size chunks:", len(fixed_chunks))

    print("Recursive chunks:", len(recursive_chunks))

    print("\n========== RECURSIVE CHUNKS ==========")

    for i, (chunk, metadata) in enumerate(
        zip(recursive_chunks, recursive_metadata),
        start=1
    ):

        print(f"\n========== CHUNK {i} ==========")

        print("Text:")
        print(chunk)

        print("\nMetadata:")
        print(metadata)

        print("Characters:", len(chunk))




        # return chunks, metadatas
        # Automatically creates a tuple containing two lists.
        # It's equivalent to:
        # return (chunks, metadatas)
        # result = create_chunks_with_metadata(pages)
        # print(type(result))
        # output --> <class 'tuple'>
