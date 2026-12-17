
from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_ollama import OllamaEmbeddings, ChatOllama
from langchain_chroma import Chroma

from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnablePassthrough
from langchain_core.output_parsers import StrOutputParser


# --------------------------------
# 1. LOAD DOCUMENTS
# --------------------------------

loader = TextLoader(
    "data/sample.txt",
    encoding="utf-8"
)

documents = loader.load()

print("Documents loaded successfully!")


# --------------------------------
# 2. SPLIT DOCUMENTS
# --------------------------------

splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=50
)

chunks = splitter.split_documents(documents)

print("Total chunks:", len(chunks))


# --------------------------------
# 3. INITIALIZE EMBEDDINGS
# --------------------------------

embeddings = OllamaEmbeddings(
    model="nomic-embed-text"
)


# --------------------------------
# 4. STORE IN VECTOR DATABASE
# --------------------------------

vector_store = Chroma.from_documents(
    documents=chunks,
    embedding=embeddings,
    collection_name="rag_collection",
    persist_directory="./chroma_db"
)

print("Vector database created!")


# --------------------------------
# 5. CREATE RETRIEVER
# --------------------------------

retriever = vector_store.as_retriever(
    search_type="similarity",
    search_kwargs={"k": 3}
)


# --------------------------------
# 6. INITIALIZE LLM
# --------------------------------

llm = ChatOllama(
    model="qwen2.5:3b",
    temperature=0
)


# --------------------------------
# 7. CREATE PROMPT
# --------------------------------

prompt = ChatPromptTemplate.from_template("""
Answer the question using only the given context.

If the answer is not available in the context,
say that you do not have enough information.

Context:
{context}

Question:
{question}

Answer:
""")


# --------------------------------
# 8. FORMAT DOCUMENTS
# --------------------------------

def format_docs(docs):
    return "\n\n".join(
        doc.page_content for doc in docs
    )


# --------------------------------
# 9. BUILD RAG CHAIN
# --------------------------------

rag_chain = (
    {
        "context": retriever | format_docs,
        "question": RunnablePassthrough()
    }
    | prompt
    | llm
    | StrOutputParser()
)


# --------------------------------
# 10. ASK QUESTIONS
# --------------------------------

while True:

    question = input("\nAsk a question (type exit to stop): ")

    if question.lower() == "exit":
        break

    answer = rag_chain.invoke(question)

    print("\nAI Answer:")
    print(answer)
