
from src.loader import load_document
from src.chunker import create_chunks
from src.retriever import retrieve
from src.prompt import build_prompt


def main():
    # Load document
    text = load_document("data/sample.txt")
    print("Document loaded successfully.")

    # Create chunks
    chunks = create_chunks(text, chunk_size=10)
    print(f"Created {len(chunks)} chunks.")

    # Ask a question
    question = "What are embeddings?"

    # Retrieve relevant chunks
    results = retrieve(question, chunks, top_k=2)

    print("\nRetrieved chunks:")
    for result in results:
        print("-", result)

    # Build prompt
    prompt = build_prompt(question, results)

    print("\nGenerated prompt:")
    print(prompt)


if __name__ == "__main__":
    main()
