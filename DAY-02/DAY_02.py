

import tiktoken

# Select a tokenizer encoding
encoding = tiktoken.encoding_for_model("gpt-4o")

def count_tokens(text):
    tokens = encoding.encode(text)
    return len(tokens)

# Example texts
texts = [
    "Hello, how are you?",
    "Retrieval Augmented Generation",
    "Artificial Intelligence is changing the world.",
    "Embeddings convert text into numerical vectors."
]

for text in texts:
    print("Text:", text)
    print("Token count:", count_tokens(text))
    print("-" * 40)



def show_tokens(text):

    tokens = encoding.encode(text)

    print("Original text:", text)
    print("Token IDs:", tokens)
    print("Token pieces:")

    for token in tokens:
        print(encoding.decode([token]))

show_tokens("RAG is interesting!")