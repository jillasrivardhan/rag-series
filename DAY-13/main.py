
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
    "Deep learning uses neural networks.",
    "Vector databases store numerical embeddings."
]

# Create vector database
vector_store = Chroma.from_texts(
    texts=documents,
    embedding=embeddings,
    collection_name="rag_retriever_demo",
    persist_directory="./retriever_db"
)

print("Vector database created successfully!")



# Convert vector store into a retriever
retriever = vector_store.as_retriever(
    search_type="similarity",
    search_kwargs={"k": 3}
)

# User query
query = "What is Retrieval Augmented Generation?"

# Retrieve relevant documents
results = retriever.invoke(query)

# Display results
for i, doc in enumerate(results):
    print(f"Document {i + 1}:")
    print(doc.page_content)
    print()
