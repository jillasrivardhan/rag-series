# Day 9: Chunking Fundamentals in RAG

## 📌 Introduction

Chunking is one of the most important steps in a Retrieval-Augmented Generation (RAG) pipeline.

When working with large documents, passing the entire content directly to an LLM is not always practical because models have context window limitations.

**Chunking** solves this problem by dividing large documents into smaller, manageable sections. These sections can then be converted into embeddings and stored in a vector database for efficient retrieval.

In this lesson, we explore different chunking strategies and implement a basic chunking technique using Python.

---

## 🎯 Learning Objectives

By the end of this lesson, you will understand:

- Why chunking is necessary in RAG.
- What fixed-size chunking is.
- The importance of chunk size and overlap.
- How token-based chunking works.
- How to implement a basic chunking technique using Python.
- How chunking improves information retrieval.

---

## 1. What Is Chunking?

Chunking is the process of splitting a large document into smaller sections called **chunks**.

Instead of processing an entire document, a RAG system divides it into smaller pieces and retrieves only the relevant chunks based on the user's query.

### Example

Consider the following document:

```text
Python is a programming language.
It is easy to learn and widely used.
Python supports machine learning.
Python is also used in web development.
```

After chunking:

**Chunk 1:**
```text
Python is a programming language.
It is easy to learn.
```

**Chunk 2:**
```text
It is easy to learn and widely used.
Python supports machine learning.
```

**Chunk 3:**
```text
Python supports machine learning.
Python is also used in web development.
```

Each chunk can be processed and retrieved independently.

---

## 2. Why Is Chunking Important?

Chunking is necessary for several reasons:

1. **Context Window Limitations:** LLMs have a maximum amount of text they can process at once.
2. **Better Retrieval:** Smaller sections make it easier to identify relevant information.
3. **Meaningful Embeddings:** Smaller text sections can produce more focused embeddings.
4. **Reduced Unnecessary Context:** Only relevant chunks need to be passed to the LLM.
5. **Improved Efficiency:** Helps manage processing, retrieval, and token consumption.

---

## 3. Fixed-Size Chunking

Fixed-size chunking divides a document into smaller sections based on a predefined size.

For example, if the chunk size is 100 words, each chunk contains approximately 100 words.

### Advantages

- Easy to implement.
- Simple to understand.
- Provides consistent chunk sizes.

### Disadvantages

- May split sentences or paragraphs.
- Can separate related information.
- May lose contextual meaning.

---

## 4. Chunk Size and Chunk Overlap

These are two important parameters in chunking.

### Chunk Size

Chunk size determines how much text each chunk contains.

Example:
- Chunk size = 100 words
- Chunk size = 200 words

A smaller chunk may provide more focused information, while a larger chunk may preserve more context.

### Chunk Overlap

Chunk overlap determines how much text is repeated between consecutive chunks.

For example:

```text
Chunk 1: Python is easy to learn and widely used.

Chunk 2: widely used in data science and machine learning.
```

Here, the phrase **"widely used"** appears in both chunks.

### Why Is Overlap Needed?

- Preserves contextual information.
- Reduces the chances of losing important details at chunk boundaries.
- Helps maintain continuity between related sections.

---

## 5. Token-Based Chunking

Token-based chunking divides documents according to the number of tokens rather than words or characters.

A token is a small unit of text processed by an LLM.

A token can represent:
- A complete word.
- Part of a word.
- Punctuation.
- A character or group of characters.

**Important:** One token is not always equal to one word.

### Why Use Token-Based Chunking?

- Aligns chunk sizes with LLM token limits.
- Provides better control over input size.
- Helps manage API token consumption.
- Makes context window management easier.

---

## 6. Python Implementation: Fixed-Size Chunking with Overlap

Let's implement a basic chunking technique using Python.

```python
def chunk_text(text, chunk_size, overlap):

    words = text.split()
    chunks = []

    start = 0

    while start < len(words):

        end = start + chunk_size

        chunk = words[start:end]

        chunks.append(" ".join(chunk))

        start += chunk_size - overlap

    return chunks


text = """
Python is a popular programming language.
It is widely used in machine learning,
data science, web development, and automation.
"""

chunks = chunk_text(
    text,
    chunk_size=5,
    overlap=2
)

for i, chunk in enumerate(chunks):
    print(f"Chunk {i + 1}: {chunk}")
```

### How Does It Work?

1. `text.split()` converts the text into a list of words.
2. `chunk_size` determines the number of words in each chunk.
3. `overlap` determines how many words are repeated.
4. The `while` loop creates chunks until all words are processed.
5. `start += chunk_size - overlap` moves the starting position forward while preserving overlap.

**Note:** This is a basic word-based implementation for learning purposes. It does not perform actual tokenizer-based splitting or preserve sentence boundaries automatically.

---

## 7. Chunking in the RAG Pipeline

Chunking is an important step between document extraction and embedding generation.

The general RAG workflow looks like this:

```text
Load Documents
      ↓
Extract Text
      ↓
Split into Chunks
      ↓
Generate Embeddings
      ↓
Store in Vector Database
      ↓
Retrieve Relevant Chunks
      ↓
Pass Context to LLM
      ↓
Generate Answer
```

Each chunk is converted into an embedding and stored in a vector database. When a user asks a question, the system retrieves relevant chunks and provides them as context to the LLM.

---

## 8. Practice Tasks

Try these exercises to strengthen your understanding:

- Experiment with different chunk sizes, such as 50, 100, and 200 words.
- Try different overlap values, such as 0, 10, and 20 words.
- Observe how the number of generated chunks changes.
- Compare chunking with and without overlap.
- Test how chunk boundaries affect the preservation of information.

---

## 9. Key Takeaways

- Chunking divides large documents into smaller, manageable sections.
- Fixed-size chunking splits text using a predefined size.
- Chunk size determines how much information each chunk contains.
- Chunk overlap helps preserve context between consecutive chunks.
- Token-based chunking aligns better with LLM token limitations.
- Choosing the right chunk size and overlap is important for effective retrieval.

**Remember:** Smaller chunks are not always better. The ideal chunk size depends on the document structure, content, and retrieval requirements.

---

## 🚀 What's Next?

**Day 10: Advanced Chunking Strategies**

In the next lesson, we will explore:

- Recursive Character Text Splitting.
- Sentence Splitting.
- Semantic Chunking.

These techniques help create more meaningful chunks and improve retrieval quality in RAG applications.

---

## 📚 Learning Journey

**30 Days of RAG – Learning by Building**

This repository documents my journey of understanding Retrieval-Augmented Generation, from fundamentals to practical implementation.

Stay tuned for the next lesson!

⭐ If you find this repository helpful, consider giving it a star.