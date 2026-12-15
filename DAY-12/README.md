# Day 12: Vector Databases in RAG

A beginner-friendly guide to vector databases, embeddings, similarity
search, and using Chroma with LangChain.

## Table of Contents

-   [1. What Is a Vector Database?](#1-what-is-a-vector-database)
-   [2. Why Do We Need Vector
    Databases?](#2-why-do-we-need-vector-databases)
-   [3. How Does It Work?](#3-how-does-it-work)
-   [4. What Does It Store?](#4-what-does-it-store)
-   [5. Popular Vector Databases and
    Tools](#5-popular-vector-databases-and-tools)
-   [6. Build a Vector Store with
    Chroma](#6-build-a-vector-store-with-chroma)
-   [7. Retrieve Relevant Documents](#7-retrieve-relevant-documents)
-   [8. Top-K Retrieval](#8-top-k-retrieval)
-   [9. Similarity Search with Scores](#9-similarity-search-with-scores)
-   [10. FAISS vs. Chroma](#10-faiss-vs-chroma)
-   [11. Vector Databases in the RAG
    Workflow](#11-vector-databases-in-the-rag-workflow)
-   [12. Practice Tasks](#12-practice-tasks)
-   [Key Takeaways](#key-takeaways)

## 1. What Is a Vector Database?

A **vector database** is a specialized database designed to store and
search numerical vectors, also known as embeddings.

In a RAG application, document chunks are converted into embeddings. A
vector database stores those embeddings alongside their original text
and associated metadata, making similarity-based retrieval possible.

## 2. Why Do We Need Vector Databases?

Imagine you have 1,000 PDF documents about Python, Machine Learning, and
Generative AI. After converting their chunks into embeddings, a user
asks:

> What is Retrieval-Augmented Generation?

Searching every document manually would be inefficient. A vector
database helps by: - Storing embeddings efficiently. - Finding
semantically similar vectors. - Retrieving relevant document chunks. -
Managing document metadata. - Supporting large-scale similarity
searches.

## 3. How Does It Work?

### Document storage process

1.  Load documents.
2.  Split documents into smaller chunks.
3.  Generate embeddings for each chunk.
4.  Store embeddings in a vector database.
5.  Store the original text and metadata alongside them.

### Retrieval process

1.  The user submits a question.
2.  Convert the question into an embedding.
3.  Search for similar vectors in the database.
4.  Retrieve the most relevant chunks.
5.  Send the retrieved information to the LLM.
6.  Generate the final answer.

## 4. What Does It Store?

A vector database generally stores three important things.

**Vector (Embedding)** --- The numerical representation of a document
chunk.

``` text
[0.23, 0.56, -0.12, 0.89]
```

**Text (Original Content)** --- The actual content associated with the
embedding.

``` text
RAG combines information retrieval
with large language models.
```

**Metadata** --- Additional information about the document.

``` json
{
  "source": "rag_notes.pdf",
  "page": 5,
  "topic": "RAG"
}
```

Metadata helps filter and identify the source of retrieved information.

## 5. Popular Vector Databases and Tools

  ---------------------------------------------------------------------------------------------
  Tool                    Description             Website
  ----------------------- ----------------------- ---------------------------------------------
  FAISS                   Developed by Meta; a    [faiss.ai](https://faiss.ai/)
                          library for efficient   
                          similarity search and   
                          clustering of dense     
                          vectors. Often used for 
                          local vector search.    

  Chroma                  An open-source vector   [trychroma.com](https://www.trychroma.com/)
                          database designed for   
                          AI applications, with   
                          LangChain integration.  

  Pinecone                A managed vector        [pinecone.io](https://www.pinecone.io/)
                          database platform for   
                          production AI and       
                          semantic search         
                          applications.           

  Weaviate                An open-source vector   [weaviate.io](https://weaviate.io/)
                          database supporting     
                          vector search and       
                          hybrid search.          

  Milvus                  An open-source vector   [milvus.io](https://milvus.io/)
                          database designed for   
                          large-scale vector      
                          search.                 
  ---------------------------------------------------------------------------------------------

**Learning recommendation from the resource:** Start with FAISS and
Chroma while learning RAG with LangChain.

## 6. Build a Vector Store with Chroma

This example uses Ollama's `nomic-embed-text` model to create embeddings
and Chroma to store documents locally.

### Step 1: Install packages

``` bash
pip install langchain-chroma langchain-ollama langchain-core
```

Make sure Ollama is installed and download the embedding model:

``` bash
ollama pull nomic-embed-text
```

### Step 2: Create embeddings and store documents

``` python
from langchain_chroma import Chroma
from langchain_ollama import OllamaEmbeddings

# Initialize the embedding model
embeddings = OllamaEmbeddings(model="nomic-embed-text")

# Sample documents
documents = [
    "Python is a programming language.",
    "Machine learning is a branch of artificial intelligence.",
    "RAG combines information retrieval with language models.",
    "Deep learning uses neural networks."
]

# Create the vector store
vector_store = Chroma.from_texts(
    texts=documents,
    embedding=embeddings,
    collection_name="rag_learning",
    persist_directory="./chroma_db"
)

print("Documents stored successfully!")
```

### Understanding the code

-   `Chroma`: Imports the Chroma vector store integration.
-   `OllamaEmbeddings`: Converts text into numerical vectors.
-   `documents`: Contains the text to store.
-   `Chroma.from_texts()`: Generates embeddings and stores them in
    Chroma.
-   `collection_name`: Specifies the collection.
-   `persist_directory`: Specifies the local directory used for
    persistent storage.

## 7. Retrieve Relevant Documents

``` python
query = "What is RAG?"

results = vector_store.similarity_search(
    query,
    k=2
)

for i, document in enumerate(results):
    print(f"Result {i + 1}:")
    print(document.page_content)
    print("Metadata:", document.metadata)
    print()
```

-   `query` contains the user's question.
-   `similarity_search()` searches the vector store for relevant
    documents.
-   `k=2` requests the two most relevant documents.
-   `page_content` returns the stored text.
-   `metadata` returns additional document information.

Actual results depend on the embedding model and similarity
configuration.

## 8. Top-K Retrieval

The parameter `k` determines how many relevant chunks are returned. This
is called **Top-K retrieval**.

  K value     Retrieved chunks
  --------- ------------------
  `k=1`                      1
  `k=3`                      3
  `k=5`                      5
  `k=10`                    10

**Important:** Increasing K does not always improve retrieval. Too many
irrelevant chunks can introduce noise into the LLM's context.

## 9. Similarity Search with Scores

LangChain provides two useful methods.

**Normal similarity search:**

``` python
results = vector_store.similarity_search(
    "What is RAG?",
    k=3
)
```

This returns the most relevant documents.

**Similarity search with scores:**

``` python
results = vector_store.similarity_search_with_score(
    "What is RAG?",
    k=3
)

for document, score in results:
    print("Content:", document.page_content)
    print("Distance:", score)
```

This returns documents along with their distance scores.

**Note:** With Chroma's default distance configuration, lower distance
generally indicates greater similarity. These scores are not necessarily
normalized similarity percentages.

## 10. FAISS vs. Chroma

  Feature                 FAISS                              Chroma
  ----------------------- ---------------------------------- ------------------
  Type                    Vector similarity search library   Vector database
  Local storage           Supported through index files      Supported
  Metadata                Requires additional handling       Built-in support
  LangChain integration   Yes                                Yes
  Beginner friendly       Yes                                Yes

FAISS is a vector similarity search library, whereas Chroma provides
database-style document and metadata management.

## 11. Vector Databases in the RAG Workflow

1.  **Document Loader:** Loads PDF, TXT, or other documents.
2.  **Text Splitter:** Divides documents into smaller chunks.
3.  **Embedding Model:** Converts chunks into vectors.
4.  **Vector Database:** Stores embeddings, original text, and metadata.
5.  **User Query:** Receives the user's question.
6.  **Similarity Search:** Finds relevant chunks.
7.  **LLM:** Uses retrieved context to generate an answer.

``` text
Documents
    |
    v
Document Loader
    |
    v
Text Splitter
    |
    v
Embedding Model
    |
    v
Vector Database <------ Query Embedding
    |                         ^
    v                         |
Retrieved Relevant Chunks   User Query
    |
    v
LLM + Context
    |
    v
Final Answer
```

This is the foundation of a basic RAG application.

## 12. Practice Tasks

1.  Store five Python-related documents in Chroma.
2.  Generate embeddings using `nomic-embed-text`.
3.  Retrieve the top 3 relevant documents.
4.  Change K from 3 to 5 and observe the difference.
5.  Try different questions and compare the retrieved results.
6.  Experiment with FAISS and compare it with Chroma.
7.  Add metadata such as document name, page number, and topic.

## Key Takeaways

  Concept             Meaning
  ------------------- ----------------------------------------
  Vector Database     Stores and retrieves embeddings
  Embedding           Numerical representation of text
  Metadata            Additional information about documents
  Similarity Search   Finds similar vectors
  Top-K               Number of results retrieved
  FAISS               Vector similarity search library
  Chroma              Vector database

**Important takeaway:** Embeddings convert text into vectors, while
vector databases store those vectors and help retrieve relevant
information using similarity search.

Three important RAG building blocks: - **Chunking** --- Dividing
documents. - **Embeddings** --- Converting text into vectors. - **Vector
Databases** --- Storing and retrieving vectors.

### Coming Next -- Day 13

**Retrievers in RAG -- How to Retrieve the Most Relevant Information
from Vector Databases.**

Keep learning, keep experimenting, and keep building! 🚀

------------------------------------------------------------------------

*This README is based on the Day 12 learning resource. Code examples
have been formatted for readability; package versions and runtime
behavior may vary.*
