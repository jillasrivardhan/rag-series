# Day 14: Building Your First End-to-End RAG Pipeline

> **RAG Learning Series \| Day 14**\
> Moving from individual RAG concepts to a complete document-based RAG
> application.

## Overview

Days 9--13 covered chunking fundamentals, chunking strategies,
embeddings, vector databases, and retrievers. In this lesson, we connect
these components to build a basic RAG application using **Python,
LangChain, ChromaDB, Ollama, and Gemma 3**.

An end-to-end RAG pipeline connects document processing, information
retrieval, and answer generation. The application retrieves relevant
information from your own documents and supplies it as context to an
LLM.

## What You Will Learn

-   Load TXT and PDF documents.
-   Split documents into smaller chunks.
-   Generate embeddings using Ollama.
-   Store embeddings in ChromaDB.
-   Retrieve relevant chunks.
-   Connect a local LLM using Ollama.
-   Build a RAG chain using LangChain Expression Language (LCEL).
-   Inspect retrieval results and experiment with pipeline settings.

## Architecture

  Component         Responsibility
  ----------------- -----------------------------------
  Document Loader   Reads documents
  Text Splitter     Divides documents into chunks
  Embedding Model   Converts chunks into vectors
  Vector Database   Stores embeddings and documents
  Retriever         Finds relevant chunks
  Prompt Template   Combines instructions and context
  LLM               Generates the final answer

### Technologies

  Technology           Purpose
  -------------------- --------------------------------
  Python               Programming language
  LangChain            Orchestration and integrations
  ChromaDB             Vector storage and retrieval
  Ollama               Runs models locally
  `nomic-embed-text`   Embedding model
  `gemma3:1b`          Local language model

Both embedding generation and LLM inference run locally through Ollama;
this example does not require a paid model API.

## Project Structure

``` text
Day14_RAG/
├── data/
│   └── sample.txt
├── chroma_db/
├── main.py
└── requirements.txt
```

## Setup

### 1. Create a virtual environment

``` bash
mkdir Day14_RAG
cd Day14_RAG
python -m venv venv
```

Activate on Windows:

``` bash
venv\Scripts\activate
```

### 2. Install dependencies

Create `requirements.txt`:

``` text
langchain
langchain-community
langchain-classic
langchain-chroma
langchain-ollama
langchain-text-splitters
pypdf
```

Install:

``` bash
pip install -r requirements.txt
```

`langchain-classic` is included for the traditional retrieval-chain
utilities mentioned in the lesson. The LCEL example below uses the core
runnable interfaces directly.

### 3. Install and configure Ollama

Install Ollama from the [official website](https://ollama.com/), then
pull the models:

``` bash
ollama pull nomic-embed-text
ollama pull gemma3:1b
```

The 1B model is a lightweight starting point. Larger models can be used
if your system has sufficient RAM and compute resources. Make sure
Ollama is running before executing the application.

## Prepare the Sample Knowledge Base

Create `data/sample.txt`:

``` text
Retrieval Augmented Generation (RAG)

RAG stands for Retrieval Augmented Generation.
It combines information retrieval with large language models.

The RAG architecture has three major stages:
1. Indexing
2. Retrieval
3. Generation

Indexing:
During indexing, documents are loaded, divided into smaller chunks,
converted into embeddings, and stored in a vector database.

Retrieval:
When a user asks a question, the system converts the query
into an embedding and searches for relevant document chunks.

Generation:
The retrieved information is provided to a language model.
The language model uses this context to generate an answer.

Embeddings:
Embeddings are numerical representations of text.
They help computers identify semantic similarities between sentences.

Vector Databases:
Vector databases store embeddings and associated document information.
They support similarity search to retrieve relevant information.

Chunking:
Chunking divides large documents into smaller sections.
Chunk size and overlap influence retrieval quality.
```

This file acts as the application's knowledge base.

## Build the RAG Pipeline

### Stage 1: Document Loading

``` python
from langchain_community.document_loaders import TextLoader

loader = TextLoader("data/sample.txt", encoding="utf-8")
documents = loader.load()

print("Documents loaded:", len(documents))
```

`TextLoader` reads the file, and `load()` returns LangChain Document
objects.

For PDF files, use:

``` python
from langchain_community.document_loaders import PyPDFLoader

loader = PyPDFLoader("data/sample.pdf")
documents = loader.load()
```

### Stage 2: Text Splitting

``` python
from langchain_text_splitters import RecursiveCharacterTextSplitter

splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=50
)

chunks = splitter.split_documents(documents)
print("Total chunks:", len(chunks))
```

Chunking helps keep text manageable, improves retrieval granularity, and
overlap helps preserve context between adjacent chunks. The values shown
are starting points; experiment with your documents.

### Stage 3: Generate Embeddings and Store Them

``` python
from langchain_ollama import OllamaEmbeddings
from langchain_chroma import Chroma

embeddings = OllamaEmbeddings(model="nomic-embed-text")

vector_store = Chroma.from_documents(
    documents=chunks,
    embedding=embeddings,
    collection_name="rag_collection",
    persist_directory="./chroma_db"
)

print("Embeddings stored successfully!")
```

Ollama generates embeddings for the chunks. ChromaDB stores the vectors
alongside the original document text and metadata in the local
`chroma_db` directory.

### Stage 4: Create a Retriever

``` python
retriever = vector_store.as_retriever(
    search_type="similarity",
    search_kwargs={"k": 3}
)
```

`k=3` requests three relevant chunks for each query.

### Stage 5: Connect the LLM

``` python
from langchain_ollama import ChatOllama

llm = ChatOllama(
    model="gemma3:1b",
    temperature=0
)
```

The language model receives the retrieved context and the user's
question.

## Create the RAG Prompt

``` python
from langchain_core.prompts import ChatPromptTemplate

prompt = ChatPromptTemplate.from_template("""
You are a helpful AI assistant.

Answer the question using only the provided context.
If the answer is not available in the context,
clearly say that you do not have enough information.

Context:
{context}

Question:
{question}

Answer:
""")
```

The prompt encourages the model to ground its response in the supplied
context.

## Connect Everything Using LCEL

``` python
from langchain_core.runnables import RunnablePassthrough
from langchain_core.output_parsers import StrOutputParser

def format_docs(docs):
    return "\n\n".join(doc.page_content for doc in docs)

rag_chain = (
    {
        "context": retriever | format_docs,
        "question": RunnablePassthrough()
    }
    | prompt
    | llm
    | StrOutputParser()
)

question = "What are the three stages of RAG?"
response = rag_chain.invoke(question)

print("\nAnswer:")
print(response)
```

  Component               Responsibility
  ----------------------- ------------------------------
  `retriever`             Retrieves relevant chunks
  `format_docs`           Combines retrieved text
  `RunnablePassthrough`   Passes the original question
  `prompt`                Creates the LLM input
  `llm`                   Generates the answer
  `StrOutputParser`       Returns plain text

The pipeline executes from left to right.

## Complete `main.py`

The following combines the stages into one script:

``` python
from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_ollama import OllamaEmbeddings, ChatOllama
from langchain_chroma import Chroma
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnablePassthrough
from langchain_core.output_parsers import StrOutputParser


# 1. Load documents
loader = TextLoader("data/sample.txt", encoding="utf-8")
documents = loader.load()
print("Documents loaded successfully!")


# 2. Split documents
splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=50
)
chunks = splitter.split_documents(documents)
print("Total chunks:", len(chunks))


# 3. Initialize embeddings
embeddings = OllamaEmbeddings(model="nomic-embed-text")


# 4. Store chunks in ChromaDB
vector_store = Chroma.from_documents(
    documents=chunks,
    embedding=embeddings,
    collection_name="rag_collection",
    persist_directory="./chroma_db"
)
print("Embeddings stored successfully!")


# 5. Create retriever
retriever = vector_store.as_retriever(
    search_type="similarity",
    search_kwargs={"k": 3}
)


# 6. Initialize the LLM
llm = ChatOllama(model="gemma3:1b", temperature=0)


# 7. Create the prompt
prompt = ChatPromptTemplate.from_template("""
You are a helpful AI assistant.
Answer the question using only the provided context.
If the answer is not available in the context,
clearly say that you do not have enough information.

Context:
{context}

Question:
{question}

Answer:
""")


# 8. Format retrieved documents
def format_docs(docs):
    return "\n\n".join(doc.page_content for doc in docs)


# 9. Build the RAG chain
rag_chain = (
    {
        "context": retriever | format_docs,
        "question": RunnablePassthrough()
    }
    | prompt
    | llm
    | StrOutputParser()
)


# 10. Ask a question
question = "What are the three stages of RAG?"
response = rag_chain.invoke(question)

print("\nAnswer:")
print(response)
```

Run the application:

``` bash
python main.py
```

**Note about persistence:** This beginner script creates the vector
store during startup. Running it repeatedly against the same persistent
collection may accumulate duplicate records. Start with a fresh
`chroma_db` directory for each indexing experiment. A real application
should separate indexing from querying and use stable document IDs to
manage updates.

## Expected Result

Question:

``` text
What are the three stages of RAG?
```

An answer should be similar to:

``` text
The three major stages of RAG are:

1. Indexing
2. Retrieval
3. Generation
```

The exact wording may vary depending on the model.

## Two Major Workflows in RAG

### A. Indexing Pipeline

Runs when documents are added or updated:

1.  Load documents.
2.  Split documents into chunks.
3.  Generate embeddings.
4.  Store embeddings in ChromaDB.

### B. Retrieval and Generation Pipeline

Runs whenever a user asks a question:

1.  Accept the user's question.
2.  Generate a query embedding as part of retrieval.
3.  Retrieve relevant chunks.
4.  Construct the prompt.
5.  Generate the answer using the LLM.

**Important:** Keep indexing and querying separate in a real
application. You should not regenerate all document embeddings every
time a user asks a question.

## Important Practical Considerations

1.  **Avoid duplicate document storage:** Use stable document IDs,
    update existing records, and separate indexing from querying in a
    real application.
2.  **Chunk size matters:** A chunk size of 500 characters is only a
    starting point. Experiment with different sizes and overlaps.
3.  **Retrieval quality matters:** Retrieving three chunks does not
    guarantee all three are relevant. Inspect retrieved content before
    passing it to the LLM.
4.  **Local model performance:** Speed and quality depend on your
    hardware and selected models.
5.  **Context is important:** Poor retrieval can result in poor answers
    even when the LLM is capable.

## Common Errors and Solutions

  -----------------------------------------------------------------------
  Error                               Possible solution
  ----------------------------------- -----------------------------------
  Ollama connection error             Start Ollama

  Model not found                     Run `ollama pull model-name`

  Module not found                    Install the missing package

  Chroma persistence issues           Check directory permissions and
                                      collection state

  Slow responses                      Try a smaller LLM

  Irrelevant answers                  Evaluate chunks and retrieval
                                      settings
  -----------------------------------------------------------------------

### Debugging retrieval

Print the retrieved documents before generating an answer:

``` python
results = retriever.invoke(question)

for doc in results:
    print(doc.page_content)
    print(doc.metadata)
```

This helps identify whether an issue comes from retrieval or generation.

## Day 14 Learning Checklist

-   [ ] Loaded documents using LangChain.
-   [ ] Split documents into chunks.
-   [ ] Generated embeddings using Ollama.
-   [ ] Stored embeddings in ChromaDB.
-   [ ] Created a similarity search retriever.
-   [ ] Connected a local LLM.
-   [ ] Created a custom RAG prompt.
-   [ ] Built a complete RAG chain using LCEL.

## Practice Tasks

-   [ ] Replace `sample.txt` with your own technical notes.
-   [ ] Modify the chunk size from 500 to 300.
-   [ ] Change the overlap from 50 to 100.
-   [ ] Experiment with different Top-K values.
-   [ ] Ask questions that are not answered in your document.
-   [ ] Replace the TXT loader with `PyPDFLoader`.
-   [ ] Experiment with different Ollama LLMs.
-   [ ] Print retrieved chunks and compare them with the final answer.

## What We Have Learned in the First 14 Days

  Day   Topic
  ----- -------------------------------
  9     Chunking Fundamentals
  10    Different Chunking Strategies
  11    Embeddings
  12    Vector Databases
  13    Retrievers
  14    End-to-End RAG Pipeline

### Biggest Takeaway

RAG is not just about connecting an LLM to a vector database. It is
about building a complete workflow where documents are processed,
relevant information is retrieved, and the LLM uses that information to
generate grounded responses.

## Coming Next -- Day 15

**RAG Evaluation Fundamentals**

Next, we'll explore how to measure retrieval quality, answer accuracy,
faithfulness, and context relevance. The goal is to understand whether
our RAG application is actually producing good results.

------------------------------------------------------------------------

**Keep learning, keep experimenting, and keep building!** 🚀

#RAG #RetrievalAugmentedGeneration #LangChain #ChromaDB #Ollama #Gemma
#Python #GenerativeAI
