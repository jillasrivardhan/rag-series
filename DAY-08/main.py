
import tiktoken

# Load an encoding used by GPT-4o
encoding = tiktoken.encoding_for_model("gpt-4o")

text = "I love learning Python and building RAG applications."

# Convert text into token IDs
token_ids = encoding.encode(text)

print("Original text:")
print(text)

print("\nToken IDs:")
print(token_ids)

print("\nToken count:")
print(len(token_ids))

print("\nToken pieces:")
for token_id in token_ids:
    print(token_id, "->", encoding.decode([token_id]))
