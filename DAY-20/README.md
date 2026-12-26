# Day 21: Advanced Agentic RAG – Multi-Agent Systems, Collaboration, Planning & Reflection

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![LangGraph](https://img.shields.io/badge/LangGraph-1C3C3C?style=for-the-badge)
![LangChain](https://img.shields.io/badge/LangChain-1C3C3C?style=for-the-badge)
![ChromaDB](https://img.shields.io/badge/ChromaDB-Vector%20Database-blueviolet?style=for-the-badge)
![Ollama](https://img.shields.io/badge/Ollama-Local%20LLM-black?style=for-the-badge)

## 📌 Overview

Welcome to **Day 21 of the RAG Learning Series!**

In this lesson, we explore how multiple specialized AI agents can collaborate to solve complex Retrieval-Augmented Generation (RAG) tasks.

Traditional RAG systems generally follow a straightforward pipeline:

**User Query → Retriever → LLM → Final Answer**

However, complex tasks may require multiple capabilities, including research, information retrieval, analysis, evaluation, and report generation.

This is where **Multi-Agent RAG** becomes useful.

We'll understand multi-agent architectures, agent communication, planning, reflection, human-in-the-loop workflows, and implement a practical multi-agent RAG system using Python and LangGraph.

## 🎯 Learning Objectives

By the end of this lesson, you will understand:

- What Multi-Agent RAG is and why it is useful.
- How multiple specialized agents collaborate.
- Different multi-agent design patterns.
- How agents communicate using shared state.
- Handoffs vs. Agents as Tools.
- Planning and task decomposition.
- Reflection and self-correction.
- Human-in-the-loop workflows.
- Building a multi-agent RAG application using LangGraph.
- Challenges and best practices when designing multi-agent systems.

## 📚 Topics Covered

### 1. Introduction to Multi-Agent RAG

- Traditional RAG vs. Multi-Agent RAG.
- Why single-agent architectures struggle with complex tasks.
- Benefits of specialized agents.
- Real-world applications of Multi-Agent RAG.

### 2. Multi-Agent RAG Architecture

Understanding the responsibilities of different agents:

| Agent | Responsibility |
|---|---|
| Supervisor Agent | Coordinates the workflow and assigns tasks. |
| Research Agent | Collects relevant information. |
| Retrieval Agent | Retrieves relevant documents from the knowledge base. |
| Evaluator Agent | Checks evidence, relevance, and accuracy. |
| Writer Agent | Generates the final structured response. |

### 3. Multi-Agent Design Patterns

Four important architectures:

- **Supervisor Pattern:** A central agent coordinates specialized agents.
- **Sequential Pattern:** Agents execute tasks one after another.
- **Parallel Pattern:** Multiple agents execute independent tasks simultaneously.
- **Hierarchical Pattern:** Supervisors manage groups of specialized agents.

### 4. Agent Communication

Understanding how agents exchange information:

- Shared State.
- Messages and tool calls.
- Agent handoffs.
- Agents as Tools.
- Information sharing between specialized agents.

### 5. Planning in Multi-Agent Systems

- Breaking complex tasks into smaller subtasks.
- Assigning responsibilities to specialized agents.
- Creating execution plans.
- Coordinating task dependencies.

### 6. Reflection and Self-Correction

- Reviewing initial agent outputs.
- Evaluating factual accuracy.
- Providing feedback.
- Revising incorrect or incomplete responses.
- Implementing retry limits to prevent infinite loops.

### 7. Human-in-the-Loop Workflows

- Understanding human approval mechanisms.
- Pausing workflows for human review.
- Approving or rejecting agent outputs.
- Implementing interrupts and checkpoints in LangGraph.

### 8. Practical Implementation Using LangGraph

Building a simplified Multi-Agent RAG application with four specialized agents:

1. Retrieval Agent
2. Analysis Agent
3. Evaluator Agent
4. Writer Agent

Implementation includes:

- Initializing Ollama models.
- Connecting ChromaDB.
- Defining shared state using `TypedDict`.
- Creating specialized agent nodes.
- Implementing reflection and feedback loops.
- Configuring conditional routing.
- Connecting agents using LangGraph.
- Executing the complete workflow.

## 🏗️ Multi-Agent RAG Architecture

The practical implementation follows this workflow:

```text
             User Question
                   |
                   v
            Retrieval Agent
                   |
                   v
             ChromaDB
                   |
                   v
             Analysis Agent
                   |
                   v
             Evaluator Agent
                   |
             +-----+-----+
             |           |
          Approved     Rejected
             |           |
             |           v
             |     Analysis Agent
             |      (Revision)
             |           |
             |           v
             |     Evaluator Agent
             |           |
             +-----+-----+
                   |
                   v
              Writer Agent
                   |
                   v
             Final Answer
```

The evaluator reviews the analysis and either approves it or sends feedback for revision. The workflow uses a retry limit to prevent endless execution.

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| LangGraph | Multi-agent workflow orchestration |
| LangChain | LLM and retrieval integration |
| Ollama | Running local language models |
| Gemma 3 (1B) | Language model for analysis and generation |
| Nomic Embed Text | Text embedding generation |
| ChromaDB | Vector database for document retrieval |

## ⚙️ Installation and Setup

### Step 1: Install Dependencies

```bash
pip install langgraph langchain langchain-ollama langchain-chroma chromadb
```

### Step 2: Install Ollama Models

Make sure Ollama is installed and running.

Pull the required models:

```bash
ollama pull qwen2.5:3b
ollama pull nomic-embed-text
```

### Step 3: Prepare Your Vector Database

The implementation assumes you already have documents embedded in a ChromaDB collection named:

```text
rag_collection
```

The database is accessed through:

```python
Chroma(
    collection_name="rag_collection",
    embedding_function=embeddings,
    persist_directory="./chroma_db"
)
```

### Step 4: Execute the Application

Run the Python implementation after configuring the vector database and models.

The workflow retrieves documents, analyzes them, evaluates the analysis, performs revisions when necessary, and generates the final response.

## 💡 Key Concepts and Important Takeaways

| Concept | Key Takeaway |
|---|---|
| Multi-Agent RAG | Multiple specialized agents collaborate on complex tasks. |
| Supervisor Pattern | A central agent coordinates the execution. |
| Sequential Agents | Tasks execute in a predefined sequence. |
| Parallel Agents | Independent tasks execute simultaneously. |
| Shared State | Agents exchange information through common state. |
| Handoffs | Control transfers from one agent to another. |
| Agents as Tools | A manager calls another agent and receives its output. |
| Planning | Complex tasks are divided into smaller subtasks. |
| Reflection | Agents review and improve their previous outputs. |
| Human-in-the-Loop | Humans approve important decisions before execution continues. |

## ⚖️ Single-Agent RAG vs. Multi-Agent RAG

| Feature | Single-Agent RAG | Multi-Agent RAG |
|---|---|---|
| Agents | One | Multiple |
| Complexity | Lower | Higher |
| Coordination | Simple | Requires orchestration |
| Execution | Straightforward | Sequential, parallel, or hierarchical |
| Cost | Generally lower | Generally higher |
| Best Use Case | Focused questions | Complex tasks requiring specialized capabilities |

**Important:** More agents do not automatically mean better results. Use multiple agents only when task specialization and coordination provide meaningful benefits.

## ⚠️ Challenges in Multi-Agent RAG

| Challenge | Possible Solution |
|---|---|
| High API costs | Reduce unnecessary agent calls. |
| Slow execution | Use parallel execution where appropriate. |
| Conflicting outputs | Introduce evaluation and coordination. |
| Infinite loops | Implement retry and recursion limits. |
| Hallucinations | Ground responses in retrieved evidence. |
| Large context | Pass only relevant information between agents. |
| Security risks | Validate permissions and isolate user data. |


**Requirements:**

1. Accept questions from users.
2. Retrieve relevant information from ChromaDB.
3. Use an Analysis Agent to understand retrieved documents.
4. Use an Evaluator Agent to verify the analysis.
5. Allow the Analysis Agent to revise its response.
6. Use a Writer Agent to generate the final answer.
7. Display the final answer with source references.


## 📖 Learning Outcome

After completing Day 21, you should be able to design a basic Multi-Agent RAG architecture, divide complex tasks among specialized agents, coordinate their execution using LangGraph, and implement evaluation and reflection loops to improve answer quality.


**Today's Key Takeaway:**

Multi-Agent RAG is not simply about adding more agents. It is about dividing complex responsibilities, coordinating execution, sharing information, and verifying results.

