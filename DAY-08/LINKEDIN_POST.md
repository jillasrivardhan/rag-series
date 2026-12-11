## LinkedIn Post

How does an AI model decide how much text it can process?

For Day 08 of my RAG learning series, I explored **tokens and context
budgets**:

- Tokenizing text with `tiktoken`
- Viewing token IDs and their text pieces
- Estimating the space used by prompts, questions, retrieved context,
  and chat history
- Reserving room for the model's response

This is a small but important part of building reliable RAG applications:
all the information we send to a model has to fit within its context
limit.

One useful takeaway: a word-count estimate is not the same as a
model-specific token count.

More hands-on learning, one day at a time! 🚀

#RAG #GenerativeAI #LLM #Python #LearningInPublic
