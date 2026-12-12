
def chunk_text(text, chunk_size=100, overlap=20):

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
Retrieval Augmented Generation is a technique
that combines information retrieval with
large language models. It helps LLMs generate
answers using external knowledge.
"""

chunks = chunk_text(text, chunk_size=10, overlap=2)

for i, chunk in enumerate(chunks):
    print(f"Chunk {i + 1}: {chunk}")
