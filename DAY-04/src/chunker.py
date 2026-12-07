
def create_chunks(text, chunk_size=10):
    words = text.split()
    chunks = []

    for start in range(0, len(words), chunk_size):
        chunk = " ".join(
            words[start:start + chunk_size]
        )
        chunks.append(chunk)

    return chunks
