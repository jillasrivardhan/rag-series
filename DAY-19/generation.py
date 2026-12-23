from main import RAGState
from main import llm

def generate_answer(state: RAGState):

    question = state["question"]

    context = "\n\n".join(
        doc.page_content
        for doc in state["documents"]
    )

    prompt = f"""
    Answer the question using the provided context.

    If the answer is not supported by the context,
    clearly say that sufficient information was not found.

    Context:
    {context}

    Question:
    {question}
    """

    response = llm.invoke(prompt)

    return {
        "answer": response.content
    }

def decide_next_step(state: RAGState):

    if state["retrieval_status"] == "relevant":
        return "generate"

    if state["retry_count"] < 2:
        return "rewrite"

    return "generate"