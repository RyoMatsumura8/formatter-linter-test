"""Sample app for Ruff CI demo."""


def greet(name: str) -> str:
    """Return a greeting message."""
    return f"Hello, {name}!"


def add(a: int, b: int) -> int:
    """Add two integers."""
    return a+b


if __name__ == "__main__":
    print( greet("world") )
    print(add(1, 2))
