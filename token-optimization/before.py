# before.py

conversation_history = """
User: Hello
Assistant: Hi!
""" * 500

documentation = """
Python is a programming language.
""" * 1000

system_prompt = """
You are a helpful AI assistant.
Always answer politely.
Use markdown formatting.
""" * 100

user_query = """
Explain Python decorators with examples.
"""

full_prompt = (
    system_prompt
    + conversation_history
    + documentation
    + user_query
)

token_estimate = len(full_prompt.split())

print("=" * 50)
print("BEFORE OPTIMIZATION")
print("=" * 50)
print(f"Estimated Tokens: {token_estimate}")
print(f"Characters: {len(full_prompt)}")