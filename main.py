import os
import sys
from dotenv import load_dotenv
from google.genai import types
from google import genai


def main():
    print("Hello from ai-agent!")

    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    
    # Create a new client
    client = genai.Client(api_key=api_key)

    # Arguments with the program
    args = sys.argv[1:]
    verbose = "--verbose" in args

    user_prompt = None

    for a in args: 
        if not a.startswith("-"):
            user_prompt = a
            break

    if not user_prompt:
        print("No prompt provide")
        sys.exit(1)

    # Storing History
    messages = [
        types.Content(role="user", parts=[types.Part(text=user_prompt)])
    ]


    response = client.models.generate_content(
        model="gemini-2.0-flash-001",
        contents=messages
    )

    # Verbose flag to toggle more info
    if verbose:
        print(f"User prompt: {user_prompt}")
        print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
        print(f"Response tokens: {response.usage_metadata.candidates_token_count}")

    print(response.text)


if __name__ == "__main__":
    main()
