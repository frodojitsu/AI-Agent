import argparse
import os

from dotenv import load_dotenv
from google import genai
from google.genai import types

import config


def main():
    # Set up argument parser
    parser = argparse.ArgumentParser(description="AI agent using Google Gemini API")
    parser.add_argument("prompt", help="The prompt to send to the AI model")
    parser.add_argument(
        "-v",
        "--verbose",
        action="store_true",
        help="Show detailed information including token usage",
    )

    # Parse arguments
    args = parser.parse_args()

    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")

    client = genai.Client(api_key=api_key)

    messages = [
        types.Content(role="user", parts=[types.Part(text=args.prompt)]),
    ]

    response = client.models.generate_content(
        model="gemini-2.0-flash-001",
        contents=messages,
        config=types.GenerateContentConfig(system_instruction=config.SYSTEM_PROMPT),
    )

    # Print the .text property of the response
    print(response.text)

    # Print number of tokens used in the prompt and response as well as the user prompt if the --verbose flag is set
    if args.verbose:
        print(f"User prompt: {args.prompt}")
        print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
        print(f"Response tokens: {response.usage_metadata.candidates_token_count}")


if __name__ == "__main__":
    main()
