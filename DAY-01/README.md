# Day 01 -- Understanding Retrieval-Augmented Generation (RAG)

A beginner-friendly introduction to **Retrieval-Augmented Generation
(RAG)**, explaining how Large Language Models (LLMs) can use external
information to answer questions about documents and knowledge sources.

## Overview

Large Language Models can generate useful responses, but they do not
automatically know the contents of private documents or newly updated
information. RAG helps address this limitation by retrieving relevant
information from an external knowledge source and supplying it to an LLM
as context.

This learning note introduces the core idea of RAG, explains its
workflow, and uses a college FAQ chatbot as a practical example.

## What You'll Learn

-   What Large Language Models (LLMs) are
-   What a knowledge cutoff means
-   What Retrieval-Augmented Generation is
-   Why RAG is useful
-   How indexing works
-   How retrieval and generation work
-   Where RAG is used in real-world applications

## What Is RAG?

RAG stands for **Retrieval-Augmented Generation**:

-   **Retrieval:** Finding relevant information from an external
    knowledge source.
-   **Augmented:** Adding the retrieved information to the LLM's input
    as context.
-   **Generation:** Generating an answer using the provided context.

RAG connects an LLM with external knowledge sources so it can answer
questions using relevant information.

## Example: College FAQ Chatbot

Imagine a college has a document containing information about
examination fees, department heads, attendance requirements, and
examination dates.

A student asks:

> What is the attendance requirement?

The RAG application searches the college document and retrieves the
relevant passage:

> Students must maintain at least 75% attendance to be eligible for
> semester examinations.

The application sends the student's question and this retrieved passage
to the LLM, which then generates an answer grounded in the supplied
information.

The LLM does not need to memorize the college document. The application
retrieves relevant information when a question is asked.

## Why Use RAG?

1.  **Outdated knowledge:** An LLM may not know about recently updated
    information.
2.  **Private information:** An LLM does not automatically have access
    to private documents or internal knowledge bases.
3.  **Hallucinations:** Providing relevant context can help reduce
    unsupported answers, although RAG cannot eliminate hallucinations
    completely.
4.  **Large amounts of data:** Retrieving only relevant information is
    more efficient than sending an entire collection of documents for
    every question.

## How RAG Works

RAG generally has two major processes:

### 1. Indexing

Indexing prepares documents so their information can be retrieved
efficiently later.

1.  **Data loading:** Load files such as PDF, TXT, and DOCX documents.
2.  **Text extraction:** Extract readable text from the documents.
3.  **Chunking:** Split large documents into smaller pieces called
    chunks.
4.  **Embedding generation:** Convert each chunk into a numerical
    representation called a vector.
5.  **Storage:** Store vectors with their original text and metadata in
    a searchable index or vector database.

### 2. Retrieval and Generation

When a user asks a question:

1.  Convert the question into an embedding.
2.  Search for semantically similar chunks.
3.  Retrieve the most relevant information.
4.  Combine the retrieved context with the original question.
5.  Send the question and context to the LLM.
6.  Generate the final response.

## Real-World Use Cases

-   **Research assistants:** Retrieve relevant information from research
    papers.
-   **Customer support:** Answer questions using product documentation
    and FAQs.
-   **Enterprise knowledge assistants:** Search internal company
    documents.
-   **Educational chatbots:** Answer questions using academic materials
    and college policies.

## Key Takeaways

-   RAG does not retrain or modify the LLM.
-   It retrieves external information at query time.
-   Chunking divides large documents into smaller pieces.
-   Embeddings represent text as numerical vectors.
-   Vector databases help store and search those vectors.
-   RAG can reduce hallucinations, but it does not guarantee completely
    correct answers.

## Learning Series

This is **Day 01** of the RAG learning series.

**Next topic:** Document Loading and Text Chunking in RAG.

------------------------------------------------------------------------

*Created as beginner-friendly learning material for exploring Generative
AI and Retrieval-Augmented Generation.*
