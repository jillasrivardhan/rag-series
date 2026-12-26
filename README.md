# RAG Series – Learn Retrieval-Augmented Generation from the Ground Up

A hands-on, day-by-day learning repository covering **Retrieval-Augmented Generation (RAG)** — from understanding the fundamentals to building advanced RAG applications.

This repository combines theoretical explanations with practical Python implementations to help developers understand how RAG works and how its individual components fit together.

## What You'll Learn

- Understanding RAG and LLM limitations.
- Document ingestion, parsing, and preprocessing.
- Tokenization and token budgeting.
- Chunking fundamentals and advanced chunking strategies.
- Embeddings and semantic search.
- Vector databases and retrievers.
- Building an end-to-end RAG pipeline.
- RAG evaluation and performance optimization.
- Advanced retrieval techniques.
- Agentic RAG and intelligent retrieval workflows.

## Learning Roadmap

| Day | Topic | Description |
|---|---|---|
| [Day 01](DAY-01/) | Understanding RAG | Introduction to RAG, architecture, and workflow. |
| [Day 02](DAY-02/) | LLM Limitations | Understanding LLM limitations and tokens. |
| [Day 03](DAY-03/) | RAG Architecture | Exploring indexing and query pipelines. |
| [Day 04](DAY-04/) | RAG Engineering | Building a basic RAG workflow using Python. |
| [Day 05](DAY-05/) | Document Ingestion | Document sources and ingestion architecture. |
| [Day 06](DAY-06/) | Document Parsing | Extracting information from PDF and DOCX files. |
| [Day 07](DAY-07/) | Document Cleaning | Text preprocessing, normalization, and metadata. |
| [Day 08](DAY-08/) | Tokenization | Tokenization and token budget management. |
| [Day 09](DAY-09/) | Chunking Fundamentals | Fixed-size chunking, chunk size, and overlap. |
| [Day 10](DAY-10/) | Chunking Strategies | Character, recursive, sentence, and semantic chunking. |
| [Day 11](DAY-11/) | Embeddings | Understanding embeddings and semantic similarity. |
| [Day 12](DAY-12/) | Vector Databases | Vector storage and similarity search. |
| [Day 13](DAY-13/) | Advanced Retrieval | Multi-query retrieval and MMR. |
| [Day 14](DAY-14/) | End-to-End RAG | Building a complete RAG application. |
| [Day 15](DAY-15/) | RAG Evaluation | Understanding evaluation metrics and quality measurement. |
| [Day 16](DAY-16/) | RAG Evaluation in Practice | Evaluation frameworks, datasets, and testing approaches. |
| [Day 17](DAY-17/) | Advanced RAG Retrieval | Metadata filtering and parent document retrieval. |
| [Day 18](DAY-18/) | RAG Optimization | Improving retrieval quality, latency, and performance. |
| [Day 19](DAY-19/) | Agentic RAG | Query routing, tool calling, adaptive retrieval, and self-correction. |

## Repository Structure

```text
rag-series/
│
├── DAY-01/
├── DAY-02/
├── DAY-03/
├── DAY-04/
├── DAY-05/
├── DAY-06/
├── DAY-07/
├── DAY-08/
├── DAY-09/
├── DAY-10/
├── DAY-11/
├── DAY-12/
├── DAY-13/
├── DAY-14/
├── DAY-15/
├── DAY-16/
├── DAY-17/
├── DAY-18/
├── DAY-19/
│
├── requirements.txt
├── pyproject.toml
├── .python-version
├── .gitignore
└── LICENSE
```

Each day contains its own learning materials and, where applicable, practical Python implementations.

## Technologies & Tools

The series explores several technologies used in modern RAG applications:

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| LangChain | RAG orchestration and document processing |
| ChromaDB | Vector storage and retrieval |
| Ollama | Running LLMs and embedding models locally |
| Hugging Face | Embedding models |
| PyPDF | PDF document extraction |
| python-docx | DOCX document processing |
| tiktoken | Tokenization and token counting |
| BeautifulSoup | HTML parsing |

*Not every technology is used in every lesson.*

## Getting Started

### 1. Clone the Repository

```bash
git clone https://github.com/jillasrivardhan/rag-series.git

cd rag-series
```

### 2. Create a Virtual Environment

```bash
python -m venv .venv
```

Activate the environment.

**Windows:**

```bash
.venv\Scripts\activate
```

**Linux / macOS:**

```bash
source .venv/bin/activate
```

### 3. Install Dependencies

```bash
python -m pip install -r requirements.txt
```

Some individual lessons may have additional dependencies. Check their respective folders before running the examples.

### 4. Start Learning

Begin with `DAY-01` and progress through the lessons in sequence.

Read the explanations, explore the Python implementations, and experiment with the examples to strengthen your understanding.

## Who Is This Repository For?

- Beginners starting their journey with RAG.
- Python developers exploring Generative AI.
- Students interested in LLM-powered applications.
- Developers looking to understand advanced RAG architectures.
- Anyone interested in building practical AI applications.

Basic Python knowledge is recommended.

## Learning Approach

This repository follows a practical, progressive learning approach:

1. Understand the concept.
2. Explore its architecture and workflow.
3. Study the implementation.
4. Run the examples.
5. Experiment with different approaches.
6. Connect individual concepts to build complete RAG applications.

## Contributing

Contributions and suggestions are welcome!

- Report bugs or issues.
- Suggest improvements to existing lessons.
- Add practical examples.
- Improve documentation.
- Share useful learning resources.

Feel free to fork this repository and submit a pull request.

## License

This project is distributed under the license available in the [LICENSE](LICENSE) file.

## Connect With Me

- **GitHub:** [Jilla Srivardhan](https://github.com/jillasrivardhan)
- **LinkedIn:** [Jilla Srivardhan](https://www.linkedin.com/in/jilla-srivardhan/)

---

**Keep Learning. Keep Building. Keep Exploring AI.**

This repository is a continuous learning journey into Retrieval-Augmented Generation, with the goal of understanding the concepts and building practical, reliable AI applications.
