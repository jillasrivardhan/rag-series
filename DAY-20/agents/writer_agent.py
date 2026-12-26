from rag import (llm , RAGState)

def writer_agent(state: RAGState):

    prompt = f"""
    You are a professional technical writer.

    Prepare a clear and structured final answer.

    User question:
    {state["question"]}

    Analysis:
    {state["analysis"]}

    Evaluation:
    {state["review_feedback"]}

    Do not introduce facts that are
    not supported by the analysis.
    """

    response = llm.invoke(prompt)

    return {
        "final_answer": response.content
    }