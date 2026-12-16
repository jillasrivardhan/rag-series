from main import vector_store

mmr_retriever = vector_store.as_retriever(
    search_type="mmr",
    search_kwargs={
        "k": 3,
        "fetch_k": 10,
        "lambda_mult": 0.5
    }
)

query = "Explain artificial intelligence and machine learning."

results = mmr_retriever.invoke(query)

for i, doc in enumerate(results):
    print(f"Document {i + 1}:")
    print(doc.page_content)
    print()
