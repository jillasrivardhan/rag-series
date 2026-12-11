
from importlib import import_module

try:
    count_tokens = import_module("DAY_02").count_tokens
except ModuleNotFoundError:
    def count_tokens(text: str) -> int:
        """Fallback whitespace-based token estimate when DAY_02 is unavailable."""
        return len(text.split())

def calculate_token_budget(
    system_prompt: str,
    question: str,
    retrieved_context: str,
    chat_history: str,
    context_limit: int,
    expected_output_tokens: int
):
    system_tokens = count_tokens(system_prompt)
    question_tokens = count_tokens(question)
    context_tokens = count_tokens(retrieved_context)
    history_tokens = count_tokens(chat_history)

    input_tokens = (
        system_tokens
        + question_tokens
        + context_tokens
        + history_tokens
    )

    remaining = (
        context_limit
        - input_tokens
        - expected_output_tokens
    )

    print("\n----- TOKEN BUDGET -----")
    print("System:", system_tokens)
    print("Question:", question_tokens)
    print("Retrieved context:", context_tokens)
    print("Chat history:", history_tokens)
    print("Total estimated input:", input_tokens)
    print("Reserved output:", expected_output_tokens)
    print("Remaining:", remaining)

    if remaining < 0:
        print("WARNING: Token budget exceeded!")
    else:
        print("Token budget is within the limit.")


calculate_token_budget(
    system_prompt="Answer using only the supplied company documents.",
    question="How many annual leave days do employees receive?",
    retrieved_context=(
        "Employees receive 20 days of annual leave. "
        "Leave requests must be approved by the manager."
    ),
    chat_history="",
    context_limit=8000,
    expected_output_tokens=500
)
