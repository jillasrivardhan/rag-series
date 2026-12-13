# Chunking Strategies in RAG

A beginner-friendly guide to why chunking matters in Retrieval-Augmented
Generation (RAG) and how different strategies divide documents while
preserving useful context.

## Table of Contents

-   [Introduction](#introduction)
-   [Why Different Strategies?](#why-different-strategies)
-   [Types of Chunking](#types-of-chunking)
    -   [1. Character-Based Chunking](#1-character-based-chunking)
    -   [2. Recursive Character Text
        Splitting](#2-recursive-character-text-splitting)
    -   [3. Sentence-Based Chunking](#3-sentence-based-chunking)
    -   [4. Semantic Chunking](#4-semantic-chunking)
-   [Comparison](#comparison)
-   [Key Takeaways](#key-takeaways)

## Introduction

Chunking is an important step in a RAG pipeline. It divides large
documents into smaller pieces so relevant information can be retrieved
when a user asks a question.

Chunking is not simply about making text smaller. A good strategy should
also preserve useful context and relationships between ideas.

## Why Different Strategies?

Not all documents have the same structure: - A novel contains paragraphs
and sentences. - A PDF may contain headings, tables, and sections. - A
research paper contains technical information. - A website contains
headings, lists, and paragraphs.

Using the same strategy for every document may cause important context
to be lost. The chunking technique should suit the document's structure
and content.

## Types of Chunking

### 1. Character-Based Chunking

Character-based chunking divides text using a predefined number of
characters.

**Example configuration:** - Chunk size: 100 characters - Overlap: 20
characters

Each chunk contains approximately 100 characters, with 20 characters
shared between consecutive chunks.

**Advantages** - Simple to implement. - Easy to control chunk length. -
Useful for basic text processing.

**Disadvantages** - May split words and sentences. - Does not understand
the meaning of the text.

### 2. Recursive Character Text Splitting

Recursive character text splitting is one of the commonly used
strategies in LangChain.

Rather than splitting text at arbitrary positions immediately, it tries
different separators in a particular order. It attempts to preserve
larger, meaningful sections first. If a section is still too large, it
moves to smaller separators.

**Typical separator order:** 1. Paragraph breaks: `\n\n` 2. Line breaks:
`\n` 3. Spaces: `` 4. Individual characters

This approach attempts to keep paragraphs and other meaningful sections
together whenever possible.

### 3. Sentence-Based Chunking

Sentence-based chunking divides a document according to sentence
boundaries rather than a fixed number of characters.

**Original text:**

``` text
RAG combines retrieval and generation.
It retrieves relevant information.
The LLM uses that information to answer questions.
```

**Possible chunks:**

Chunk 1:

``` text
RAG combines retrieval and generation.
```

Chunk 2:

``` text
It retrieves relevant information.
```

Chunk 3:

``` text
The LLM uses that information to answer questions.
```

This approach keeps complete sentences together instead of cutting text
at arbitrary character positions.

### 4. Semantic Chunking

Semantic chunking is a more advanced strategy. It divides text based on
meaning and context rather than only character or word count.

**How does it work?** 1. Divide the document into smaller sentences. 2.
Generate embeddings for those sentences. 3. Compare the semantic
similarity between consecutive sentences. 4. Identify significant
changes in meaning. 5. Create chunks based on those changes.

**Example input:**

``` text
Python is a programming language.
Python supports object-oriented programming.
Machine learning uses algorithms to learn from data.
Neural networks are used in deep learning.
```

**Possible semantic chunks:**

**Chunk 1 -- Python Programming** - Python is a programming language. -
Python supports object-oriented programming.

**Chunk 2 -- Machine Learning** - Machine learning uses algorithms to
learn from data. - Neural networks are used in deep learning.

The goal is to keep related information together. Semantic chunking uses
embeddings to identify meaningful changes between sentences and help
determine where chunks should be separated.

**Important note:** Semantic boundaries depend on the embedding model,
threshold configuration, and input document. The output is not
guaranteed to match the example grouping exactly.

## Comparison

  -----------------------------------------------------------------------
  Strategy                How It Splits Text      Main Characteristic
  ----------------------- ----------------------- -----------------------
  Character-Based         Fixed number of         Simple, but may break
                          characters              sentences or words

  Recursive Character     Uses separators in      Attempts to preserve
                          order                   larger text sections

  Sentence-Based          Sentence boundaries     Keeps complete
                                                  sentences together

  Semantic                Changes in meaning and  Uses embeddings to
                          context                 group related content
  -----------------------------------------------------------------------

## Key Takeaways

-   Different documents have different structures, so one chunking
    strategy may not work well for every document.
-   Character-based chunking is simple but does not understand text
    meaning.
-   Recursive character text splitting tries larger separators before
    smaller ones.
-   Sentence-based chunking uses sentence boundaries to divide text.
-   Semantic chunking uses embeddings to identify meaningful changes in
    context.
-   The goal is to create useful pieces of text while preserving the
    context needed for retrieval.

------------------------------------------------------------------------

*This README is a conceptual learning guide to four chunking strategies
used in RAG. It explains their approaches and examples; it does not
include a complete code implementation or benchmark comparison.*
