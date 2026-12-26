
from rag import (llm , RAGState)

def analysis_agent(state: RAGState):

    context = "\n\n".join(
        doc.page_content
        for doc in state["documents"]
    )

    prompt = f"""
    You are a research analyst.

    Answer using only the retrieved context.
    Do not invent facts.

    Question:
    {state["question"]}

    Context:
    {context}

    Previous analysis:
    {state.get("analysis", "")}

    Evaluator feedback:
    {state.get("review_feedback", "")}

    Improve the analysis using the feedback.
    If evidence is insufficient, clearly state it.
    """

    response = llm.invoke(prompt)

    return {
        "analysis": response.content
    }