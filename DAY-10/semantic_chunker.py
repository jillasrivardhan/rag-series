

from langchain_experimental.text_splitter import SemanticChunker
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from dotenv import load_dotenv

load_dotenv()

embeddings = GoogleGenerativeAIEmbeddings(
    model="models/embedding-001"
)

text = """
Python is a popular programming language.
It supports object-oriented programming.
Python is widely used in web development.

Machine learning is a branch of artificial intelligence.
It enables systems to learn from data.
Deep learning uses neural networks.
"""

splitter = SemanticChunker(
    embeddings,
    breakpoint_threshold_type="percentile"
)

chunks = splitter.split_text(text)

for i, chunk in enumerate(chunks):
    print(f"Chunk {i + 1}:\n{chunk}\n")
