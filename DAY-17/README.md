# RAG Series -- Day 17: Advanced RAG Retrieval Strategies

A practical learning guide to making RAG retrieval more intelligent
using **metadata filtering, parent document retrieval, self-query
retrieval, and multi-stage retrieval**.

## Overview

Basic semantic similarity search can return text that sounds related to
a query but belongs to the wrong department, year, category, or document
section.

Advanced retrieval improves how a RAG system identifies and selects
information by combining semantic search with metadata, document
relationships, query intent, structured filters, and multiple retrieval
stages.

This lesson builds on the advanced retrieval techniques introduced in
Day 16.

## Topics Covered

-   Advanced retrieval and why it is needed
-   Metadata and metadata filtering
-   Parent Document Retrieval
-   Child chunks and parent sections
-   Self-Query Retrieval
-   Multi-Stage Retrieval
-   Combining retrieval strategies
-   A practical advanced RAG architecture
-   Evaluating retrieval quality, latency, and token usage
-   Common implementation mistakes

## 1. Metadata Filtering

Metadata is additional information stored with a document or chunk.
Examples include:

-   `department`
-   `year`
-   `category`
-   `source`

For example, a leave-policy document might contain the text of the
policy alongside metadata identifying the Engineering department, the
year 2025, its category, and its source file.

Metadata filtering restricts retrieval to documents that match specified
conditions. This is useful when a query includes constraints such as a
department, date, region, or category.

### Example with ChromaDB

Attach metadata when creating documents:

``` python
from langchain_core.documents import Document

documents = [
    Document(
        page_content="Employees receive 20 days of annual leave.",
        metadata={
            "department": "Engineering",
            "year": 2025,
            "category": "Leave Policy"
        }
    ),
    Document(
        page_content="Employees receive 15 days of annual leave.",
        metadata={
            "department": "HR",
            "year": 2024,
            "category": "Leave Policy"
        }
    )
]

vector_store.add_documents(documents)
```

Apply filters during retrieval:

``` python
results = vector_store.similarity_search(
    "What is the annual leave policy?",
    k=3,
    filter={
        "department": "Engineering",
        "year": 2025
    }
)
```

**Important:** Metadata must be assigned consistently during ingestion.
Incorrect or missing metadata can exclude relevant documents.

### Typical use cases

-   Company knowledge bases
-   Academic research repositories
-   Legal document collections
-   Product catalogs
-   Documents organized by date, department, region, or category

## 2. Parent Document Retrieval

Small chunks can improve focused matching, but they may lose surrounding
context. Parent Document Retrieval addresses this by searching smaller
child chunks and then fetching their corresponding larger parent
sections.

### How it works

1.  Split documents into larger parent sections.
2.  Split parent sections into smaller child chunks.
3.  Generate embeddings for the child chunks.
4.  Store child chunks in a vector database.
5.  Keep a reliable reference from each child to its parent.
6.  Retrieve relevant child chunks for a query.
7.  Fetch the corresponding parent sections.
8.  Pass the selected larger context to the LLM.

  Child chunks                      Parent chunks
  --------------------------------- -------------------------------
  Smaller text sections             Larger text sections
  More focused matching             More surrounding context
  Stored as searchable embeddings   Retrieved after child matches

**Important:** Parent retrieval does not mean sending the entire
original document to the LLM. Retrieve only the relevant parent sections
to control context size.

### Typical use cases

-   Large PDFs
-   Research papers
-   Technical manuals
-   Books and long articles
-   Documents where meaning depends on surrounding paragraphs

## 3. Self-Query Retrieval

With ordinary metadata filtering, the application or developer supplies
the filter. Self-Query Retrieval uses an LLM to interpret a
natural-language request and produce:

1.  A semantic search query.
2.  Structured metadata filters.

For example, a user might ask:

> Find machine learning research papers published after 2022.

The LLM can interpret the semantic query as
`machine learning research papers` and derive structured conditions such
as publication year greater than 2022 and category equal to Research
Paper.

The vector store then performs semantic retrieval with the generated
filters.

### LangChain pattern

The lesson introduces the `SelfQueryRetriever` pattern and metadata
field descriptions:

``` python
from langchain_classic.retrievers.self_query.base import SelfQueryRetriever
from langchain_classic.chains.query_constructor.base import AttributeInfo

metadata_field_info = [
    AttributeInfo(
        name="year",
        description="Publication year",
        type="integer"
    ),
    AttributeInfo(
        name="category",
        description="Type of document",
        type="string"
    ),
    AttributeInfo(
        name="subject",
        description="Subject of the document",
        type="string"
    )
]

document_content_description = (
    "Research papers and technical documents"
)

retriever = SelfQueryRetriever.from_llm(
    llm,
    vector_store,
    document_content_description,
    metadata_field_info
)
```

**Version note:** The exact import path, package installation, and
integration can vary with the installed LangChain version and vector
store. Check the current integration documentation before using the
example in a project.

**Limitation:** An LLM may misunderstand a condition or generate an
unsupported filter. Validate generated filters, especially when they
affect business or compliance decisions.

### Typical use cases

-   Research-paper search
-   E-commerce product search
-   Enterprise knowledge bases
-   Collections with rich metadata
-   Queries involving dates, prices, categories, or authors

## 4. Multi-Stage Retrieval

Multi-stage retrieval progressively narrows a broad set of candidate
chunks into a smaller set of high-quality context.

An illustrative pipeline:

  Stage   Operation              Example candidate count
  ------- -------------------- -------------------------
  1       Initial retrieval                          100
  2       Metadata filtering                          60
  3       Reranking                                   20
  4       Final selection                              5
  5       LLM generation                               5

These counts are examples, not fixed requirements.

### Typical stages

1.  **Candidate retrieval:** Use vector search or hybrid search to
    retrieve potentially relevant chunks.
2.  **Filtering:** Remove candidates that do not meet query constraints.
3.  **Reranking:** Use a cross-encoder or another reranking method to
    score candidates against the original query.
4.  **Final selection:** Select the best few chunks. Diversity methods
    such as MMR can be used where appropriate.
5.  **Generation:** Pass the selected context and original question to
    the LLM.

### Benefits

-   Better retrieval precision
-   Less irrelevant context
-   More control over retrieval
-   Potentially lower generation costs
-   Better scalability when designed efficiently

**Important:** More stages do not automatically improve quality. Each
stage adds processing cost and possible failure points. Measure the
quality and latency of each stage.

## 5. Comparing Retrieval Techniques

  -----------------------------------------------------------------------
  Technique               Main purpose            Key advantage
  ----------------------- ----------------------- -----------------------
  Metadata Filtering      Filter by document      Restricts search scope
                          attributes              

  Parent Document         Retrieve larger         Preserves context
  Retrieval               sections using child    
                          matches                 

  Self-Query Retrieval    Convert natural         Understands structured
                          language into filters   constraints

  Multi-Stage Retrieval   Progressively refine    Improves control and
                          results                 efficiency

  Reranking               Reorder candidate       Improves final ranking
                          chunks                  

  Hybrid Search           Combine dense and       Improves search
                          sparse search           coverage
  -----------------------------------------------------------------------

### Choosing a technique

-   Query specifies a year or department: **Metadata Filtering**
-   Answer needs surrounding paragraphs: **Parent Document Retrieval**
-   User expresses filters in natural language: **Self-Query Retrieval**
-   Knowledge base is very large: **Multi-Stage Retrieval**
-   Top results are poorly ordered: **Reranking**
-   Documents contain exact technical terms or IDs: **Hybrid Search**

These methods can be combined. For example, an enterprise RAG system
could use self-query retrieval to interpret filters, hybrid search to
retrieve candidates, reranking to improve ordering, and parent retrieval
to restore context.

## 6. Example Advanced RAG Architecture

### Ingestion phase

1.  Load PDF, TXT, DOCX, or other supported documents.
2.  Extract metadata such as title, date, category, and source.
3.  Split documents into parent sections and child chunks.
4.  Generate embeddings for child chunks.
5.  Store embeddings and metadata in ChromaDB.
6.  Store parent sections in a document store.

### Query phase

1.  Receive the user's question.
2.  Interpret the query and extract metadata conditions.
3.  Retrieve candidate child chunks.
4.  Apply metadata constraints.
5.  Rerank the candidates.
6.  Retrieve corresponding parent sections.
7.  Select relevant context.
8.  Generate the final answer using the LLM.

This is one possible architecture, not a mandatory sequence. Choose the
pipeline based on the data, application requirements, and evaluation
results.

## 7. Evaluating Advanced Retrieval

Compare a baseline RAG system with advanced configurations using the
same documents and evaluation questions.

  Metric              What to check
  ------------------- ------------------------------------------------
  Context Precision   Are retrieved chunks relevant and well ranked?
  Context Recall      Are important facts being retrieved?
  Faithfulness        Is the answer supported by retrieved context?
  Answer Relevancy    Does the answer address the question?
  Latency             How long do retrieval and generation take?
  Token Usage         How much context is sent to the LLM?

Example experiments:

-   Experiment A: Basic similarity search
-   Experiment B: Similarity search with metadata filtering
-   Experiment C: Hybrid search with reranking
-   Experiment D: Parent document retrieval with reranking

Record results and identify the best balance of quality, speed, and
cost.

## 8. Common Mistakes to Avoid

1.  **Poor metadata design:** Inconsistent metadata makes filtering
    unreliable.
2.  **Oversized parent chunks:** Large parent sections can waste
    context-window capacity.
3.  **Incorrect self-query filters:** A bad generated filter can exclude
    the correct documents.
4.  **Too many retrieval stages:** Extra processing can increase latency
    without improving quality.
5.  **Missing parent references:** Child chunks need reliable links to
    their parent sections.
6.  **Insufficient edge-case testing:** Test missing metadata, ambiguous
    dates, and queries with no matching documents.

## 9. Hands-on Assignment

Build an advanced retrieval system using your Python, LangChain,
ChromaDB, and Ollama setup.

-   [ ] Add metadata to every document during ingestion.
-   [ ] Implement metadata filtering in ChromaDB.
-   [ ] Create parent sections and smaller child chunks.
-   [ ] Store child-to-parent references.
-   [ ] Experiment with Parent Document Retrieval.
-   [ ] Explore `SelfQueryRetriever` using document metadata.
-   [ ] Implement a multi-stage retrieval pipeline.
-   [ ] Compare results against basic similarity search.
-   [ ] Measure retrieval quality, latency, and token usage.

## Learning Outcomes

After completing Day 17, you should be able to explain:

-   What metadata is and how it improves retrieval.
-   How Parent Document Retrieval preserves surrounding context.
-   How Self-Query Retrieval converts natural-language constraints into
    structured filters.
-   How Multi-Stage Retrieval progressively improves candidate
    selection.
-   How these techniques can work together in an advanced RAG pipeline.

## Next in the Series

**Day 18 -- RAG Optimization:** Reducing latency, improving accuracy,
caching, batching, and cost optimization.

------------------------------------------------------------------------

*Part of the RAG learning series. This README summarizes the Day 17
lesson and its practical exercises.*
