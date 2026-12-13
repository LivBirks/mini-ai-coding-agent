from openai import OpenAI
import argparse
from call_function import available_functions, call_function


def call_model(client: OpenAI, messages: list, args: argparse.Namespace):
    response = client.chat.completions.create(
        model="openrouter/free",
        messages=messages,
        tools=available_functions,
    )

    if not response.usage:
        raise RuntimeError("Could not find usage data")

    message = response.choices[0].message
    messages.append(message)

    if message.tool_calls:
        for tool_call in message.tool_calls:
            result_message = call_function(tool_call, args.verbose)
            if not result_message["content"]:
                raise Exception("Result not found when executing tool call")
            if args.verbose:
                print(f"-> {result_message['content']}")
            messages.append(result_message)

    if not message.tool_calls:
        print(message.content)
        return True

    if args.verbose:
        print(
            f"User prompt: {args.user_prompt}\nPrompt tokens: {response.usage.prompt_tokens}\nResponse tokens: {response.usage.completion_tokens}"
        )

    return False
