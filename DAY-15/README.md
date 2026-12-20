# RAG Series -- Day 15: RAG Evaluation (Evals)

> **Measuring the quality, accuracy, and reliability of
> Retrieval-Augmented Generation systems.**

Welcome to Day 15 of the RAG learning series! In the previous lessons,
we built an end-to-end RAG application using Python, LangChain,
ChromaDB, Ollama, and an LLM. This lesson focuses on an essential next
step: evaluating whether the application retrieves the right information
and generates reliable, context-supported answers.

------------------------------------------------------------------------

## 📌 Overview

A RAG application producing an answer does not necessarily mean it is
working correctly. It may retrieve irrelevant chunks, miss important
information, or generate unsupported claims.

**RAG Evaluation** is the process of systematically measuring the
quality of both retrieval and generation so that weaknesses can be
identified and the application can be improved.

This lesson covers the evaluation metrics, frameworks, datasets, and
workflows commonly used to assess RAG applications.

## 🎯 Learning Objectives

By the end of this lesson, you will understand how to:

-   Explain why RAG evaluation is necessary.
-   Evaluate retrieval and generation independently.
-   Understand important RAG and information-retrieval metrics.
-   Identify unsupported answers and potential hallucinations.
-   Explain LLM-as-a-Judge evaluation.
-   Distinguish reference-based from reference-free evaluation.
-   Explore open-source evaluation frameworks.
-   Build a golden evaluation dataset.
-   Use evaluation results to improve a RAG pipeline.
-   Understand the difference between evaluation and observability.

## 🧩 1. Why RAG Evaluation Matters

A RAG pipeline can fail at several stages:

  -----------------------------------------------------------------------
  Potential issue                     Impact
  ----------------------------------- -----------------------------------
  Poor chunking                       Important information may be split
                                      or lost.

  Poor embeddings                     Semantically related content may
                                      not be represented effectively.

  Poor retrieval                      Irrelevant chunks may be returned.

  Missing context                     The retriever may miss facts needed
                                      for an answer.

  Hallucination                       The LLM may produce unsupported
                                      information.

  Poor prompting                      The model may misunderstand the
                                      task.

  Inconsistent output                 Similar questions may receive
                                      inconsistent answers.
  -----------------------------------------------------------------------

Evaluation helps identify where problems occur instead of judging the
system only by how convincing its final answer looks.

## 🔍 2. The Two Main Areas of RAG Evaluation

### Retrieval evaluation

Measures whether the retriever finds relevant and sufficiently complete
information from the knowledge base.

Examples:

-   Context Precision
-   Context Recall
-   Context Relevancy
-   Precision@K and Recall@K
-   Hit Rate@K
-   Mean Reciprocal Rank (MRR)
-   Normalized Discounted Cumulative Gain (NDCG@K)

### Generation evaluation

Measures whether the LLM uses the retrieved information appropriately
and produces a useful answer.

Examples:

-   Faithfulness
-   Answer Relevancy
-   Answer Correctness
-   Answer Similarity

A RAG system can retrieve good context but generate a poor answer. It
can also generate a plausible answer despite retrieving irrelevant
information. Both stages therefore need to be evaluated.

## 📊 3. Important RAG Evaluation Metrics

  -----------------------------------------------------------------------
  Metric                  Evaluation area         What it measures
  ----------------------- ----------------------- -----------------------
  Context Precision       Retrieval               Whether relevant
                                                  retrieved items are
                                                  ranked ahead of
                                                  irrelevant ones.

  Context Recall          Retrieval               Whether the retrieved
                                                  context contains the
                                                  information needed to
                                                  answer the question.

  Context Relevancy       Retrieval               How much of the
                                                  retrieved information
                                                  is useful for the
                                                  question.

  Faithfulness            Generation              Whether answer claims
                                                  are supported by the
                                                  retrieved context.

  Answer Relevancy        Generation              Whether the response
                                                  addresses the user's
                                                  question.

  Answer Correctness      Generation              Whether the answer
                                                  matches the expected or
                                                  reference answer.

  Answer Similarity       Generation              Semantic similarity
                                                  between generated and
                                                  reference answers.
  -----------------------------------------------------------------------

### Additional information-retrieval metrics

  -----------------------------------------------------------------------
  Metric                              Meaning
  ----------------------------------- -----------------------------------
  Precision@K                         Proportion of the top K retrieved
                                      results that are relevant.

  Recall@K                            Proportion of all known relevant
                                      results retrieved in the top K.

  Hit Rate@K                          Whether at least one relevant
                                      result appears in the top K.

  MRR                                 How highly ranked the first
                                      relevant result is, averaged across
                                      queries.

  NDCG@K                              Ranking quality, giving more weight
                                      to highly relevant results near the
                                      top.
  -----------------------------------------------------------------------

**Important distinctions:**

-   Faithfulness measures support from the retrieved context; it does
    not prove that the context itself is factually correct.
-   Answer Similarity does not guarantee factual correctness.
-   Context Precision and Context Recall assess different aspects of
    retrieval: ranking quality and information completeness.

## ⚖️ 4. LLM-as-a-Judge

LLM-as-a-Judge uses one language model to evaluate the output of another
model.

An evaluator can receive:

1.  The user's question.
2.  The retrieved context.
3.  The generated answer.
4.  Evaluation criteria.

It then produces scores and, in many workflows, explanations for
dimensions such as faithfulness, relevance, or correctness.

**Advantages**

-   Automates evaluation across many examples.
-   Can assess answers with different wording.
-   Can provide explanations alongside scores.
-   Reduces the amount of manual review required.

**Limitations**

-   Evaluator models can make mistakes.
-   Scores may vary between models or runs.
-   Hosted evaluators can incur API costs.
-   Biases in the evaluator can affect judgments.

Use human-reviewed examples to validate evaluator quality. Treat
automated scores as useful signals, not unquestionable ground truth.

## 🗂️ 5. Reference-Based vs. Reference-Free Evaluation

  -----------------------------------------------------------------------
  Approach                How it works            Examples
  ----------------------- ----------------------- -----------------------
  Reference-based         Compares results with   Answer Correctness,
                          an expected answer or   Answer Similarity, some
                          ground truth.           Context Recall and
                                                  Precision workflows.

  Reference-free          Evaluates using the     Faithfulness and Answer
                          question, retrieved     Relevancy.
                          context, and generated  
                          answer without          
                          requiring a reference   
                          answer for every query. 
  -----------------------------------------------------------------------

Reference-based evaluation is useful when reliable expected answers are
available. Reference-free evaluation is useful when manually writing
answers for every possible query is impractical.

The exact inputs required depend on the metric and framework version.

## 🛠️ 6. Open-Source RAG Evaluation Frameworks

The following projects provide useful capabilities for evaluating and
debugging LLM and RAG applications.

### Ragas

**Best for:** RAG-focused evaluation metrics.

Ragas provides metrics for evaluating retrieval quality, response
quality, and faithfulness.

-   Context Precision
-   Context Recall
-   Faithfulness
-   Response Relevancy
-   Noise Sensitivity

Resources: [Documentation](https://docs.ragas.io/) ·
[GitHub](https://github.com/explodinggradients/ragas)

### DeepEval

**Best for:** Automated evaluation tests and regression testing.

DeepEval provides test cases, evaluation metrics, and workflows that can
be integrated into development and testing.

-   Faithfulness
-   Answer Relevancy
-   Contextual Precision
-   Contextual Recall
-   Contextual Relevancy
-   Custom metrics and test cases

Resources: [Documentation](https://deepeval.com/) ·
[GitHub](https://github.com/confident-ai/deepeval)

### Arize Phoenix

**Best for:** Tracing, observability, and inspecting application runs.

Phoenix helps developers inspect LLM application traces, work with
evaluations, and compare experiments.

Resources: [Documentation](https://arize.com/docs/phoenix) ·
[GitHub](https://github.com/Arize-ai/phoenix)

### TruLens

**Best for:** Feedback-based evaluation and observability.

TruLens provides evaluation and tracing capabilities, including feedback
related to groundedness and relevance.

Resources: [Documentation](https://www.trulens.org/) ·
[GitHub](https://github.com/truera/trulens)

### Framework comparison

  -----------------------------------------------------------------------
  Framework               Main strength           Useful for
  ----------------------- ----------------------- -----------------------
  Ragas                   RAG-specific metrics    Measuring retrieval and
                                                  generation quality

  DeepEval                Testing and evaluation  Automated test suites
                                                  and regression checks

  Phoenix                 Tracing and             Debugging and
                          visualization           inspecting application
                                                  runs

  TruLens                 Feedback-based          Groundedness,
                          evaluation              relevance, and tracing
  -----------------------------------------------------------------------

**Are they free?** Their core projects are open source, but not every
model or hosted service is free. Using a hosted LLM as an evaluator may
incur API costs. A supported local evaluator through Ollama can avoid
hosted evaluator API charges, although speed and evaluation quality
depend on the model and available hardware.

## 🧪 7. Hands-on: Evaluate a RAG Application with DeepEval

The lesson applies evaluation to the RAG application developed on Day
14.

### Step 1: Install DeepEval

``` bash
pip install -U deepeval
```

### Step 2: Prepare an evaluation dataset

Create a collection of questions and manually reviewed expected answers.
The lesson includes example questions about RAG, embeddings, vector
databases, and the stages of RAG.

### Step 3: Connect the RAG pipeline

For each question, capture three important outputs:

-   The original question.
-   The retrieved document chunks.
-   The generated answer.

Make sure the answer is generated from the same retrieved chunks that
are recorded for evaluation. Avoid retrieving once for logging and then
independently retrieving again inside the generation chain.

### Step 4: Create evaluation test cases

DeepEval's `LLMTestCase` can represent an interaction using fields such
as:

  Field                 Meaning
  --------------------- -----------------------------------------
  `input`               User question
  `actual_output`       Answer generated by the RAG application
  `expected_output`     Reference answer
  `retrieval_context`   Retrieved text chunks

The lesson explores these metrics:

-   Faithfulness
-   Answer Relevancy
-   Contextual Relevancy
-   Contextual Precision
-   Contextual Recall

### Step 5: Configure an evaluator model

Many evaluation metrics use an LLM-as-a-Judge approach. Configure a
supported judge model before running them. A hosted model may incur API
costs; a supported local model can be configured through an integration
such as Ollama.

Check the current setup instructions: [DeepEval evaluation
models](https://deepeval.com/docs/evaluation-llms).

### Step 6: Inspect the results

Do not stop at the aggregate scores. Inspect low-scoring examples and
evaluator explanations to determine whether the issue comes from
retrieval, generation, or the evaluation setup.

**Version note:** DeepEval APIs and metric requirements can change. In
particular, contextual precision and recall workflows require
appropriate reference information. Check the current documentation
before running the example.

## 📈 8. Hands-on: Explore Ragas

Ragas provides another approach to RAG evaluation.

### Basic workflow

1.  Install Ragas and the dataset dependencies.
2.  Prepare questions, retrieved contexts, generated responses, and
    reference answers as required by the selected metrics.
3.  Select metrics such as Faithfulness, Context Precision, Context
    Recall, and Response Relevancy.
4.  Run the evaluation using the API supported by your installed
    version.
5.  Review and compare the results.

Resources: [Ragas documentation](https://docs.ragas.io/)

**Version note:** Ragas has evolved its metric collections and
evaluation APIs. Imports and workflows can differ between versions, so
use the current documentation rather than assuming older examples will
work unchanged.

## 🧾 9. Creating a Good Evaluation Dataset

A reliable evaluation process starts with a carefully designed dataset.
A small or unrepresentative test set can produce misleading results.

Include different question types:

  Test category     Example
  ----------------- -----------------------------------------------
  Simple factual    What is RAG?
  Conceptual        Why are embeddings used?
  Multi-hop         How do chunking and embeddings work together?
  Specific detail   What is the default chunk overlap?
  Out of scope      What is the capital of Japan?
  Ambiguous         What does retrieval mean?
  Unanswerable      What is the author's phone number?

### Golden dataset

A Golden Dataset is a carefully prepared collection of evaluation
examples. It can contain:

-   User questions.
-   Expected answers.
-   Relevant source documents or evidence.
-   Relevant chunk identifiers.
-   Question categories.

Start with around **30--50 carefully selected questions** and expand the
dataset as you discover new failure cases. Four examples may demonstrate
the workflow, but they are not enough to establish production
reliability.

### Why unanswerable questions matter

If the answer is not present in the knowledge base, the system should
avoid inventing information. Test whether it can communicate that the
information was not found in the provided documents.

## 🔧 10. Improving a RAG System Using Evaluation Results

Evaluation becomes valuable when its results guide improvements.

  -----------------------------------------------------------------------
  Evaluation issue                    What to investigate
  ----------------------------------- -----------------------------------
  Low Context Precision               Improve ranking, filtering, or
                                      reranking.

  Low Context Recall                  Increase candidate retrieval or
                                      improve chunking and search.

  Low Context Relevancy               Review chunk size, Top-K, and
                                      retrieval strategy.

  Low Faithfulness                    Improve context quality and
                                      grounding instructions.

  Low Answer Relevancy                Improve the prompt and
                                      answer-generation behavior.

  Low Answer Correctness              Inspect retrieval, context, and
                                      generation together.
  -----------------------------------------------------------------------

### Example: Compare chunking configurations

Use the same evaluation dataset for every experiment.

  Experiment     Chunk size   Overlap
  ------------ ------------ ---------
  A                     200        20
  B                     500        50
  C                    1000       100

Compare Context Precision, Context Recall, Faithfulness, Answer
Relevancy, latency, and token consumption.

Do not optimize only one metric. The best configuration depends on the
application's quality, speed, and cost requirements.

## 🔭 11. RAG Evaluation vs. RAG Observability

These concepts are related but serve different purposes.

  -----------------------------------------------------------------------
  Evaluation                          Observability
  ----------------------------------- -----------------------------------
  Measures application quality.       Helps explain application
                                      execution.

  Uses datasets, test cases, and      Uses traces, logs, timings, and
  metrics.                            execution details.

  Helps identify quality regressions. Helps locate bottlenecks and
                                      runtime failures.
  -----------------------------------------------------------------------

For example, evaluation can show that a RAG application gives poor
answers. Observability can help investigate retrieval time, embedding
time, LLM latency, token usage, and component errors.

Arize Phoenix is one tool that supports tracing, evaluation, and
experiment inspection.

Resource: [Arize Phoenix documentation](https://arize.com/docs/phoenix)

## 🔁 12. A Reliable RAG Evaluation Workflow

A repeatable evaluation process can follow these steps:

1.  **Create a dataset:** Prepare representative questions and reference
    answers.
2.  **Run the RAG application:** Execute the same test questions against
    the pipeline.
3.  **Capture intermediate outputs:** Save retrieved chunks and
    generated answers.
4.  **Evaluate retrieval:** Measure precision, recall, and context
    relevance.
5.  **Evaluate generation:** Measure faithfulness, answer relevance, and
    correctness.
6.  **Analyze failures:** Identify whether retrieval or generation
    caused the issue.
7.  **Improve the system:** Adjust chunking, embeddings, retrievers,
    prompts, or models.
8.  **Run evaluations again:** Compare results using the same dataset.
9.  **Perform regression testing:** Check that changes have not broken
    previously working cases.

Repeat this workflow whenever significant changes are made to the RAG
pipeline.

## 💡 13. Which Framework Should You Learn First?

A practical learning order:

1.  **Ragas:** Understand RAG evaluation metrics and how to assess
    retrieval and generation.
2.  **DeepEval:** Build automated evaluation tests and regression
    checks.
3.  **Arize Phoenix:** Explore tracing, debugging, and experiment
    inspection.
4.  **TruLens:** Learn another approach to feedback-based evaluation and
    groundedness.

You do not need to learn all four frameworks at once. Start with the
fundamentals, then apply the tools as your RAG projects become more
complex.

## ⚠️ 14. Common Evaluation Mistakes

1.  Evaluating only the final generated answer.
2.  Ignoring retrieval quality.
3.  Using too few or unrepresentative test questions.
4.  Trusting LLM judges without human validation.
5.  Assuming semantic similarity means factual correctness.
6.  Ignoring unanswerable questions.
7.  Comparing models with different evaluation datasets.
8.  Optimizing one metric while damaging another.
9.  Ignoring latency and evaluation costs.
10. Failing to run regression tests after pipeline changes.

Evaluation scores are indicators of quality, not absolute proof of
reliability.

## ✅ 15. Day 15 Practical Assignment

-   [ ] Create a golden evaluation dataset containing at least 20
    questions.
-   [ ] Include factual, conceptual, multi-hop, and unanswerable
    questions.
-   [ ] Run your Day 14 RAG application against the dataset.
-   [ ] Capture retrieved contexts and generated answers.
-   [ ] Evaluate Faithfulness and Answer Relevancy using DeepEval.
-   [ ] Evaluate Context Precision and Context Recall.
-   [ ] Try Ragas and compare its evaluation results.
-   [ ] Change chunk size and overlap, then rerun the evaluation.
-   [ ] Create a report comparing the different experiments.

## 🧠 16. Key Takeaways

  Concept              What it helps us understand
  -------------------- ----------------------------------------------
  RAG Evaluation       Overall quality of a RAG system
  Context Precision    Ranking quality of retrieved information
  Context Recall       Completeness of retrieved information
  Context Relevancy    Usefulness of retrieved context
  Faithfulness         Whether answers are supported by context
  Answer Relevancy     Whether answers address the question
  Answer Correctness   Whether answers match expected information
  LLM-as-a-Judge       Using an LLM to evaluate another LLM
  Golden Dataset       A reusable collection of evaluation examples
  Observability        Understanding application execution

### Final takeaway

Building a RAG application is only the first step. Building one that
consistently retrieves relevant information, generates grounded answers,
and performs reliably across different questions is the real challenge.

Remember:

-   **Retrieval** determines what information the LLM receives.
-   **Generation** determines how the LLM uses that information.
-   **Evaluation** helps determine whether the complete system is
    performing well.

## 🚀 Coming Next -- Day 16

**Advanced Retrieval Techniques in RAG -- Reranking, Hybrid Search,
Query Expansion, and Improving Retrieval Quality.**

We'll move beyond basic similarity search and explore techniques used to
make real-world RAG systems more accurate and reliable.

------------------------------------------------------------------------

*Part of the RAG learning series -- Day 15.*
