
from deepeval.test_case import LLMTestCase
from deepeval.metrics import (
    FaithfulnessMetric,
    AnswerRelevancyMetric,
    ContextualRelevancyMetric,
    ContextualPrecisionMetric,
    ContextualRecallMetric
)

from eval_dataset import evaluation_dataset
from main import run_rag_for_evaluation


# Initialize evaluation metrics

faithfulness = FaithfulnessMetric(
    threshold=0.7
)

answer_relevancy = AnswerRelevancyMetric(
    threshold=0.7
)

context_relevancy = ContextualRelevancyMetric(
    threshold=0.7
)

context_precision = ContextualPrecisionMetric(
    threshold=0.7
)

context_recall = ContextualRecallMetric(
    threshold=0.7
)


metrics = [
    faithfulness,
    answer_relevancy,
    context_relevancy,
    context_precision,
    context_recall
]


# Evaluate each question

for item in evaluation_dataset:

    result = run_rag_for_evaluation(
        item["question"]
    )

    test_case = LLMTestCase(
        input=result["question"],
        actual_output=result["answer"],
        expected_output=item["expected_answer"],
        retrieval_context=result["retrieved_context"]
    )

    print("\nQuestion:", item["question"])

    for metric in metrics:

        metric.measure(test_case)

        print(
            metric.__class__.__name__,
            "Score:", metric.score,
            "Reason:", metric.reason
        )
