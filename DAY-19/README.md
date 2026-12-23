# RAG Series – Day 20: Agentic RAG

> **Topic:** Query Routing, Tool Calling, Adaptive Retrieval, Self-Correction, and Intelligent RAG Workflows

## Overview

Traditional RAG generally follows a predefined retrieval pipeline. However, not every user question needs the same source or retrieval process.

For example:
- “What is RAG?” may be answered directly by a general-purpose LLM.
- “Summarize my uploaded PDF” requires document retrieval.
- “Find the latest developments in RAG” requires web search.
- “Compare my PDF with the latest research” may require multiple sources and reasoning.

**Agentic RAG** combines Retrieval-Augmented Generation with AI-agent decision-making. It allows a system to decide whether retrieval is needed, select a knowledge source or tool, evaluate the results, and take corrective steps when the evidence is insufficient.

## Learning Objectives

By the end of this lesson, you should be able to:

- Explain the difference between Traditional RAG and Agentic RAG.
- Understand agents, tools, state, planning, and evaluation.
- Implement the idea of query routing.
- Understand how tool calling works.
- Explain adaptive retrieval, CRAG, and Self-RAG.
- Build a conditional retrieval workflow with LangGraph.
- Add document grading and query rewriting.
- Apply retry limits, monitoring, and basic production safeguards.

## 1. Traditional RAG vs. Agentic RAG

| Traditional RAG | Agentic RAG |
|---|---|
| Usually follows a predefined workflow | Can follow a dynamic workflow |
| Uses a configured retriever | Can select from different tools |
| Retrieval is generally part of the fixed pipeline | Can decide when retrieval is needed |
| Limited retrieval correction | Can rewrite queries and retry |
| Mostly linear execution | Can use conditional paths and loops |

**Example:** A question asking for the latest RAG developments compared with an uploaded PDF may require the system to retrieve from the PDF, search the web, compare evidence, and decide whether more information is needed. A fixed document-only pipeline cannot complete that workflow by itself.

## 2. Core Components of Agentic RAG

| Component | Responsibility |
|---|---|
| LLM | Understands questions and makes decisions |
| Agent | Controls the workflow |
| Retriever | Finds relevant documents |
| Tools | Provides search and external capabilities |
| Planner | Determines the steps required |
| Evaluator | Checks retrieval or answer quality |
| Memory | Maintains relevant conversation context |
| State | Stores information between workflow steps |

### Agent

An agent is an LLM-powered system that can choose an action based on the current task and available tools.

### Tools

Tools are approved functions that let an agent interact with external systems. Examples include vector database search, web search, PDF retrieval, database queries, calculators, and APIs.

### State

State stores information used across workflow steps, such as the original question, retrieved documents, answer, retry count, and retrieval status.

### Evaluator

An evaluator checks whether retrieved documents or generated answers meet the required criteria. If retrieval is poor, the workflow can rewrite the query or try another source.

## 3. Query Routing

Query routing determines which knowledge source or processing path should handle a user query.

| User query | Possible route |
|---|---|
| What is RAG? | General LLM |
| Explain my uploaded PDF | PDF retriever |
| What are the latest RAG developments? | Web search |
| What is our company's leave policy? | Company knowledge base |

### Routing workflow

1. Receive the user query.
2. Analyze its intent.
3. Identify the appropriate source.
4. Route the query to the selected tool.
5. Retrieve the required information.
6. Generate the response.

A simple rule-based router can be useful for learning. More flexible systems can use an LLM with structured output to select from a predefined set of routes.

**When is routing useful?**
- Applications with multiple knowledge sources.
- Enterprise assistants.
- Research agents.
- Customer support systems.
- Applications combining internal documents and external information.

## 4. Tool Calling

Tool calling allows an LLM to request the execution of predefined functions.

For example, an agent with `document_search`, `web_search`, and `calculator` tools could:
1. Search the documents for project costs.
2. Extract the relevant values.
3. Request a calculation.
4. Present the result.

| Normal LLM response | LLM with tool calling |
|---|---|
| Generates text | Can request function execution |
| Uses the prompt and model knowledge | Can use configured external data sources |
| Cannot execute application functions by itself | Can request approved functions |

**Important:** Tool calling does not mean the LLM directly executes arbitrary code. The application or agent runtime validates and executes the requested tool. Never use unrestricted `eval()` on untrusted input; use a safe parser or a controlled calculation function.

## 5. Adaptive Retrieval

Adaptive retrieval changes the retrieval strategy according to the user's query and the results obtained.

A typical adaptive flow is:

1. Analyze the query.
2. Choose a retrieval strategy.
3. Retrieve documents.
4. Evaluate the results.
5. If the results are useful, generate an answer.
6. If the results are poor, change the strategy and retrieve again.

Possible strategies include using normal vector retrieval for a straightforward question, or combining internal document retrieval with web search for a question that asks for current comparisons.

Benefits include avoiding unnecessary retrieval, handling different query complexities, supporting multiple knowledge sources, and allowing corrective retrieval attempts.

## 6. Corrective RAG (CRAG)

Corrective RAG (CRAG) evaluates retrieved documents and takes corrective action when retrieval quality is insufficient.

### How CRAG works

1. Receive a user query.
2. Retrieve candidate documents.
3. Evaluate document relevance.
4. Use relevant documents.
5. Refine partially relevant context when possible.
6. If documents are irrelevant, rewrite the query or use another retrieval source.
7. Generate the final answer.

Possible corrective actions:
- Rewrite or expand the query.
- Retrieve more candidates.
- Use hybrid search.
- Search another knowledge source.
- Ask the user for clarification.

A keyword check can demonstrate the idea, but it is not a robust semantic relevance evaluator. Real implementations should use a tested relevance model, LLM grader, or another validated method.

**Important:** Bound the number of retries. If sufficient evidence cannot be found, return a clear fallback rather than looping indefinitely.

## 7. Self-RAG

Self-RAG is a research approach that introduces self-reflection into retrieval and generation.

The system considers whether retrieval is necessary and whether retrieved information supports its response.

| Self-RAG | CRAG |
|---|---|
| Focuses on self-reflection during retrieval and generation | Focuses on correcting poor retrieval |
| Considers whether retrieval is needed | Evaluates retrieved document quality |
| Evaluates evidence and generated content | Can trigger corrective retrieval actions |

These approaches are related but distinct. They can inspire practical workflows without requiring an implementation to reproduce the original research architecture exactly.

## 8. Building an Agentic RAG Workflow with LangGraph

The lesson's hands-on example uses:

- Python
- LangGraph
- LangChain
- ChromaDB
- Ollama
- An LLM for query analysis and answer generation

### Why LangGraph?

LangGraph supports stateful, multi-step workflows through:

- Nodes and edges.
- Conditional routing.
- Shared state.
- Loops.
- Checkpointing.
- Human-in-the-loop workflows.

These capabilities help control how retrieval, evaluation, rewriting, and generation happen.

### Workflow structure

The example builds a corrective retrieval workflow with these nodes:

| Node | Responsibility |
|---|---|
| Retrieve | Searches the vector store for relevant documents |
| Grade | Evaluates whether retrieved documents are relevant |
| Rewrite | Rephrases the question when retrieval is unsuccessful |
| Generate | Produces an answer using the available context |

### Implementation outline

1. **Install dependencies:** Set up LangGraph, LangChain, LangChain integrations for Ollama and Chroma, and ChromaDB.
2. **Define the state:** Store the question, retrieved documents, answer, retry count, and retrieval status.
3. **Initialize the LLM and retriever:** Connect the Ollama model and the existing Chroma collection.
4. **Create the retrieval node:** Retrieve candidate documents for the question.
5. **Create a grading node:** Use structured output to classify documents as relevant or irrelevant.
6. **Create a rewriting node:** Rewrite the question when the retrieved evidence is insufficient.
7. **Create a generation node:** Generate an answer from the available context and state when sufficient information was not found.
8. **Add conditional routing:** Generate when relevant documents are found; otherwise rewrite while retry attempts remain.
9. **Build and compile the graph:** Connect the nodes and conditional edges.
10. **Invoke the workflow:** Pass an initial state and read the generated answer.

### Simplified workflow

```text
              User Question
                    |
                    v
                 Retrieve
                    |
                    v
               Grade Results
                /         \
          Relevant       Irrelevant
             |               |
             v               v
          Generate        Rewrite Query
             |               |
             v               v
           Answer          Retrieve
```

The lesson's example sets a maximum of two retries. After the retry limit, it proceeds to generation with the available context, which may be empty; the generation prompt instructs the model to report insufficient evidence.

### Implementation considerations

The example is intended for learning. Before using a similar workflow in production:

- Preserve the original question separately from any rewritten query.
- Handle empty retrieval explicitly.
- Use structured error handling.
- Add a graph recursion limit.
- Consider an alternative source, such as web search, after failed retries.
- Test the relevance grader against human-reviewed examples.
- Consider grading documents in batches to reduce model calls.
- Use the same embedding model and vector-store configuration used during ingestion.

## 9. Traditional RAG vs. Advanced RAG vs. Agentic RAG

| Feature | Traditional RAG | Advanced RAG | Agentic RAG |
|---|---|---|---|
| Basic retrieval | Yes | Yes | Yes |
| Hybrid search | Optional | Common | Optional |
| Reranking | Optional | Common | Optional |
| Metadata filtering | Optional | Common | Optional |
| Query routing | Usually fixed | May be used | Dynamic decisions |
| Tool calling | Not essential | Not essential | Common |
| Conditional loops | Usually no | Sometimes | Common |
| Retrieval self-correction | Limited | Can be configured | Common capability |
| Dynamic planning | No | Limited | Yes |

- **Traditional RAG** connects retrieval with generation.
- **Advanced RAG** improves retrieval quality and efficiency.
- **Agentic RAG** adds decision-making and dynamic workflows.

Agentic RAG can use the advanced retrieval techniques covered in previous lessons.

## 10. When Should You Use Agentic RAG?

| Application | Possible approach |
|---|---|
| Simple PDF chatbot | Traditional RAG |
| Technical documentation search | Advanced RAG |
| Enterprise knowledge assistant | Advanced or Agentic RAG |
| Research assistant with web search | Agentic RAG |
| Multi-source information assistant | Agentic RAG |
| Complex questions requiring multiple retrieval steps | Agentic RAG |

### Advantages

- Flexible retrieval strategies.
- Dynamic tool selection.
- Ability to correct poor retrieval.
- Support for multi-source research.
- Better support for complex, multi-step questions.

### Challenges

- More complex architecture.
- Additional LLM calls.
- Potentially higher latency and cost.
- More difficult debugging.
- Risk of incorrect tool selection.
- Need for safeguards against endless loops.

**Practical recommendation:** Do not convert every RAG application into an agent. Start with a reliable retrieval pipeline and add agentic capabilities only when they solve a measurable problem.

## 11. Production Considerations

### Bound every loop

Set a maximum retry count. Never allow unlimited retrieval retries.

### Validate tool calls

Allow the agent to access only approved tools, and validate tool inputs before execution.

### Track agent decisions

Log useful information such as:
- Original query and selected route.
- Tools invoked.
- Retrieved document IDs.
- Retry count.
- Final answer.
- Execution time.

### Handle tool failures

If web search or a vector database is unavailable, provide a controlled fallback.

### Evaluate every stage

In addition to the Day 15 RAG evaluation metrics, track:
- Routing accuracy.
- Tool selection accuracy.
- Tool failure rate.
- Number of retrieval retries.
- Total agent execution time.

### Protect against prompt injection

Retrieved documents and external webpages may contain malicious instructions. Treat retrieved content as untrusted data, not instructions that override system instructions. Limit tool permissions and validate actions before execution.

## 12. Hands-on Assignment

Build a small Agentic RAG application using LangGraph and an existing ChromaDB + Ollama project.

- [ ] Understand the difference between Traditional RAG and Agentic RAG.
- [ ] Create a LangGraph state for the RAG application.
- [ ] Implement a document retrieval tool.
- [ ] Create a query routing mechanism.
- [ ] Add a document relevance grading node.
- [ ] Implement query rewriting when retrieval fails.
- [ ] Add a maximum retry limit.
- [ ] Implement a generation node.
- [ ] Add a second knowledge source, such as web search.
- [ ] Track tool calls and agent decisions.
- [ ] Test questions that require multiple retrieval steps.
- [ ] Evaluate retrieval quality and final answer faithfulness.

## 13. Important Concepts to Remember

| Concept | Meaning |
|---|---|
| Agentic RAG | LLM-powered decision-making around retrieval |
| Query Routing | Selects the appropriate knowledge source |
| Tool Calling | Allows an LLM to request approved function execution |
| Adaptive Retrieval | Changes retrieval strategy based on the situation |
| CRAG | Evaluates and corrects poor retrieval |
| Self-RAG | Uses self-reflection to guide retrieval and generation |
| LangGraph | Builds stateful, conditional agent workflows |

## Key Takeaways

After Day 20, you should be able to:

- Explain how Agentic RAG differs from Traditional RAG.
- Understand how agents use tools.
- Build a query router.
- Understand adaptive retrieval.
- Explain CRAG and Self-RAG.
- Build a conditional retrieval workflow using LangGraph.
- Add retrieval evaluation and query rewriting.
- Recognize the challenges of production agentic systems.

> Traditional RAG retrieves information and generates an answer. Agentic RAG adds a decision-making workflow that determines what information to retrieve, which tools to use, and whether additional evidence is needed.

**The goal isn't simply to make RAG more complicated. It's to make retrieval more intelligent.**

## Next: Day 21

**Advanced Agentic RAG – Multi-Agent RAG, Agent Collaboration, Planning, Reflection, and Human-in-the-Loop.**

We'll explore how multiple specialized agents can work together—for example, a research agent gathering information, a retrieval agent searching the knowledge base, an evaluation agent checking evidence, and a writing agent preparing the final report.
