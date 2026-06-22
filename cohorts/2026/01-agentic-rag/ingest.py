"""Data loading and index building for the Module 1 homework.

The knowledge base is the course lessons themselves, pulled straight from the
course repository with `gitsource` at a fixed commit so everyone works with the
exact same data.
"""

from gitsource import GithubRepositoryDataReader, chunk_documents
from minsearch import Index

# Pinned so everyone indexes the exact same lesson pages.
COMMIT_ID = "8c1834d"


def load_lessons(commit_id=COMMIT_ID):
    """Download the course lesson pages and return them as documents.

    Each document is a dict with at least `filename` and `content`.
    """
    reader = GithubRepositoryDataReader(
        repo_owner="DataTalksClub",
        repo_name="llm-zoomcamp",
        commit_id=commit_id,
        allowed_extensions={"md"},
        filename_filter=lambda path: "/lessons/" in path,
    )

    files = reader.read()

    documents = []
    for file in files:
        doc = file.parse()
        documents.append(doc)

    return documents


def build_index(documents):
    """Build a minsearch index over the documents.

    `content` is a text field (full-text searched) and `filename` is a keyword
    field. Works for both whole-page documents and chunks, since both carry
    `content` and `filename`.
    """
    index = Index(
        text_fields=["content"],
        keyword_fields=["filename"],
    )
    index.fit(documents)
    return index


def chunk_lessons(documents, size=2000, step=1000):
    """Split each lesson page into overlapping sliding-window chunks.

    A window of `size` characters slides across the page in steps of `step`
    characters. Each chunk keeps the original fields (`filename`) and adds
    `start` (offset in the page) and `content` (the chunk text).
    """
    return chunk_documents(documents, size=size, step=step)
