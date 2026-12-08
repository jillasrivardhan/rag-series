
# RAG Engineering - Day 4

A beginner-friendly modular Python project
that demonstrates a simplified RAG workflow.

## Features

- Load a text document
- Split text into chunks
- Retrieve relevant chunks using keyword matching
- Construct a prompt

## Setup

Create a virtual environment:

python -m venv .venv

Activate it, then install dependencies:

python -m pip install -r requirements.txt

## Run

python main.py

## Note

This project uses keyword matching rather than
semantic vector search and does not call a real LLM.
