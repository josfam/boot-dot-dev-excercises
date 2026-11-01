import os
import argparse
from openai import OpenAI
from openai.types.chat import ChatCompletion
from dotenv import load_dotenv

load_dotenv()
api_key = os.environ.get("OPENROUTER_API_KEY")

if not api_key:
    raise RuntimeError("Something is wrong with the API key")

client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=api_key,
)

parser = argparse.ArgumentParser(description="Chatbot")
parser.add_argument("user_prompt", type=str, help="User prompt")
parser.add_argument("--verbose", action="store_true", help="Enable verbose output")

args = parser.parse_args()


def main() -> None:
    user_prompt = args.user_prompt
    is_verbose = args.verbose
    messages = [
        {
            "role": "user",
            "content": f"{user_prompt}",
        }
    ]
    response = generate_content(client=client, messages=messages)
    # print metadata
    if response.usage is None:
        raise RuntimeError("Something went wrong with the response")

    if args.verbose:
        print_metadata(
            user_prompt=user_prompt,
            prompt_tokens=response.usage.prompt_tokens,
            response_tokens=response.usage.completion_tokens,
        )
    print(f"Response:\n{response.choices[0].message.content}")


def generate_content(client: OpenAI, messages: list) -> ChatCompletion:
    return client.chat.completions.create(
        model="openrouter/free",
        messages=messages,
    )


def print_metadata(user_prompt: str, prompt_tokens: int, response_tokens: int):
    print(f"User prompt: {user_prompt}")
    print(f"Prompt tokens: {prompt_tokens}")
    print(f"Response tokens: {response_tokens}")


if __name__ == "__main__":
    main()
