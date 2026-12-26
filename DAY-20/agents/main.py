
from langgraph.graph import StateGraph, START, END
from rag import (llm , RAGState)

from rag import retrieval_agent
from evaluator_agent import evaluator_agent
from analysis_agent import analysis_agent
from writer_agent import writer_agent

def review_router(state: RAGState):

    if state["approved"]:
        return "write"

    if state["retry_count"] < 2:
        return "revise"

    return "write"


workflow = StateGraph(RAGState)

workflow.add_node("retrieve", retrieval_agent)
workflow.add_node("analyze", analysis_agent)
workflow.add_node("evaluate", evaluator_agent)
workflow.add_node("write", writer_agent)

workflow.add_edge(START, "retrieve")
workflow.add_edge("retrieve", "analyze")
workflow.add_edge("analyze", "evaluate")

workflow.add_conditional_edges(
    "evaluate",
    review_router,
    {
        "revise": "analyze",
        "write": "write"
    }
)

workflow.add_edge("write", END)

app = workflow.compile()

result = app.invoke(
    {
        "question": "What is RAG evaluation?",
        "documents": [],
        "analysis": "",
        "review_feedback": "",
        "approved": False,
        "retry_count": 0,
        "final_answer": ""
    },
    config={"recursion_limit": 15}
)

print(result["final_answer"])