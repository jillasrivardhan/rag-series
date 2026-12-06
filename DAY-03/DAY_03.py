
# Day 3: End-to-end RAG architecture simulation
# Uses only Python's standard library.

import re

# 1. DOCUMENT SOURCES
documents = [
    {
        "source": "leave_policy.txt",
        "text": (
            "Employees receive 20 days of annual leave "
            "per calendar year. Leave requests must be "
            "submitted to the manager at least 5 working "
            "days in advance."
        ),
    },
    {
        "source": "remote_work.txt",
        "text": (
            "Employees can work remotely up to 2 days "
            "per week with manager approval."
        ),
    },
    {
        "source": "expense_policy.txt",
        "text": (
            "Business travel expenses must be submitted "
            "within 30 days with valid receipts."
        ),
    },
]


# 2. SIMPLE TEXT CLEANING
def clean_text(text):
    text = text.lower()
    text = re.sub(r"[^a-z0-9\s]", " ", text)
    return re.sub(r"\s+", " ", text).strip()


# 3. CHUNKING
def create_chunks(documents):
    chunks = []

    for document in documents:
        words = document["text"].split()

        # Small demonstration: chunks of 12 words.
        chunk_size = 12

        for start in range(0, len(words), chunk_size):
            chunk_text = " ".join(
                words[start:start + chunk_size]
            )

            chunks.append({
                "text": chunk_text,
                "source": document["source"],
            })

    return chunks


# 4. INDEXING
def build_index(chunks):
    index = []

    for chunk in chunks:
        index.append({
            "text": chunk["text"],
            "source": chunk["source"],
            "terms": set(clean_text(chunk["text"]).split()),
        })

    return index


# 5. RETRIEVAL
def retrieve(question, index, top_k=2):
    question_terms = set(clean_text(question).split())
    results = []

    for item in index:
        score = len(question_terms & item["terms"])

        if score > 0:
            results.append({
                "text": item["text"],
                "source": item["source"],
                "score": score,
            })

    results.sort(
        key=lambda item: item["score"],
        reverse=True
    )

    return results[:top_k]


# 6. PROMPT CONSTRUCTION
def build_prompt(question, retrieved_chunks):
    context = "\n".join(
        chunk["text"] for chunk in retrieved_chunks
    )

    prompt = f"""
Answer the question using only the context below.
If the answer is not present, say you do not know.

Context:
{context}

Question:
{question}

Answer:
"""
    return prompt


# 7. SIMULATED GENERATION
def generate_demo_answer(retrieved_chunks):
    if not retrieved_chunks:
        return "I don't know based on the available documents."

    return (
        "Relevant information was retrieved. "
        "A real LLM would now use the constructed prompt "
        "to generate a natural-language answer."
    )


# 8. RUN THE COMPLETE PIPELINE
if __name__ == "__main__":
    print("STEP 1: Loading documents")
    print(f"Loaded {len(documents)} documents")

    print("\nSTEP 2: Creating chunks")
    chunks = create_chunks(documents)
    print(f"Created {len(chunks)} chunks")

    print("\nSTEP 3: Building index")
    index = build_index(chunks)
    print(f"Indexed {len(index)} chunks")

    question = "How many annual leave days do employees get?"

    print("\nSTEP 4: User question")
    print(question)

    print("\nSTEP 5: Retrieving relevant chunks")
    retrieved = retrieve(question, index)

    for result in retrieved:
        print(f"Score: {result['score']}")
        print(f"Source: {result['source']}")
        print(f"Text: {result['text']}\n")

    print("\nSTEP 6: Building prompt")
    prompt = build_prompt(question, retrieved)
    print(prompt)

    print("\nSTEP 7: Generating response")
    answer = generate_demo_answer(retrieved)
    print(answer)

    print("\nSTEP 8: Sources")
    for source in sorted(
        {item["source"] for item in retrieved}
    ):
        print(source)
