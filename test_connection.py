import os

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()



print("Model:", response.model)
print("Response:", response.output_text)
print("Input tokens:", response.usage.input_tokens)
print("Output tokens:", response.usage.output_tokens)
print("Total tokens:", response.usage.total_tokens)