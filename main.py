from dotenv import load_dotenv
from openai import OpenAI
import argparse
import os
from prompts import system_prompt
from call_function import available_functions, call_function
import json
from call_model import call_model
import sys


def main():
    load_dotenv()
    api_key = os.environ.get("OPENROUTER_API_KEY")

    if not api_key:
        raise RuntimeError("API key not found")

    client = OpenAI(
        base_url="https://openrouter.ai/api/v1",
        api_key=api_key,
    )

    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()

    messages = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": args.user_prompt},
    ]

    for call_i in range(20):
        complete = call_model(client, messages, args)
        if complete:
            break
        if call_i == 19 and not complete:
            sys.exit(status=1)


if __name__ == "__main__":
    main()
