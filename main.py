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

    args = sys.argv[1:]

    if not args:
        print("No arguments")
        sys.exit()

    user_prompt = " ".join(sys.argv[1:])

    # Storing History
    messages = [
        types.Content(role="user", parts=[types.Part(text=user_prompt)])
    ]


    response = client.models.generate_content(
        model="gemini-2.0-flash-001",
        contents=messages
    )

    print(response.text)

    print(f'Prompt tokens: {response.usage_metadata.prompt_token_count}\nResponse tokens: {response.usage_metadata.candidates_token_count}')


if __name__ == "__main__":
    main()
