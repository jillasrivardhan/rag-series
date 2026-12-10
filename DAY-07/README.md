# Document Cleaning and Metadata for RAG

A hands-on example of preparing extracted text for a Retrieval-Augmented
Generation (RAG) pipeline. This lesson cleans noisy text and attaches
structured metadata to create a RAG-ready document object.

## Table of Contents

- [Overview](#overview)
- [Project Structure](#project-structure)
- [Cleaning Pipeline](#cleaning-pipeline)
- [Metadata](#metadata)
- [Document Object](#document-object)
- [Run the Example](#run-the-example)
- [Key Takeaways](#key-takeaways)
- [Next Steps](#next-steps)

## Overview

Extracted text is rarely ready for retrieval without some processing.
It may contain repeated headers, irregular spacing, blank lines, or
formatting artifacts.

This example demonstrates two important preparation steps:

1. **Clean the text** without changing its meaning.
2. **Add metadata** that identifies and describes the document.

The final result combines the cleaned content with metadata in a document
dictionary:

```python
document = {
    "page_content": cleaned_text,
    "metadata": metadata
}
```

This shape is commonly used when loading documents into vector stores and
other RAG systems.

## Project Structure

```text
DAY-07/
├── data/
│   └── sample.txt          # Raw sample handbook text
├── src/
│   ├── cleaner.py          # Text normalization and header removal
│   └── metadata.py         # Document ID and metadata creation
├── main.py                 # Runs the complete preparation example
└── README.md
```

## Cleaning Pipeline

The cleaning pipeline is implemented in `src/cleaner.py`.

### 1. Normalize Whitespace

`normalize_whitespace()` standardizes the text by:

- Converting Windows and classic Mac line endings to `\n`
- Replacing repeated spaces and tabs with a single space
- Trimming whitespace around each line
- Removing repeated empty lines
- Trimming whitespace at the beginning and end

### 2. Remove Repeated Headers

`remove_repeated_headers()` removes known header or footer lines from
every part of the document.

In this example, the confidential header is removed:

```text
COMPANY HANDBOOK - CONFIDENTIAL
```

### 3. Run the Complete Cleaning Process

`clean_text()` performs the normalization and header removal steps in
sequence:

```python
text = normalize_whitespace(text)
text = remove_repeated_headers(
    text,
    headers=["COMPANY HANDBOOK - CONFIDENTIAL"]
)
text = normalize_whitespace(text)
```

### Before and After

| Raw text | Cleaned text |
|---|---|
| Repeated confidential header | Header removed |
| Multiple spaces between words | Single spaces |
| Irregular line endings | Consistent newline characters |
| Repeated blank lines | Blank lines preserved only where useful |

## Metadata

The `src/metadata.py` module creates metadata describing the document.

| Field | Description |
|---|---|
| `document_id` | Deterministic SHA-256 hash of the cleaned text |
| `source` | Source file name |
| `file_type` | Lowercase file extension |
| `file_size_bytes` | Original file size in bytes |
| `department` | Document department |
| `document_type` | Content category |
| `language` | Document language code |

The document ID is calculated from the cleaned text rather than the file
name. This makes the ID deterministic and helps identify documents with
identical content.

Example metadata:

```python
{
    "document_id": "50e14aec...",
    "source": "sample.txt",
    "file_type": ".txt",
    "file_size_bytes": 205,
    "department": "HR",
    "document_type": "policy",
    "language": "en"
}
```

## Document Object

The final RAG document separates searchable text from descriptive
properties:

```python
{
    "page_content": "Leave Policy\n\nEmployees receive 20 days...",
    "metadata": {
        "document_id": "50e14aec...",
        "source": "sample.txt",
        "file_type": ".txt",
        "file_size_bytes": 205,
        "department": "HR",
        "document_type": "policy",
        "language": "en"
    }
}
```

This separation makes it possible to:

- Retrieve relevant text using semantic search
- Filter results by department or document type
- Trace a result back to its source
- Deduplicate or identify documents consistently

## Run the Example

From the repository root:

```powershell
cd .\DAY-07
python .\main.py
```

The script prints three sections:

1. Raw text
2. Cleaned text
3. Document metadata and the final document object

No external packages are required for this example.

## Key Takeaways

- Cleaning improves consistency and removes irrelevant document noise.
- Cleaning rules should be based on known document patterns.
- Deterministic document IDs help with identification and deduplication.
- Metadata provides source context and supports filtering and traceability.
- The cleaned text and metadata together form the basic unit of a RAG
  document.

## Next Steps

In the next stage of the RAG series, this document can be:

- Split into smaller chunks
- Assigned chunk-level metadata
- Converted into embeddings
- Stored in a vector database
- Retrieved for grounded language-model responses
