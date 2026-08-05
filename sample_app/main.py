"""Sample app for Ruff CI demo."""

import json


def greet(name: str) -> str:
    """Return a greeting message."""
    unused = 1  # F841: 未使用変数（コメント確認用）
    return f"Hello, {name}!"


def add(a: int, b: int) -> int:
  return a+b


if __name__ == "__main__":
    print( greet("world") )
    print(add(1, 2))
