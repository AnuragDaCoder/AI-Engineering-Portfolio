import chromadb
import re

from pathlib import Path
from rank_bm25 import BM25Okapi


# =====================================================
# STEP 1: Connect to ChromaDB
# =====================================================

db_path = Path(__file__).parent / "chroma_db"

client = chromadb.PersistentClient(
    path=str(db_path)
)


# =====================================================
# STEP 2: Get existing collection
# =====================================================

collection = client.get_collection(
    name="leave_policy"
)


# =====================================================
# STEP 3: Load all stored chunks for BM25
# =====================================================

stored_data = collection.get(
    include=["documents"]
)

all_ids = stored_data["ids"]
all_documents = stored_data["documents"]


# =====================================================
# STEP 4: Tokenization function
# =====================================================

def tokenize(text):

    return re.findall(r"\b\w+\b", text.lower())


# =====================================================
# STEP 5: Build BM25 index
# =====================================================

tokenized_documents = [
    tokenize(doc)
    for doc in all_documents
]

bm25 = BM25Okapi(tokenized_documents)


# =====================================================
# STEP 6: Reciprocal Rank Fusion
# =====================================================

def reciprocal_rank_fusion(
    semantic_ids,
    keyword_ids,
    k=60
):

    scores = {}

    # Semantic search rankings
    for rank, doc_id in enumerate(semantic_ids, start=1):

        scores[doc_id] = scores.get(doc_id, 0) + 1 / (k + rank)

    # Keyword search rankings
    for rank, doc_id in enumerate(keyword_ids, start=1):

        scores[doc_id] = scores.get(doc_id, 0) + 1 / (k + rank)

    # Sort by combined score
    ranked_ids = sorted(
        scores,
        key=scores.get,
        reverse=True
    )

    return ranked_ids


# =====================================================
# STEP 7: Hybrid search function
# =====================================================

def search_documents(question):

    # -----------------------------------------------
    # A. Semantic Search using ChromaDB
    # -----------------------------------------------

    semantic_results = collection.query(
        query_texts=[question],
        n_results=min(5, len(all_ids))
    )

    semantic_ids = semantic_results["ids"][0]


    # -----------------------------------------------
    # B. Keyword Search using BM25
    # -----------------------------------------------

    query_tokens = tokenize(question)

    keyword_scores = bm25.get_scores(query_tokens)

    keyword_ranked_indices = sorted(
        range(len(keyword_scores)),
        key=lambda i: keyword_scores[i],
        reverse=True
    )

    keyword_ids = [
        all_ids[i]
        for i in keyword_ranked_indices[:5]
    ]


    # -----------------------------------------------
    # C. Combine rankings using RRF
    # -----------------------------------------------

    final_ids = reciprocal_rank_fusion(
        semantic_ids,
        keyword_ids
    )


    # -----------------------------------------------
    # D. Retrieve top 3 chunks
    # -----------------------------------------------

    id_to_document = dict(
        zip(all_ids, all_documents)
    )

    top_documents = [
        id_to_document[doc_id]
        for doc_id in final_ids[:3]
    ]


    # -----------------------------------------------
    # E. Combine context for Ollama
    # -----------------------------------------------

    context = "\n\n".join(top_documents)

    return context