from typing import TypedDict
from langchain_ollama import ChatOllama, OllamaEmbeddings
from langchain_chroma import Chroma

llm = ChatOllama(
    model="qwen2.5:3b",
    temperature=0
)

embeddings = OllamaEmbeddings(
    model="nomic-embed-text"
)

vectorstore = Chroma(
    collection_name="rag_collection",
    embedding_function=embeddings,
    persist_directory="./chroma_db"
)

retriever = vectorstore.as_retriever(
    search_kwargs={"k": 5}
)



class RAGState(TypedDict):
    question: str
    documents: list
    analysis: str
    review_feedback: str
    approved: bool
    retry_count: int
    final_answer: str

def retrieval_agent(state: RAGState):

    question = state["question"]

    documents = retriever.invoke(question)

    return {
        "documents": documents
    }