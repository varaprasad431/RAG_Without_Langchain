import tiktoken

enc = tiktoken.get_encoding("cl100k_base")

text_short = "AI is transforming the world."
text_long = "AI is transforming the world. " * 100

tokens_short = len(enc.encode(text_short))
tokens_long = len(enc.encode(text_long))

print("Short text tokens:", tokens_short)
print("Long text tokens:", tokens_long)

prompt = "Explain AI"
context = "AI is a field of computer science. " * 200

total_tokens = len(enc.encode(prompt + context))

print("Total tokens:", total_tokens)