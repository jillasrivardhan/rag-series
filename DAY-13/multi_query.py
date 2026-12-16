
from langchain_chroma import Chroma
from langchain_ollama import OllamaEmbeddings
from langchain_core.documents import Document

embeddings = OllamaEmbeddings(
    model="nomic-embed-text"
)

docs = [
    Document(
        page_content="RAG uses embeddings for semantic search.",
        metadata={"topic": "RAG"}
    ),
    Document(
        page_content="Python supports object-oriented programming.",
        metadata={"topic": "Python"}
    ),
    Document(
        page_content="Vector databases store embeddings.",
        metadata={"topic": "RAG"}
    )
]

vector_store = Chroma.from_documents(
    documents=docs,
    embedding=embeddings,
    collection_name="metadata_demo"
)

retriever = vector_store.as_retriever(
    search_type="similarity",
    search_kwargs={
        "k": 3,
        "filter": {"topic": "RAG"}
    }
)

results = retriever.invoke("Explain embeddings")

for doc in results:
    print(doc.page_content)
    print(doc.metadata)
