

from langchain_ollama import OllamaEmbeddings

# Initialize embedding model
embeddings = OllamaEmbeddings(
    model="nomic-embed-text"
)

# Convert text into embeddings
text = "Python is a programming language."

vector = embeddings.embed_query(text)

print("Generated Vector:")
print(vector[:10])

print("Vector Dimensions:")
print(len(vector))

# -------------------------------------------------
# MULTIPLE DOCUMENTS
# -------------------------------------------------


from langchain_ollama import OllamaEmbeddings

embeddings = OllamaEmbeddings(
    model="nomic-embed-text"
)

documents = [
    "Python is a programming language.",
    "Machine learning is a branch of AI.",
    "RAG combines retrieval and generation.",
    "Deep learning uses neural networks."
]

vectors = embeddings.embed_documents(documents)

for i, vector in enumerate(vectors):

    print(f"Document {i + 1}")
    print("Embedding:", vector)
    print("Dimensions:", len(vector))
    print()
