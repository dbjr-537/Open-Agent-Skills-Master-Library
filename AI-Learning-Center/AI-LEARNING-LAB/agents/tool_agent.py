"""A deterministic, tool-using agent pattern with no external model dependency.

A future LLM can propose a tool name and arguments, but this dispatcher remains
the security boundary: only registered tools can run and arguments are validated.
"""
from dataclasses import dataclass
from typing import Callable


@dataclass(frozen=True)
class Tool:
    name: str
    description: str
    run: Callable[[dict], str]


def add_numbers(args: dict) -> str:
    a, b = args.get("a"), args.get("b")
    if type(a) not in (int, float) or type(b) not in (int, float):
        raise ValueError("a and b must be numbers")
    return str(a + b)


def count_words(args: dict) -> str:
    text = args.get("text")
    if not isinstance(text, str) or len(text) > 10_000:
        raise ValueError("text must be a string of at most 10,000 characters")
    return str(len(text.split()))


TOOLS = {
    "add_numbers": Tool("add_numbers", "Add two numbers", add_numbers),
    "count_words": Tool("count_words", "Count words in a short text", count_words),
}


def dispatch(tool_name: str, arguments: dict) -> str:
    if tool_name not in TOOLS:
        raise PermissionError(f"Tool is not allowlisted: {tool_name}")
    if not isinstance(arguments, dict):
        raise ValueError("tool arguments must be an object")
    return TOOLS[tool_name].run(arguments)


if __name__ == "__main__":
    print(dispatch("add_numbers", {"a": 12, "b": 30}))
