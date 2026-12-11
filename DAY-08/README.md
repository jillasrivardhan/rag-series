# DAY-08: Tokenization and Token Budgeting

A practical introduction to how text is tokenized and how to estimate
whether an LLM prompt fits within a model's context window. These concepts
are useful when building RAG applications, where instructions, questions,
retrieved passages, and chat history all compete for context space.

## What You'll Learn

- How `tiktoken` encodes text into token IDs
- How to inspect the text piece represented by each token
- How to estimate prompt input size and reserve space for a response
- Why token counts depend on the tokenizer and should be treated as estimates

## Project Structure

```text
DAY-08/
├── main.py           # Encodes sample text with the GPT-4o tokenizer
├── token_budget.py   # Estimates prompt usage and remaining context
├── requirements.txt  # Python dependency for this lesson
├── README.md
└── LINKEDIN_POST.md  # Ready-to-share post about this lesson
```

## Prerequisites

- Python 3.11 or newer
- `pip`

Install the lesson dependency from the repository root:

```powershell
python -m pip install -r .\DAY-08\requirements.txt
```

## Run the Examples

From the repository root:

```powershell
python .\DAY-08\main.py
python .\DAY-08\token_budget.py
```

### Tokenization

`main.py` uses `tiktoken` with the `gpt-4o` encoding. It prints the sample
text, its token IDs, the total token count, and the decoded text piece for
each token.

### Token budget

`token_budget.py` counts tokens for four prompt components:

- System prompt
- User question
- Retrieved context
- Chat history

It adds those counts, subtracts them and the expected output reservation
from the configured context limit, then reports whether the estimate is
within that limit.

The script tries to use `count_tokens` from `DAY_02`. If that module is
not importable, it falls back to counting whitespace-separated words.
That fallback is only a rough estimate; it is not equivalent to a
model-specific tokenizer. For dependable budget calculations, use a
tokenizer that matches the model used by your application.

## Why Token Budgets Matter in RAG

A RAG application places retrieved passages alongside instructions,
questions, and sometimes conversation history. If the combined input
and reserved response exceed the model's context limit, the application
may need to reduce or select the context before sending the request.
Token budgeting helps make those trade-offs visible.

## Key Takeaways

- Tokens are the units a model tokenizer uses to represent text.
- Token counts can vary with the tokenizer and model.
- The full prompt and the expected response both need to fit within the
  context limit.
- A whitespace-based count is a rough fallback, not an accurate model
  token count.

## Next Steps

Try changing the sample prompt, retrieved context, context limit, and
reserved output size. Observe how each change affects the remaining
budget, then consider how a RAG application could trim or rank retrieved
passages before constructing its final prompt.
