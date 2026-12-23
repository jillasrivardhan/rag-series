from pydantic import BaseModel
from typing import Literal, cast

from main import RAGState
from main import llm



class RelevanceGrade(BaseModel):

    decision: Literal["relevant", "irrelevant"]

grader = llm.with_structured_output(
    RelevanceGrade
)


def grade_documents(state: RAGState):

    question = state["question"]

    documents = state["documents"]

    relevant_documents = []

    for document in documents:

        prompt = f"""
        Question:
        {question}

        Document:
        {document.page_content}

        Is this document relevant to the question?

        Return relevant or irrelevant.
        """

        result = cast(RelevanceGrade, grader.invoke(prompt))

        if result.decision == "relevant":
            relevant_documents.append(document)

    status = (
        "relevant"
        if relevant_documents
        else "irrelevant"
    )

    return {
        "documents": relevant_documents,
        "retrieval_status": status
    }

def rewrite_query(state: RAGState):

    question = state["question"]

    prompt = f"""
    Rewrite the following question to improve
    document retrieval.

    Original question:
    {question}

    Return only the rewritten question.
    """

    response = llm.invoke(prompt)

    return {
        "question": response.content,
        "retry_count": state["retry_count"] + 1
    }