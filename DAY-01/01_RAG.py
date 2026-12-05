
# ------------------------------------------------
# DAY 01 - RAG (Retrieval Augmented Generation)
# ------------------------------------------------

# ------------------------------------------------
# Knowledge Base (Documents)
# ------------------------------------------------

documents = [
    {
        "id": 1,
        "text": "Python is a programming language used "
                "for AI, machine learning and web development."
    },
    {
        "id": 2,
        "text": "RAG stands for Retrieval Augmented Generation. "
                "It retrieves external information for LLMs."
    },
    {
        "id": 3,
        "text": "Embeddings convert text into numerical vectors "
                "that represent semantic meaning."
    },
    {
        "id": 4,
        "text": "A vector database stores and searches vector "
                "representations efficiently."
    }
]

# ------------------------------------------------
# Retrieve documents based on a query
# ------------------------------------------------

def retrieve_documents(query, documents):

    query_words = set(query.lower().split())

    results = []

    for document in documents:

        text = document["text"].lower()

        score = 0

        for word in query_words:
            if word in text:
                score += 1

        results.append({
            "document": document["text"],
            "score": score
        })

    results.sort(
        key=lambda x: x["score"],
        reverse=True
    )

    return [
        item for item in results
        if item["score"] > 0
    ]


while True:

    query = input("\nAsk a question: ")

    if query.lower() == "exit":
        break

    results = retrieve_documents(
        query,
        documents
    )

    print("\nRetrieved documents:")

    for result in results:
        print(
            result["document"],
            "| Score:",
            result["score"]
        )