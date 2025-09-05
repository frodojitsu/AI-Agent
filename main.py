import os
import sys

from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")

# Check if command line argument is provided
if len(sys.argv) < 2:
    print("Error: Please provide a prompt as a command line argument.", file=sys.stderr)
    sys.exit(1)

client = genai.Client(api_key=api_key)

messages = [
    types.Content(role="user", parts=[types.Part(text=sys.argv[1])]),
]

response = client.models.generate_content(
    model="gemini-2.0-flash-001",
    contents=messages,
)

# Print the .text proerty of the response
print(response.text)

# Print number of tokens used in the prompt and repsonse using the .usage_metadata property
print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
print(f"Response tokens: {response.usage_metadata.candidates_token_count}")
