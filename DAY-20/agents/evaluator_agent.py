
from rag import (llm , RAGState)


def evaluator_agent(state: RAGState):

    context = "\n\n".join(
        doc.page_content
        for doc in state["documents"]
    )

    prompt = f"""
    You are an independent answer evaluator.

    Check whether the analysis is:
    1. Relevant to the question.
    2. Supported by the retrieved context.
    3. Free from unsupported factual claims.

    Question:
    {state["question"]}

    Context:
    {context}

    Analysis:
    {state["analysis"]}

    Respond in this format:

    APPROVED: YES or NO
    FEEDBACK: Your explanation
    """

    response = llm.invoke(prompt)
    content = response.content
    if isinstance(content, str):
        result = content
    elif isinstance(content, list):
        result = "\n".join(
            item if isinstance(item, str) else item.get("text", "")
            for item in content
            if isinstance(item, (str, dict))
        )
    else:
        result = str(content)

    approved = "APPROVED: YES" in result.upper()

    return {
        "approved": approved,
        "review_feedback": result,
        "retry_count": state["retry_count"] + (
            0 if approved else 1
        )
    }