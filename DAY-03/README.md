# Understanding Retrieval-Augmented Generation (RAG)

A beginner-friendly guide to understanding how Retrieval-Augmented
Generation (RAG) helps Large Language Models answer questions using
external documents.

## Table of Contents

-   [Overview](#overview)
-   [Why RAG Is Needed](#why-rag-is-needed)
-   [What Is RAG?](#what-is-rag)
-   [The Two Main RAG Pipelines](#the-two-main-rag-pipelines)
    -   [1. Indexing Pipeline](#1-indexing-pipeline)
    -   [2. Query Pipeline](#2-query-pipeline)
-   [End-to-End Workflow](#end-to-end-workflow)
-   [Key Takeaways](#key-takeaways)

## Overview

Imagine a company has thousands of documents, including HR policies,
technical manuals, product guides, and frequently asked questions.

An employee asks:

> How many days of annual leave can I take?

A general-purpose LLM may not know the company's latest leave policy.
RAG addresses this limitation by searching the company's documents,
retrieving the relevant information, and providing that context to the
LLM so it can generate an informed answer.

## Why RAG Is Needed

LLMs generate responses based on the information available to them. They
may not have access to an organization's latest or private information.

RAG connects an LLM to an external knowledge source. Instead of relying
only on the model's existing knowledge, the system retrieves relevant
content from documents and uses it while generating the response.

## What Is RAG?

**RAG** stands for **Retrieval-Augmented Generation**.

It combines three main stages:

1.  **Retrieval** --- Find information relevant to the user's question.
2.  **Augmentation** --- Add the retrieved information to the LLM's
    prompt as context.
3.  **Generation** --- Ask the LLM to generate an answer using the
    supplied context.

A RAG system typically works through two major pipelines: an indexing
pipeline and a query pipeline.

## The Two Main RAG Pipelines

### 1. Indexing Pipeline

The indexing pipeline prepares documents before users start asking
questions. It transforms source documents into searchable chunks and
stores them in a vector database or index.

  -----------------------------------------------------------------------
  Step                    Stage                   What Happens
  ----------------------- ----------------------- -----------------------
  1                       Document Sources        Collect information
                                                  from PDFs, Word files,
                                                  websites, databases,
                                                  text files, and company
                                                  knowledge bases.

  2                       Document Loading        Read the files and
                                                  extract their contents.

  3                       Parsing and Cleaning    Convert different file
                                                  formats into usable
                                                  text and remove
                                                  unwanted noise.

  4                       Chunking                Split long documents
                                                  into smaller,
                                                  meaningful text
                                                  sections.

  5                       Embedding Generation    Convert each chunk into
                                                  a numerical vector that
                                                  represents its meaning.

  6                       Vector Database / Index Store the vectors
                                                  alongside the original
                                                  text and metadata so
                                                  they can be searched
                                                  later.
  -----------------------------------------------------------------------

**Output:** A searchable collection of document chunks, their
embeddings, and associated metadata.

### 2. Query Pipeline

The query pipeline runs when a user asks a question. It searches the
indexed content, retrieves relevant chunks, and supplies them to the LLM
to generate an answer.

  -----------------------------------------------------------------------
  Step                    Stage                   What Happens
  ----------------------- ----------------------- -----------------------
  1                       User Question           Receive the user's
                                                  question, for example:
                                                  "How many annual leave
                                                  days do employees get?"

  2                       Query Embedding         Convert the question
                                                  into a vector using a
                                                  compatible embedding
                                                  model.

  3                       Similarity Search       Search the vector
                                                  database for chunks
                                                  whose meaning is close
                                                  to the question.

  4                       Retrieve Relevant       Select the
                          Chunks                  best-matching chunks,
                                                  optionally applying
                                                  metadata filters.

  5                       Build the Prompt        Combine the user's
                                                  question with the
                                                  retrieved text and
                                                  instructions.

  6                       LLM Generation          Send the prompt to the
                                                  LLM so it can generate
                                                  an answer using the
                                                  supplied context.

  7                       Final Answer            Return the answer,
                                                  ideally with source
                                                  references or
                                                  citations.
  -----------------------------------------------------------------------

**Output:** A response generated using information retrieved from the
indexed documents.

## End-to-End Workflow

The two pipelines work together:

``` text
                 INDEXING PIPELINE
                 -----------------
Document Sources
       |
       v
Document Loading
       |
       v
Parsing and Cleaning
       |
       v
Chunking
       |
       v
Embedding Generation
       |
       v
Vector Database / Index
       |
       |  Stored document chunks and embeddings
       |
       v
                  QUERY PIPELINE
                  --------------
User Question
       |
       v
Query Embedding
       |
       v
Similarity Search
       |
       v
Retrieve Relevant Chunks
       |
       v
Build Prompt (Question + Retrieved Context)
       |
       v
LLM Generation
       |
       v
Final Answer (ideally with citations)
```

The indexing pipeline prepares the knowledge base in advance. The query
pipeline uses that prepared knowledge base to answer each incoming
question.

## Key Takeaways

-   RAG combines retrieval, context augmentation, and LLM-based
    generation.
-   The **indexing pipeline** prepares documents for efficient
    searching.
-   The **query pipeline** retrieves relevant information and uses it to
    generate an answer.
-   Chunking breaks large documents into smaller sections that can be
    retrieved.
-   Embeddings represent the meaning of text as numerical vectors.
-   A vector database or index stores embeddings with their original
    text and metadata.
-   Returning source references or citations can help users verify an
    answer.

------------------------------------------------------------------------

*This README is an introductory conceptual guide to the two core
pipelines in a Retrieval-Augmented Generation system. It describes the
workflow and does not document a specific software implementation.*
