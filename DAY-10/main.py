
from langchain_text_splitters import RecursiveCharacterTextSplitter

text = """
Retrieval Augmented Generation (RAG) combines
information retrieval with large language models.

Chunking is an important part of RAG.
It divides large documents into smaller pieces.

These chunks are converted into embeddings
and stored in a vector database.
"""

splitter = RecursiveCharacterTextSplitter(
    chunk_size=100,
    chunk_overlap=20,
    separators=["\n\n", "\n", " ", ""]
)

chunks = splitter.split_text(text)

for i, chunk in enumerate(chunks):
    print(f"Chunk {i + 1}:\n{chunk}\n")

# ------------------------------------
# SENTENCE BASED SPLITTING
# ------------------------------------

import re

text = """
RAG combines retrieval and generation.
It retrieves relevant information.
The LLM uses that information to answer questions.
"""

sentences = re.split(r'(?<=[.!?])\s+', text.strip())

for i, sentence in enumerate(sentences):
    print(f"Chunk {i + 1}: {sentence}")


