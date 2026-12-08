# Day 5: Document Sources and Ingestion in RAG

## 📌 Overview

This repository covers **Document Sources and Ingestion**, an important foundational concept in Retrieval-Augmented Generation (RAG).

Before a RAG application can retrieve relevant information from documents, it needs to collect data from different sources, extract the content, and prepare it for further processing.

This process is known as **Document Ingestion**.

The goal of this topic is to understand how different document sources are processed and converted into structured information that can be used in a RAG pipeline.

## 🎯 Learning Objectives

By completing this topic, I learned:

- What document ingestion is and why it is necessary.
- Different document sources used in RAG applications.
- The basic architecture of a document ingestion pipeline.
- The difference between documents, chunks, and embeddings.
- What document objects contain.
- Why metadata is important in document retrieval.

## 📂 Common Document Sources

RAG applications can work with different types of data sources.

| Document Source | Description |
|---|---|
| PDF | Portable Document Format files |
| DOCX | Microsoft Word documents |
| TXT | Plain text files |
| HTML | Web page content |
| Markdown | Structured text documents |
| Databases | Structured stored information |
| Excel | Spreadsheet files |
| CSV | Comma-separated data files |

## ⚙️ Document Ingestion Architecture

A typical document ingestion pipeline follows this workflow:

```text
Document Sources
(PDF, DOCX, TXT, HTML, etc.)
          |
          v
    Document Loader
          |
          v
    Document Parser
          |
          v
    Document Objects
 (Content + Metadata)
          |
          v
       Chunking
          |
          v
      Embedding
```

### Pipeline Components

1. **Document Sources:** Original files or data sources.
2. **Document Loader:** Loads documents into the application.
3. **Document Parser:** Extracts usable text from the documents.
4. **Document Objects:** Stores extracted text and associated metadata.
5. **Chunking:** Splits large documents into smaller sections.
6. **Embedding:** Converts text chunks into numerical representations.

## 📖 Important Concepts

### 1. Document

A complete source file containing information.

Example: A 20-page employee handbook.

### 2. Chunk

A smaller section extracted from a larger document.

Example:
- Leave Policy
- Attendance Policy
- Salary Policy
- Company Guidelines

### 3. Embedding

A numerical representation of a text chunk that captures its semantic meaning.

Embeddings help a RAG application identify semantically relevant information during retrieval.

### Document vs. Chunk vs. Embedding

| Concept | Meaning |
|---|---|
| Document | Complete source file |
| Chunk | Smaller section of a document |
| Embedding | Numerical representation of a chunk's meaning |

## 🗂️ Understanding Document Objects

In RAG frameworks, document loaders often return structured document objects instead of plain text.

A document object generally contains:

**1. page_content**

Contains the actual text extracted from the document.

**2. metadata**

Contains additional information about the source, such as:
- Original file name.
- Source location.
- Page number, when available.
- Other relevant document information.

### Why Is Metadata Important?

Metadata helps identify the original source of retrieved information.

It can also be used to filter retrieval results.

**Example:**

Consider an HR assistant that has access to documents from multiple departments.

Using metadata, we can filter retrieval to search only documents associated with the HR department.

This helps organize information and retrieve more relevant results.

## 💡 Key Takeaways

- Document ingestion is an essential preparation step in RAG.
- RAG applications can collect information from multiple document sources.
- Document loaders and parsers help extract usable content.
- Chunking divides large documents into manageable sections.
- Embeddings represent the semantic meaning of text numerically.
- Metadata helps identify document sources and filter retrieval results.

## 📚 Learning Progress

- [x] Understanding document ingestion.
- [x] Exploring common document sources.
- [x] Understanding the ingestion architecture.
- [x] Differentiating documents, chunks, and embeddings.
- [x] Understanding document objects.
- [x] Learning the importance of metadata.

## 🚀 What's Next?

Continuing the RAG learning journey by exploring the next concepts involved in preparing documents for efficient retrieval.

---

**Part of my RAG Learning Series | Day 5**

Learning, building, and sharing my Generative AI journey one day at a time.