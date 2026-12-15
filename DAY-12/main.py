

from langchain_chroma import Chroma
from langchain_ollama import OllamaEmbeddings

# Initialize embedding model
embeddings = OllamaEmbeddings(
    model="nomic-embed-text"
)

# Sample documents
documents = [
    "Python is a programming language.",
    "Machine learning is a branch of artificial intelligence.",
    "RAG combines information retrieval with language models.",
    "Deep learning uses neural networks."
]

# Create vector database
vector_store = Chroma.from_texts(
    texts=documents,
    embedding=embeddings,
    collection_name="rag_learning",
    persist_directory="./chroma_db"
)

print("Documents stored successfully!")


# --------------------------------
# RETRIEVAL PIPELINE
# --------------------------------

# User query
query = "What is RAG?"

# Perform similarity search
results = vector_store.similarity_search(
    query,
    k=2
)

# Display retrieved documents
for i, document in enumerate(results):

    print(f"Result {i + 1}:")
    print(document.page_content)
    print("Metadata:", document.metadata)
    print()


# --------------------------------
# OPTIONAL: Retrieve with scores
# --------------------------------

# results = vector_store.similarity_search_with_score(
#     "What is RAG?",
#     k=3
# )

# for document, score in results:
#     print("Content:", document.page_content)
#     print("Distance:", score)