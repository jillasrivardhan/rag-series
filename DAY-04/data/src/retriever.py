
def retrieve(question, chunks, top_k=2):
    question_words = set(question.lower().split())
    results = []

    for chunk in chunks:
        chunk_words = set(chunk.lower().split())
        score = len(question_words & chunk_words)

        if score > 0:
            results.append((score, chunk))

    results.sort(
        key=lambda item: item[0],
        reverse=True
    )

    return [
        chunk for score, chunk in results[:top_k]
    ]
