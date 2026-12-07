
def build_prompt(question, retrieved_chunks):
    context = "\n".join(retrieved_chunks)

    return f"""
Answer the question using only the context.
If the context does not contain the answer,
say you do not know.

Context:
{context}

Question:
{question}

Answer:
"""
