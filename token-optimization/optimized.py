# optimized.py

conversation_summary = """
The conversation is about learning Python concepts.
"""

relevant_docs = """
Python decorators allow functions to modify the behavior of other functions.
They are commonly used for logging, authentication, caching, and validation.
"""

system_prompt = """
You are a helpful AI assistant.
"""

user_query = """
Explain Python decorators with examples.
"""

optimized_prompt = (
    system_prompt
    + conversation_summary
    + relevant_docs
    + user_query
)

token_estimate = len(optimized_prompt.split())

print("=" * 50)
print("AFTER OPTIMIZATION")
print("=" * 50)
print(f"Estimated Tokens: {token_estimate}")
print(f"Characters: {len(optimized_prompt)}")

reduction = ((8205 - token_estimate) / 8205) * 100

print(f"Token Reduction: {reduction:.2f}%")