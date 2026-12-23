from typing import TypedDict
from langchain_core.documents import Document

from langchain_ollama import ChatOllama
from langchain_chroma import Chroma
from langchain_ollama import OllamaEmbeddings

class RAGState(TypedDict):

    question: str

    documents: list[Document]

    answer: str

    retry_count: int

    retrieval_status: str


embeddings = OllamaEmbeddings(
    model="nomic-embed-text"
)

vector_store = Chroma(
    collection_name="rag_collection",
    embedding_function=embeddings,
    persist_directory="./chroma_db"
)

retriever = vector_store.as_retriever(
    search_kwargs={"k": 5}
)

llm = ChatOllama(
    model="qwen2.5:3b",
    temperature=0
)

def retrieve_documents(state: RAGState):

    question = state["question"]

    documents = retriever.invoke(question)

    return {
        "documents": documents
    }