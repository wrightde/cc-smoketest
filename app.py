"""Entry point for cc-smoketest application.

A simple smoke test application demonstrating basic Python functionality
including a main entry point and utility functions.
"""


def main() -> int:
    """Main entry point for the application.
    
    Returns:
        int: Exit code (0 for success).
    """
    print("Hello, D - project 'cc-smoketest' is alive.")
    print(add(1, 2))
    return 0


def add(a: int | float, b: int | float) -> int | float:
    """Add two numbers together.
    
    Args:
        a: First number to add.
        b: Second number to add.
        
    Returns:
        Sum of a and b.
    """
    return a + b


if __name__ == "__main__":
    raise SystemExit(main())
