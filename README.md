# RAG Series -- Day 15: RAG Evaluation (Evals)

A practical learning guide to measuring the **quality, accuracy, and
reliability** of Retrieval-Augmented Generation (RAG) applications.

## Overview

Building a RAG application is only the first step. We also need to
determine whether it retrieves the right information, produces answers
supported by that information, and behaves consistently across different
questions.

RAG evaluation helps measure both major parts of the pipeline:

-   **Retrieval:** Did the system find the right and sufficiently
    complete context?
-   **Generation:** Did the LLM produce an accurate, relevant,
    context-supported answer?

This lesson uses the Day 14 RAG application as the basis for hands-on
evaluation.

## Topics Covered

-   Why RAG evaluation is necessary
-   Retrieval evaluation and generation evaluation
-   Context Precision and Context Recall
-   Context Relevancy
-   Faithfulness
-   Answer Relevancy, Answer Correctness, and Answer Similarity
-   Precision@K, Recall@K, Hit Rate@K, MRR, and NDCG@K
-   LLM-as-a-Judge
-   Reference-based and reference-free evaluation
-   Open-source evaluation frameworks
-   Building evaluation datasets and a repeatable evaluation workflow
-   RAG evaluation versus observability

## Important Evaluation Metrics

  -----------------------------------------------------------------------
  Metric                              What it measures
  ----------------------------------- -----------------------------------
  Context Precision                   Whether relevant retrieved items
                                      are ranked ahead of irrelevant ones

  Context Recall                      Whether the retrieved context
                                      contains the information needed to
                                      answer the question

  Context Relevancy                   How much of the retrieved context
                                      is useful for the question

  Faithfulness                        Whether claims in the generated
                                      answer are supported by the
                                      retrieved context

  Answer Relevancy                    Whether the response addresses the
                                      user's question

  Answer Correctness                  Whether the response matches an
                                      expected or reference answer

  Answer Similarity                   Semantic similarity between the
                                      generated answer and reference
                                      answer

  Precision@K                         Relevant results among the top K
                                      retrieved results

  Recall@K                            Relevant results retrieved among
                                      all known relevant results

  Hit Rate@K                          Whether at least one relevant
                                      result appears in the top K

  MRR                                 How highly ranked the first
                                      relevant result is

  NDCG@K                              Ranking quality, including graded
                                      relevance
  -----------------------------------------------------------------------

**Important distinction:** Faithfulness measures consistency with the
retrieved context. It does not prove that the context itself is
factually correct. Semantic similarity also does not guarantee factual
correctness.

## Evaluation Approaches

### Retrieval evaluation

Checks whether the retriever returns useful, relevant, and sufficiently
complete context. Examples include Context Precision, Context Recall,
Hit Rate, MRR, and NDCG.

### Generation evaluation

Checks the quality of the LLM's response. Examples include Faithfulness,
Answer Relevancy, Answer Correctness, and Semantic Similarity.

### LLM-as-a-Judge

An evaluator LLM receives the question, retrieved context, and generated
answer, then scores the response against defined criteria and may
provide an explanation.

LLM judges can make mistakes, vary between models, and add compute or
API costs. Validate their results against manually reviewed examples.

### Reference-based and reference-free evaluation

-   **Reference-based:** Compares the generated response with an
    expected answer or ground truth.
-   **Reference-free:** Uses the question, retrieved context, and
    generated response to assess properties such as faithfulness and
    relevance without requiring a manually written reference answer for
    every query.

## Frameworks Explored

  --------------------------------------------------------------------------------------------
  Framework                                    Main strength           Useful for
  -------------------------------------------- ----------------------- -----------------------
  [Ragas](https://docs.ragas.io/)              RAG-focused evaluation  Evaluating retrieval
                                               metrics                 and generation quality

  [DeepEval](https://docs.confident-ai.com/)   Test cases, metrics,    Automated evaluation
                                               and regression testing  suites

  [Arize Phoenix](https://phoenix.arize.com/)  Tracing, observability, Inspecting application
                                               and evaluation          runs and debugging

  [TruLens](https://www.trulens.org/)          Feedback-based          Groundedness and
                                               evaluation and          relevance feedback
                                               observability           
  --------------------------------------------------------------------------------------------

The core projects are open source, but every usage path is not
automatically free. Hosted evaluator models and managed services may
incur costs. A local evaluator such as an Ollama model may avoid hosted
API charges when supported, but its speed and evaluation quality depend
on the model and hardware.

## Hands-on Workflow

The lesson demonstrates evaluating a RAG application using DeepEval and
Ragas.

1.  Prepare an evaluation dataset with questions and expected answers.
2.  Run the RAG pipeline for each question.
3.  Capture the retrieved context and generated answer.
4.  Evaluate retrieval quality.
5.  Evaluate answer faithfulness and relevance.
6.  Inspect failed cases and evaluator explanations.
7.  Change the pipeline and rerun the same dataset.
8.  Compare results across experiments.
9.  Add regression tests so improvements do not break previously working
    cases.

### Suggested evaluation dataset

Include a range of question types:

-   Simple factual questions
-   Conceptual questions
-   Multi-hop questions
-   Questions about specific details
-   Ambiguous questions
-   Out-of-scope questions
-   Unanswerable questions

The lesson recommends starting with approximately **30--50 carefully
selected questions** and expanding the dataset as failure cases are
discovered. Reference answers and evidence should be reviewed by a
human.

### Example experiment

Compare chunking configurations using the same evaluation dataset:

  Experiment     Chunk size   Overlap
  ------------ ------------ ---------
  A                     200        20
  B                     500        50
  C                    1000       100

Compare Context Precision, Context Recall, Faithfulness, Answer
Relevancy, latency, and token consumption. Do not optimize a single
metric without considering the trade-offs.

## Evaluation vs. Observability

-   **Evaluation** measures application quality using datasets, test
    cases, and metrics.
-   **Observability** helps explain what happened during a particular
    run, including retrieval time, embedding time, LLM time, token
    usage, and component errors.

Arize Phoenix is introduced as a tool for tracing, inspecting runs, and
working with evaluations and experiments.

## Practical Assignment

-   [ ] Create a golden evaluation dataset containing at least 20
    questions.
-   [ ] Include factual, conceptual, multi-hop, and unanswerable
    questions.
-   [ ] Run the Day 14 RAG application against the dataset.
-   [ ] Capture retrieved contexts and generated answers.
-   [ ] Evaluate Faithfulness and Answer Relevancy using DeepEval.
-   [ ] Evaluate Context Precision and Context Recall.
-   [ ] Try Ragas and compare its evaluation results.
-   [ ] Change chunk size and overlap, then rerun evaluation.
-   [ ] Create a report comparing the experiments.

## Key Takeaways

-   Retrieval determines what information the LLM receives.
-   Generation determines how the LLM uses that information.
-   Evaluation helps determine whether the complete system is performing
    well.
-   Scores are indicators, not absolute proof of reliability.
-   Inspect failed examples instead of relying only on aggregate scores.
-   Reuse the same evaluation dataset when comparing system changes.

## Next in the Series

**Day 16 -- Advanced Retrieval Techniques in RAG:** Reranking, Hybrid
Search, Query Expansion, and improving retrieval quality.

------------------------------------------------------------------------

*Part of the RAG learning series. This README summarizes the Day 15
lesson and its practical exercises.*
