import sys
import os

# Get the project root
project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Add DAY-14 to Python path
day14_path = os.path.join(project_root, "DAY-14")
sys.path.insert(0, day14_path)

# Import from DAY-14/main.py
from main import rag_chain, retriever


def run_rag_for_evaluation(question):

    # Retrieve documents
    retrieved_docs = retriever.invoke(question)

    # Extract retrieved text
    contexts = [
        doc.page_content for doc in retrieved_docs
    ]

    # Generate answer using retrieved context
    context_text = "\n\n".join(contexts)

    answer = rag_chain.invoke(question)

    return {
        "question": question,
        "retrieved_context": contexts,
        "answer": answer
    }
